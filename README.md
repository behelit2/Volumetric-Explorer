# Volumetric Explorer - The Pirate Tidelands
<img width="2560" height="1243" alt="image" src="https://github.com/user-attachments/assets/e951fa1b-f9a0-4c2b-94da-41259c623100" />

A creative volumetric voxel sandbox where you can build and control pirate ships with up to 4 players. 

# Single player

Open index.html locally in a browser with WebGL 2 and click Play World. No server needed.

# Hosted multiplayer (1 host + up to 3 guests)

On the host computer, put tidelands_host.py beside the matching index.html and run: 

`python3 tidelands_host.py --open`

At http://127.0.0.1:8765/, select Multiplayer… → Host This World. Enter a nickname and an optional session code, then click Start Hosting.

Guests open the host’s LAN URL (e.g. http://192.168.1.50:8765/) and select Multiplayer… → Join a Host. Enter a unique nickname and the same session code, if set, then click Join Game.

Keep the helper running and the host tab visible. Allow inbound TCP 8765 if needed. This is intended for primarily for private LAN use. If you understand the risks involved, you can port forward TCP 8765 to the host and share its public address to play over the internet. Default HTTP/WebSocket traffic is unencrypted.

# GAME TIPS

The Helm block should be one of the last blocks you place on the boat, and should be placed on a block so it reaches the character's arms. If it is removed after you have used the ship, then the ship will sink. This is intentional, so be careful. I recommend exporting a JSON save after you build elaborate ships, in case they get destroyed by Pirates or Cannon Towers.

When wandering more than 300 meters from spawn, the possibility of pirate attack is ever present while you are on your active ship. Pressing L to drop the anchor and jumping off prevents pirate encounters, but it can be hard to repair your ship like that. When you park above Mermaids, you can safely repair on the ship without worry of new encounters.

# Default World Blocks

These occur naturally in world generation:

Meadow Turf (Grass)

Loam (Dirt)

Granite (Stone)

Sand

Sandstone

Clay

Gravel

Snowcap (Snow)

Basalt

Coal Ore

Copper Ore

Iron Ore

Magnetite Ore

Oak Log

Oak Foliage

Pine Log

Pine Needles

Cactus

Moss Turf

Red Sand

Terracotta


# Crafting Recipes

4 Oak Planks = 1 Oak Log

4 Pine Planks =	1 Pine Log

2 Hewn Timber =	Log + Log

Ship's Helm = Plank + Plank + Beam

Sail Block = Fiber + Fiber + Plank

Storage Chest =	4 Planks

Campfire = Log + Log + Stone + Stone

Small Cannon = Iron Ore + Iron Ore + Iron Ore + Coal Ore

Large Cannon = 4 Small Cannons

Copper Lantern = Copper Ore + Copper Ore + Copper Ore + Coal Ore

Bed =	Fiber + Fiber + Plank + Plank

Torch =	Coal Ore + Log

Clear Glass =	Sand + Sand

Red Glass =	Red Sand + Red Sand

Compass =	Magnetite Ore + Magnetite Ore + Iron Ore + Glass

4 Ladders =	Plank + Plank

Water Pump = Magnetite Ore + Copper Ore + Iron Ore + Red Glass

# Wildlife / Animals

Bobcat

Parrot

Crab

Mermaid

Coral Banded Fish

Turquoise Reef Fish

Blue-and-Gold Fish

Yellowfin Tuna

Bluefin Tuna


# Enemies

While you cannot die in this game and nothing attacks your player directly, your constructed boats become targets for two types of enemies a short voyage from the initial spawn area. They will attempt to attack and sink your boats. If they manage to sink your boat, it will sink to the bottom, but all the undamaged blocks can then be recollected.

Pirate Ships - Pirate ships will randomly spawn nearby in open seas. They can approach you quite quickly and know how to use their ship well, so early response is key to victory. 

Cannon Towers - On almost every island and landmass is a defensive cannon tower with 3 cannons. It cannot be edited until all 3 cannons are destroyed. It is very destructive compared to the Pirate ship and should be approached with caution.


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
