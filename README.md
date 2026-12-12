# Volumetric Explorer - The Pirate Tidelands
<img width="2556" height="1298" alt="image" src="https://github.com/user-attachments/assets/46c8960f-fdc3-4efe-a487-545d0082bcc1" />

A creative volumetric voxel sandbox where you can build and control pirate ships with up to 4 players. 

# Single player

Open index.html locally in a browser with WebGL 2 and click Play World. No server needed.

# Hosted multiplayer (1 host + up to 3 guests)

On the host computer, put tidelands_host.py beside the matching index.html and run python3 tidelands_host.py --open (Python 3.9+, no extra packages).

At http://127.0.0.1:8765/, select Multiplayer… → Host This World. Enter a nickname and an optional session code, then click Start Hosting.

Guests open the host’s LAN URL (e.g. http://192.168.1.50:8765/) and select Multiplayer… → Join a Host. Enter a unique nickname and the same session code, if set, then click Join Game.

Keep the helper running and the host tab visible. Allow inbound TCP 8765 if needed. This is intended for primarily for private LAN use. If you understand the risks involved, you can port forward TCP 8765 to the host and share its public address to play over the internet. Default HTTP/WebSocket traffic is unencrypted.

# Features:

Fully procedural island world generation with seed-based worlds

Multiple biomes: forests, taiga, alpine peaks, beaches, badlands, dunes, rivers, oceans

Dynamic river systems that naturally flow to the sea

Volumetric voxel terrain with mining and building

Full ships of the line style boat construction

Arcade level responsiveness and gameplay during ship battles

Simulated water that flows, fills spaces, and reacts to player construction

Harvest trees, ores, stone, and other natural resources

Live crafting system with inventory management

Build custom boats block-by-block from logs, planks, beams, sails, helms, and fittings

Hull buoyancy and floating physics based on construction materials

Launch, sail, moor, expand, and rebuild ships at any time

Drifting vessels affected by water currents

Functional ship helms and directional steering

Operable cannons with charge-and-fire mechanics

Storage chests integrated into ships and structures

Fish populations with catchable species and aquatic ecosystems

Weather, clouds, day/night cycle, and changing environmental conditions

Character creator with customizable pirate appearance

First-person and over-the-shoulder camera modes

Discoverable landmarks including shipwrecks, cottages, ruins, and signal towers

Exportable and importable game saves

Infinite exploration beyond the starting coastal settlement

Procedural caves, mineral deposits, and underground exploration

Build seaworthy vessels and explore a living pirate archipelago
