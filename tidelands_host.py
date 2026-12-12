#!/usr/bin/env python3
"""TIDELANDS_MULTIPLAYER_HELPER_V3_FOUR_PLAYER
Standard-library HTTP/WebSocket relay for the Compass and Chat build.
Physics and chat admission stay in the host browser.
"""
# tidelands-patch: compass-and-chat-v1 sha256=ab4c5011c3e8998c5741799ea93dbb24e19a19b9b20e8c9a5d7ef5817fefa7f7
import argparse
import asyncio
import base64
import hashlib
import hmac
import ipaddress
import json
from pathlib import Path
import secrets
import socket
import ssl
import struct
import time
from urllib.parse import urlsplit, unquote
import webbrowser

DEFAULT_HTML = 'index.html'
MAX_HEADER = 16384
MAX_MESSAGE = 131072
PROTOCOL = 3
MAX_GUESTS = 3
HOST = None
GUESTS = {}
READY = False
ROOM = ""
TOKEN = secrets.token_hex(32)
HTML_PATH = None
SCHEME = "http"
CONNECTIONS = 0


def frame(opcode, payload=b""):
    n = len(payload)
    if n < 126:
        header = bytes((0x80 | opcode, n))
    elif n < 65536:
        header = bytes((0x80 | opcode, 126)) + struct.pack("!H", n)
    else:
        header = bytes((0x80 | opcode, 127)) + struct.pack("!Q", n)
    return header + payload


def is_loopback(address):
    try:
        ip = ipaddress.ip_address(address)
        if getattr(ip, "ipv4_mapped", None):
            ip = ip.ipv4_mapped
        return ip.is_loopback
    except ValueError:
        return False


def local_hostname(host_header):
    try:
        name = urlsplit("//" + host_header).hostname
        return name in ("localhost", "127.0.0.1", "::1")
    except ValueError:
        return False


class Peer:
    def __init__(self, reader, writer, host_header):
        self.reader = reader
        self.writer = writer
        self.host_header = host_header
        self.address = writer.get_extra_info("peername")[0]
        self.role = None
        self.closed = False
        self.queue = asyncio.Queue(maxsize=64)
        self.write_task = None
        self.close_task = None
        self.owner = None
        self.peer_id = None
        self.ping_task = None
        self.window = time.monotonic()
        self.byte_count = 0
        self.message_count = 0

    async def send(self, obj):
        if self.closed:
            return
        payload = json.dumps(
            obj, separators=(",", ":"), ensure_ascii=False
        ).encode("utf-8")
        if len(payload) > MAX_MESSAGE:
            await self.close(1009, "Message too large")
            return
        try:
            await asyncio.wait_for(self.queue.put((1, payload)), 20)
        except asyncio.TimeoutError:
            await self.close(1013, "Receiver is too slow")


    def defer_close(self, code, reason):
        if not self.closed and self.close_task is None:
            self.close_task = asyncio.create_task(self.close(code, reason))

    def offer(self, obj):
        # Forwarding never waits for another browser's socket. Preserve order
        # in the destination queue, or close that destination if it cannot keep up.
        if self.closed or self.close_task is not None:
            return False
        payload = json.dumps(obj, separators=(",", ":"), ensure_ascii=True).encode("ascii")
        if len(payload) > MAX_MESSAGE:
            self.defer_close(1009, "Message too large")
            return False
        try:
            self.queue.put_nowait((1, payload))
        except asyncio.QueueFull:
            self.defer_close(1013, "Receiver is too slow; please rejoin")
            return False
        return True

    async def control(self, opcode, payload=b""):
        if not self.closed:
            try:
                await asyncio.wait_for(
                    self.queue.put((opcode, payload)), 10
                )
            except asyncio.TimeoutError:
                await self.close(1013, "Connection stalled")

    async def close(self, code=1000, reason="Disconnected"):
        if self.closed:
            return
        self.closed = True
        reason_bytes = reason.encode("utf-8", "replace")[:120]
        reason_bytes = reason_bytes.decode("utf-8", "ignore").encode("utf-8")
        try:
            self.writer.write(frame(8, struct.pack("!H", code) + reason_bytes))
            await asyncio.wait_for(self.writer.drain(), 1)
        except Exception:
            pass
        self.writer.close()

    async def write_loop(self):
        try:
            while not self.closed:
                opcode, payload = await self.queue.get()
                if self.closed:
                    return
                self.writer.write(frame(opcode, payload))
                await asyncio.wait_for(self.writer.drain(), 20)
        except (OSError, asyncio.TimeoutError):
            await self.close(1013, "Connection stalled")

    async def ping_loop(self):
        while not self.closed:
            await asyncio.sleep(15)
            await self.control(9, b"tidelands")

    async def read_message(self):
        fragments = bytearray()
        fragmented = False
        while not self.closed:
            head = await asyncio.wait_for(self.reader.readexactly(2), 60)
            first, second = head
            final = bool(first & 0x80)
            opcode = first & 15

            if first & 0x70 or not second & 0x80:
                raise ValueError("Invalid WebSocket frame")

            n = second & 127
            if n == 126:
                n = struct.unpack("!H", await self.reader.readexactly(2))[0]
            elif n == 127:
                n = struct.unpack("!Q", await self.reader.readexactly(8))[0]

            if n > MAX_MESSAGE:
                raise ValueError("WebSocket message too large")
            if opcode >= 8 and (not final or n > 125):
                raise ValueError("Invalid control frame")

            mask = await self.reader.readexactly(4)
            data = bytearray(await self.reader.readexactly(n))
            for i in range(n):
                data[i] ^= mask[i & 3]

            if opcode == 8:
                await self.close()
                raise EOFError()
            if opcode == 9:
                await self.control(10, bytes(data))
                continue
            if opcode == 10:
                continue
            if opcode == 2:
                raise ValueError("Binary messages are not supported")
            if opcode == 1:
                if fragmented:
                    raise ValueError("Unexpected text frame")
                fragmented = not final
            elif opcode == 0:
                if not fragmented:
                    raise ValueError("Unexpected continuation")
            else:
                raise ValueError("Unsupported frame opcode")

            fragments.extend(data)
            if len(fragments) > MAX_MESSAGE:
                raise ValueError("WebSocket message too large")
            if not final:
                continue

            now = time.monotonic()
            if now - self.window >= 1:
                self.window = now
                self.byte_count = self.message_count = 0
            self.byte_count += len(fragments)
            self.message_count += 1
            byte_limit = 24 * 1024 * 1024 if self.role == "host" else 2 * 1024 * 1024
            message_limit = 2000 if self.role == "host" else 240
            if self.byte_count > byte_limit or self.message_count > message_limit:
                raise ValueError("Message rate limit exceeded")

            obj = json.loads(fragments.decode("utf-8"))
            if not isinstance(obj, dict):
                raise ValueError("Expected an object")
            return obj
        raise EOFError()

    async def run(self):
        global HOST, READY, ROOM
        self.write_task = asyncio.create_task(self.write_loop())
        self.ping_task = asyncio.create_task(self.ping_loop())
        try:
            hello = await asyncio.wait_for(self.read_message(), 12)
            if hello.get("op") != "register":
                raise ValueError("Registration required")
            if hello.get("protocol") != PROTOCOL:
                raise ValueError("Multiplayer version mismatch. Reload the game from the patched helper.")

            role = hello.get("role")
            if role == "host":
                if not is_loopback(self.address) or not local_hostname(self.host_header):
                    raise ValueError("Host must open the localhost URL")
                token = hello.get("token", "")
                if not isinstance(token, str) or not token.isascii() or not hmac.compare_digest(token, TOKEN):
                    raise ValueError("Invalid host authorization")
                if HOST is not None:
                    raise ValueError("A host browser is already registered")
                room = hello.get("room", "")
                if not isinstance(room, str) or len(room) > 48:
                    raise ValueError("Invalid session code")
                self.role = "host"
                HOST = self
                ROOM = room
                READY = False
            elif role == "guest":
                owner = HOST
                if owner is None or owner.closed or owner.close_task is not None or not READY:
                    raise ValueError("The host has not started the game")
                room = hello.get("room", "")
                if not isinstance(room, str) or len(room) > 48 or not hmac.compare_digest(
                    room.encode("utf-8", "surrogatepass"), ROOM.encode("utf-8", "surrogatepass")
                ):
                    raise ValueError("Incorrect session code")
                if len(GUESTS) >= MAX_GUESTS:
                    raise ValueError(f"Session full: {MAX_GUESTS + 1} players including the host")
                self.role = "guest"
                self.owner = owner
                self.peer_id = secrets.token_hex(12)
                while self.peer_id in GUESTS:
                    self.peer_id = secrets.token_hex(12)
                GUESTS[self.peer_id] = self
                if not owner.offer({"op": "peer", "state": "connected", "peer": self.peer_id}):
                    raise ValueError("Host connection is unavailable")
            else:
                raise ValueError("Invalid role")

            self.offer({"op": "registered", "role": self.role})
            while not self.closed and self.close_task is None:
                obj = await self.read_message()
                if self.closed or self.close_task is not None:
                    break
                op = obj.get("op")
                if op == "ready" and self.role == "host":
                    READY = True
                    self.offer({"op": "started"})
                elif op == "ping":
                    self.offer({"op": "pong"})
                elif op in ("kick", "data"):
                    if op == "data" and not isinstance(obj.get("body"), dict):
                        raise ValueError("Invalid game message")
                    if self.role == "host":
                        dest = obj.get("to")
                        if not isinstance(dest, str):
                            raise ValueError("A destination peer is required")
                        other = GUESTS.get(dest)
                        if other is None or other.owner is not self:
                            continue
                        if op == "kick":
                            other.defer_close(4002, str(obj.get("reason", "Removed by host")))
                        else:
                            other.offer({"op": "data", "body": obj["body"]})
                    elif op == "data" and self.owner is HOST:
                        # Never take the sender ID from the guest's message.
                        self.owner.offer({"op": "data", "peer": self.peer_id, "body": obj["body"]})
                    else:
                        raise ValueError("Unsupported operation")
                else:
                    raise ValueError("Unsupported operation")
        except (EOFError, asyncio.IncompleteReadError, ConnectionError):
            pass
        except Exception as exc:
            if self.offer({"op": "error", "message": str(exc)[:160]}):
                await asyncio.sleep(.04)
            if self.close_task is None:
                await self.close(1008, str(exc))
        finally:
            if HOST is self:
                HOST = None
                READY = False
                ROOM = ""
                for peer_id, other in list(GUESTS.items()):
                    if other.owner is self:
                        del GUESTS[peer_id]
                        other.defer_close(4001, "Host disconnected")
            if GUESTS.get(self.peer_id) is self:
                del GUESTS[self.peer_id]
                if self.owner is HOST and HOST is not None:
                    HOST.offer({"op": "peer", "state": "left", "peer": self.peer_id})
            if self.close_task is not None:
                await self.close_task
            else:
                await self.close()
            tasks = [t for t in (self.write_task, self.ping_task) if t is not None]
            for task in tasks:
                task.cancel()
            await asyncio.gather(*tasks, return_exceptions=True)
            try:
                await asyncio.wait_for(self.writer.wait_closed(), 2)
            except Exception:
                self.writer.transport.abort()


async def http_response(writer, status, body=b"", content_type="text/plain; charset=utf-8", head=False):
    labels = {
        200: "OK", 204: "No Content", 400: "Bad Request",
        403: "Forbidden", 404: "Not Found", 405: "Method Not Allowed",
        503: "Service Unavailable"
    }
    header = (
        f"HTTP/1.1 {status} {labels.get(status, 'Error')}\r\n"
        f"Content-Length: {len(body)}\r\n"
        f"Content-Type: {content_type}\r\n"
        "Cache-Control: no-store\r\n"
        "X-Content-Type-Options: nosniff\r\n"
        "Referrer-Policy: no-referrer\r\n"
        "Connection: close\r\n\r\n"
    ).encode("ascii")
    writer.write(header + (b"" if head else body))
    await writer.drain()
    writer.close()


async def handle(reader, writer):
    global CONNECTIONS
    CONNECTIONS += 1
    upgraded = False
    try:
        if CONNECTIONS > 32:
            await http_response(writer, 503, b"Too many connections")
            return
        raw = await asyncio.wait_for(reader.readuntil(b"\r\n\r\n"), 10)
        if len(raw) > MAX_HEADER:
            raise ValueError("Headers too large")
        lines = raw.decode("latin-1").split("\r\n")
        method, target, version = lines[0].split(" ", 2)
        headers = {}
        for line in lines[1:]:
            if not line:
                continue
            name, value = line.split(":", 1)
            name = name.strip().lower()
            if name in headers:
                raise ValueError("Duplicate header")
            headers[name] = value.strip()
        path = unquote(urlsplit(target).path)
        host_header = headers.get("host", "")

        if path == "/net":
            origin = headers.get("origin", "").rstrip("/").lower()
            expected = f"{SCHEME}://{host_header}".lower()
            if method != "GET" or origin != expected:
                await http_response(writer, 403, b"Open the game from this server")
                return
            if headers.get("upgrade", "").lower() != "websocket":
                raise ValueError("WebSocket upgrade required")
            if "upgrade" not in headers.get("connection", "").lower():
                raise ValueError("Invalid upgrade")
            if headers.get("sec-websocket-version") != "13":
                raise ValueError("WebSocket version 13 required")
            key = headers.get("sec-websocket-key", "")
            if len(base64.b64decode(key, validate=True)) != 16:
                raise ValueError("Invalid WebSocket key")
            accept = base64.b64encode(hashlib.sha1(
                (key + "258EAFA5-E914-47DA-95CA-C5AB0DC85B11").encode("ascii")
            ).digest()).decode("ascii")
            writer.write((
                "HTTP/1.1 101 Switching Protocols\r\n"
                "Upgrade: websocket\r\n"
                "Connection: Upgrade\r\n"
                f"Sec-WebSocket-Accept: {accept}\r\n\r\n"
            ).encode("ascii"))
            await writer.drain()
            upgraded = True
            await Peer(reader, writer, host_header).run()
            return

        if method not in ("GET", "HEAD"):
            await http_response(writer, 405, b"GET or HEAD required")
            return
        if path == "/__tidelands_token":
            address = writer.get_extra_info("peername")[0]
            if not is_loopback(address) or not local_hostname(host_header):
                await http_response(writer, 403, b"Use the localhost URL to host")
                return
            origin = headers.get("origin")
            if origin and origin.rstrip("/").lower() != f"{SCHEME}://{host_header}".lower():
                await http_response(writer, 403, b"Origin rejected")
                return
            body = json.dumps({"token": TOKEN}).encode("utf-8")
            await http_response(writer, 200, body, "application/json", method == "HEAD")
        elif path in ("/", "/index.html", "/" + HTML_PATH.name):
            body = await asyncio.to_thread(HTML_PATH.read_bytes)
            await http_response(writer, 200, body, "text/html; charset=utf-8", method == "HEAD")
        elif path == "/favicon.ico":
            await http_response(writer, 204)
        else:
            await http_response(writer, 404, b"Not found")
    except Exception:
        if not upgraded:
            try:
                await http_response(writer, 400, b"Bad request")
            except Exception:
                writer.close()
    finally:
        CONNECTIONS -= 1
        if not upgraded:
            try:
                await writer.wait_closed()
            except Exception:
                pass


async def main():
    global HTML_PATH, SCHEME
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--html", default=str(Path(__file__).with_name(DEFAULT_HTML)))
    parser.add_argument("--bind", default="0.0.0.0")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--open", action="store_true", help="Open the host browser")
    parser.add_argument("--cert", help="Optional TLS certificate")
    parser.add_argument("--key", help="Optional TLS private key")
    args = parser.parse_args()
    if not 1 <= args.port <= 65535:
        parser.error("Port must be between 1 and 65535")
    HTML_PATH = Path(args.html).resolve()
    content = HTML_PATH.read_text(encoding="utf-8")
    if "// tidelands-patch: direct-ip-multiplayer-v2-four-player" not in content:
        parser.error("This helper requires the four-player patched index.html")
    if (f"// tidelands-patch: compass-and-chat-v1 sha256=" not in content or
            f"MP_PROTOCOL={PROTOCOL},MP_EMPTY=" not in content):
        parser.error("This helper requires index.html from the Compass and Chat patch")
    context = None
    if bool(args.cert) != bool(args.key):
        parser.error("--cert and --key must be supplied together")
    if args.cert:
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        context.load_cert_chain(args.cert, args.key)
        SCHEME = "https"

    server = await asyncio.start_server(
        handle, args.bind, args.port, ssl=context,
        limit=MAX_MESSAGE + MAX_HEADER + 1024
    )
    local = "[::1]" if ":" in args.bind else "127.0.0.1"
    host_url = f"{SCHEME}://{local}:{args.port}/"
    print(f"\nHost browser: {host_url}")
    try:
        addresses = sorted({
            entry[4][0]
            for entry in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET)
            if not is_loopback(entry[4][0])
        })
        for address in addresses:
            print(f"LAN guest:    {SCHEME}://{address}:{args.port}/")
    except OSError:
        pass
    print(f"Internet: forward TCP port {args.port} to this computer.")
    print("Up to three guests. The HOST BROWSER must remain open. Ctrl+C stops the helper.\n")
    if args.open:
        webbrowser.open(host_url)
    async with server:
        await server.serve_forever()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nStopped.")
