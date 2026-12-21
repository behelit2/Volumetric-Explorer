# Volumetric Explorer - The Pirate Tidelands
<img width="2560" height="1440" alt="image" src="https://github.com/user-attachments/assets/f6fd1851-b028-486a-955d-93114371a56a" />
<img width="2560" height="1440" alt="image" src="https://github.com/user-attachments/assets/5c3f89a5-c184-41b3-834a-0f5b8eff48bb" />
<img width="1632" height="1165" alt="image" src="https://github.com/user-attachments/assets/7c724fb8-b09f-4fe6-a83b-928361cac51b" />
<img width="1601" height="1129" alt="image" src="https://github.com/user-attachments/assets/512487d1-494a-4744-ad0e-4d28309771b9" />
<img width="2560" height="1440" alt="image" src="https://github.com/user-attachments/assets/858840eb-a193-41c2-b78d-ce9127db7061" />
<img width="2560" height="1440" alt="image" src="https://github.com/user-attachments/assets/1024c263-52ca-4a6c-a626-85073c9d890e" />
<img width="2560" height="1440" alt="image" src="https://github.com/user-attachments/assets/164b5e43-92f4-4a2d-8911-56a5b50f8e3b" />
<img width="2560" height="1440" alt="image" src="https://github.com/user-attachments/assets/4c733691-0a72-4702-8abd-a7071188eacd" />


A modern creative voxel sandbox where you can build and control massive pirate ships and go on adventures with up to 4 players. 

# Single player

Open index.html locally in a browser with WebGL 2 and click Play World. No server needed.

# Hosted LAN Games (1 host + up to 3 guests)

On the host computer, put tidelands_host.py beside the matching index.html and run: 

`python3 tidelands_host.py --open`

At http://127.0.0.1:8765/, select Multiplayer… → Host This World. Enter a nickname and an optional session code, then click Start Hosting.

Guests open the host’s LAN URL (e.g. http://192.168.1.50:8765/) and select Multiplayer… → Join a Host. Enter a unique nickname and the same session code, if set, then click Join Game.

Keep the helper running and the host tab visible. Allow inbound TCP 8765 if needed. This is intended for primarily for private LAN use. For playing over the internet with a geographically close group of friends, you could hypothetically use a VPN tool like Tailscale or ZeroTier, but this is currently untested. 

# QUICK GAME TIPS

The Helm block should be one of the last blocks you place on the boat, and should be placed on a block so it reaches the character's arms. If it is removed after you have used the ship, then the ship will sink. This is intentional, so be careful. I recommend exporting a JSON save after you build elaborate ships, in case they get destroyed by Pirates or Cannon Towers.

When wandering more than 300 meters from spawn, the possibility of pirate attack is ever present while you are on your active ship. Pressing L to drop the anchor and jumping off prevents pirate encounters, but it can be hard to repair your ship like that. When you park above Mermaids, you can safely repair on the ship without worry of new encounters.

For complete game rules, [CLICK HERE.](https://github.com/behelit2/Volumetric-Explorer/wiki/Volumetric-Explorer-%E2%80%90-The-Pirate-Tidelands-%E2%80%90-Game-Rules)


# Shipbuilder’s Engineering Reference

Volumetric Explorer has 19 parts that can travel with a ship: 8 watertight parts and 11 non-watertight fittings.

Reading the tables: One voxel is a cube 0.5 world units (u) on a side. Mass is in game units, not kilograms. A fully submerged solid voxel can supply 1 unit of lift; a partly submerged voxel supplies a fraction of that. Float reserve is maximum lift minus installed mass. It is not the lift a part supplies on deck: a fitting above water adds its full mass and supplies no lift. The game does not add weight for passengers, chest contents, or water in the hold, and trapped air does not provide extra lift.

1. Watertight parts

All eight occupy one voxel per item. They can seal a floor or wall, including below the waterline.

```
Part         Mass  Float  What it does

Oak Log      0.63  +0.37  Raw timber for sides, posts, or a mast. The heaviest of the five wood options.

Pine Log     0.49  +0.51  A lighter raw timber. Floats better than oak logs and can be milled into Pine Planks.

Oak Planks   0.51  +0.49  General-purpose hull and deck blocks. A new inventory starts with 48.

Pine Planks  0.42  +0.58  The lightest watertight block and the best choice when you want the most flotation per hull cell.

Hewn Timber  0.59  +0.41  A squared beam for keels, frames, masts, and posts.

Ship’s Helm  0.72  +0.28  The primary helm sets which way the ship considers forward and lets a pilot apply thrust, reverse, and turn.

Clear Glass  1.06  −0.06  A see-through, solid, watertight window. It keeps water out but is slightly heavier than the lift it can supply.

Red Glass    1.06  −0.06  A more strongly tinted window or decorative panel. Same collision, weight, and sealing behavior as Clear Glass.
```

2. Non-watertight fittings

These count toward the ship’s size and mass, but none can replace a watertight hull block. Footprints are length × width × height, in voxels.

```
Part           Footprint  Mass  Float  What it does

Sail Block     1 × 1 × 1  0.14  +0.86  Canvas that boosts forward drive when arranged into a working sail.

Storage Chest  1 × 1 × 1  0.61  +0.39  Stores 9 stacks, one item type per slot. Stored cargo does not change its mass.

Bed            4 × 2 × 1  3.60  +4.40  A place to rest aboard, even underway. Bobcats placed near a bed will consider that "home".

Copper Lantern 1 × 1 × 1  0.72  +0.28  A fixed waterproof light with a 6.5 u radius.

Ladder         1 cell     0.10  −0.10  A thin, climbable fitting. Each section needs a vertical backing face.

Small Cannon   4 × 1 × 1  4.32  −0.32  A compact deck gun. Projectile collision radius 0.085 u; impact radius 0.5 u.

Large Cannon   4 × 2 × 2  17.28 −1.28  A larger deck gun. Projectile collision radius 0.17 u; impact radius 1.0 u.

Door Block     Arbitrary  0.56  +0.44  Used for constructing horizontal or vertical doors, minimum 2x2 footprint.

Hardtack       1 x 1 x 1  -     -      Decorative food item.

Grog           1 x 1 x 1  -     -      Decorative food item.

Grapes         1 x 1 x 1  -     -      Decorative food item.
```

3. Helm, sails, and deck systems

Mounting the helm - Build a one-block pedestal on the walking deck, then place the helm on top while looking toward the intended bow. Only the primary helm steers. Spare helms do not take over if the primary is lost; losing it turns the remaining ship into wreckage.

Propulsion and turning - A piloted ship moves without a sail. W applies forward thrust, S applies reverse at 65% of base forward thrust, and A/D steer. The nominal per-axis speed limit is 5.6 u/s without sails and 8.4 u/s with the full sail bonus. 

Making a working sail - Build vertical canvas panels across the ship, perpendicular to the primary helm’s bow direction. A canvas cell must belong to a complete 2 × 2 patch and must not have blocks immediately both ahead of and behind it. Overlapping projected positions count once, even if you build multiple sail planes. 50 Sail Blocks are required to get the full +50% speed boost, so each Sail Block adds 1% to your speed until capped.

Cannon batteries - Both sizes need a clear, dry footprint and a solid block under the breech. Look toward the intended muzzle direction when placing one. At the helm, looking toward the bow, stern, port, or starboard selects that group; hold Space for up to 1.2 s, then release to fire every gun in the group. Each group reloads independently in 1 s, and no inventory ammunition is consumed. Both sizes use the same charge-dependent 17–40 u/s horizontal projectile speed and 100 u maximum distance from the muzzle. The game arc returns to muzzle height after 10–100 u, depending on charge, if nothing is hit first. The larger gun buys a wider impact, not more range.

4. Useful aboard, but not ship parts

The Water Pump is handheld; hold left-click to collect one reachable water cell per pulse, up to 15 cells per simulation second within 6 u. It works on hold water without mooring, but an open leak can refill the hold. The Compass is handheld and shows north and whole-unit chart coordinates when you look down. 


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

Gold (Can only be found in buried treasure chests, X marks the spot!)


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

Dock Planks =	Hewn Timber + Hewn Timber + Hewn Timber + Hewn Timber

Lighthouse Light = Copper Lantern + Copper Lantern + Copper Lantern + Copper Lantern

Door Block = Magnetite Ore + Plank + Plank + Plank

# Wildlife / Animals (15)

Bobcat (Can be captured as a pet)

Parrot (Can be captured as a pet)

Crab (Can be captured and released)

Mermaid (Parking a ship over a Mermaid keeps you safe from pirates)

Coral Banded Fish (Can be captured and released)

Turquoise Reef Fish (Can be captured and released)

Blue-and-Gold Fish (Can be captured and released)

Yellowfin Tuna (Can be captured and released)

Bluefin Tuna (Can be captured and released)

Seagull (Can be captured and released)

Cave Fish (Can be captured and released)

Cave Salamander (Can be captured and released)

Goat (Domesticated, produces offspring, can buy and sell from Merchant Ships)

Pig (Domesticated, produces offspring, can buy and sell from Merchant Ships)

Chicken (Domesticated, produces offspring, can buy and sell from Merchant Ships)

# NPC Merchant Ships 

The NPC Merchant Ship visits valid working 2x2 Dock Plank docks and sells Pirate and Merchant hats in the following colors: Harbour, Navy, Olive, Walnut, Muted rust, Slate. They also sell Hardtack, Grapes, and Grog. They only accept payment in Gold blocks.

# Indigo Farming and Animal Husbandry

Indigo Seeds can be found in buried pirate treasure chests. These seeds can be planted on irrigated Loam blocks. After 5 days, they will develop into a mature harvestable plant in stages. Harvesting produces 1–2 Indigo Seeds and 2–4 Indigo Leaf Bundles. 4 Indigo Leaf Bundles can be crafted into a Indigo Cake. Indigo Cakes can be sold to the Merchant Ship for 1 Gold per cake.

The Merchant Ship sells 3 kinds of livestock at variable prices, Goat, Pig, and Chicken. Livestock breed in pairs when grouped together, and can be passengers on active ships like the Bobcat. Each breeding pair has a 70% chance to produce offspring over 3 in-game days. Immature offspring take 3 in-game days to grow into adult livestock.

# Enemies

While you cannot die in this game and nothing attacks your player directly, your constructed boats become targets for two types of enemies a short voyage from the initial spawn area. They will attempt to attack and sink your boats. If they manage to sink your boat, it will sink to the bottom, but all the undamaged blocks can then be recollected.

Pirate Ships - Pirate ships will randomly spawn nearby in open seas. Encounters can be avoided by being near a Mermaid or by being near a dock built with "Dock Planks". If you manage to board a Pirate Ship and force their surrender, there is a 50% chance they will tell you where their Gold is, starting a treasure quest. The heading is indicated on a Compass by a yellow dot. They come in 3 varieties:

6-gun sloop	(most common, you start seeing them 300 meters from spawn)

12-gun brig	(appear at 1/2 the rate of sloops, and start	600 meters from spawn)

24-gun frigate (appear at 1/4 the rate of sloops, and start	900 meters from spawn)

Cannon Towers - On almost every island and landmass is a defensive cannon tower with 3 cannons. It cannot be edited until all 3 cannons are destroyed. It is very destructive compared to the Pirate ship and should be approached with caution.


# Features:

Fully procedural island world generation with seed-based worlds

Multiple biomes: forests, taiga, alpine peaks, beaches, badlands, dunes, rivers, oceans

Dynamic river systems that naturally flow to the sea

Procedural trees with large amounts of variation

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
