# Gimmicks and travel

Build dungeon gimmicks (levers and doors, key doors, secret passages, traps, and mimic chests), place camp fires and waystones, and set the return point and travel point of each map.

## Prerequisites

- Maps authored on the `Maps` tab in `Tools/Pixel Quest RPG Maker/Quest Studio`.
- Familiarity with [Chests and events](chests-and-events.md).

## Entry point and gimmick types

**Studio path:** `Tools/Pixel Quest RPG Maker/Quest Studio` -> `WORLD` -> `Maps` -> `Place` (`Gate`, `Trap`, `Chest`, `Event`), the `Gimmicks` layer toggle, and the `Return and Travel` card  
**Core types:** `GateDef`, `GateKind`, `TrapDef`, `ChestDef.EncounterId`, `MapDef.ReturnMap`, `MapDef.TravelPoint`, `WorldRules.RegionLayout`, `WorldRules.TravelDestinations`

| Gimmick | Placement and fields | Behavior |
|---|---|---|
| Door (`GateKind.Switch`) | `Gate` on a floor cell: `Id`, `Kind`, `Opens on flag` (`Flag`) | Closed until its flag is set; a lever event sets it |
| Lever | Palette `Lever (give it a touch event)` (prop letter `u`) plus a confirm `Event` whose dialogue runs `SetFlag` | Shows pulled once its flag is set |
| Key door (`GateKind.Key`) | `Gate`: `Key item` (`KeyItemId`), `Key is used up` (`ConsumeKey`) | Confirm while facing it with the key in the bag opens it for good; without the key the toast reads `It's locked. It needs the <key>.` |
| Secret passage (`GateKind.Secret`) | `Gate` on a wall cell | Looks like a wall and can be walked through; once found it shows as floor |
| Trap (`TrapDef`) | `Trap` on a floor cell: `Damage % of max HP`, `Hidden`, `Ambush fight` (`EncounterId`) | Costs every hero that percent of max HP (never below 1 HP) and starts the fight if one is set |
| Mimic chest | `Chest` with `Mimic fight` (`ChestDef.EncounterId`) | Opening it starts the fight; after a win the chest gives its loot |

A hidden trap fires once, then shows as an open pit. A visible trap (`Hidden` off) shows spikes and hurts every time the party crosses it.

Gimmicks keep their state in flags:

| Flag | Set when |
|---|---|
| `gate:<mapId>:<gateId>` | A key door opens or a secret passage is found (when the gate's `Flag` is empty) |
| `trap:<mapId>:<x>,<y>` | A hidden trap fires |
| `mimic:<mapId>:<x>,<y>` | A mimic fight is won |
| `visited:<mapId>` | The party arrives in a `Town` map |

## Camp fires

A camp fire is the prop letter `v` (palette `Camp fire`) with a confirm event next to it or on it. In the sample game the event runs the shared `camp_rest` dialogue: `Rest by the fire?`, and `Rest` runs `HealParty` and `OpenSave`, which opens the save slots after the page. Old Mine, Frost Cavern, and Hollow Ruins each have one camp.

## Waystones and the region map

A waystone is the prop letter `y` (palette `Waystone`) with a confirm event whose dialogue runs `FastTravel`. It opens the `Travel` list with every visited town that has `Travel point` on, except the town the party stands in. The start map always counts as visited. Beside the list, a region map shows every map on a grid laid out from the warps (`WorldRules.RegionLayout`), with the selected town ringed. Picking a town moves the party to its `Travel x` / `Travel y` cell. Sample: Brookvale and Sandmere each have a waystone and a travel point.

## Return point and the Return Stone

`Return map` with its `Arrive at` cell (`ReturnMap`, `ReturnX`, `ReturnY`) is where an item with `Return Home` sends the party from this map. Using the item in the field `Items` menu takes one and moves the party at once. On a map with no return point the toast reads `It has no power here.` and nothing is used. Sample: the `Return Stone` (60 G, `bazaar`) leads from Old Mine and Whisperwood to Brookvale, and from Dune Sea, Frost Cavern, and Hollow Ruins to Sandmere.

## Sample gimmicks

| Map | Gimmicks |
|---|---|
| `old_mine` | Key door `mine_side_door` (`rusty_key`), mimic chest (`mimic_fight`), camp fire |
| `frost_cavern` | Two levers (`frost_lever_1`, `frost_lever_2`), each opening one switch door, camp fire |
| `hollow_ruins` | Secret passage `ruins_hidden_way`, three hidden traps (one starts `ruins_guard`), a row of five visible spike traps, camp fire |

## Workflow

1. On the `Maps` tab, turn on the `Gimmicks` layer, choose `Place` -> `Gate`, and click a floor cell for a door or a wall cell for a secret passage.
2. For a switch door, paint a lever with the palette, place a confirm `Event` on it, and give its dialogue a `SetFlag` effect with the door's `Opens on flag`.
3. Choose `Place` -> `Trap` and set `Damage % of max HP`, `Hidden`, and an optional `Ambush fight`.
4. Select a chest and set `Mimic fight` to turn it into a mimic.
5. In `Return and Travel`, set `Return map` and its `Arrive at` cell on dungeons and fields, and turn on `Travel point` with its `Arrive at` cell on towns that have a waystone.

## Check your result

Run `Validate`: a switch door with no flag, an unknown key item, a gate with no id or outside the map, a trap on a cell nobody can step on, an unknown trap or mimic encounter, and an unwalkable return or travel cell are errors. In `▶ Play Test`, pull the lever, cross the door, and use a waystone to check the travel list.

## Related pages

- [Chests and events](chests-and-events.md)
- [Maps](../studio/maps.md)
- [Warps and locked doors](warps-and-doors.md)
- [Save slots](../saves/save-slots.md)
