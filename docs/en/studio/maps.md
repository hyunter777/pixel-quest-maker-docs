# Maps

Design tile maps on the `Maps` tab of Quest Studio using the grid editor, terrain/prop palette, placement layers (`Npcs`, `Warps`, `Chests`, `Events`, `Gimmicks`), encounter table, return and travel points, and `Play Test Here`.

## Prerequisites

- `QuestDatabaseAsset` open in `Tools/Pixel Quest RPG Maker/Quest Studio`.
- NPCs, encounters, items, and dialogues created for map placements.

## Entry point and reference controls

**Studio path:** `Tools/Pixel Quest RPG Maker/Quest Studio` -> `WORLD` -> `Maps`  
**Storage:** Inline `List<MapEntry>` inside `QuestDatabaseAsset.Maps`

| Card / Control | Fields / Tools | Purpose |
|---|---|---|
| `Map Settings` | `Id`, `Name`, `Kind` (`Town`, `Field`, `Dungeon`), `Look` (`Village`, `Dungeon`, `Forest`, `Desert`, `Ice`, `Ruins`), `Music` (`(from look)` or `Audio/Bgm` clip) | Map identity, rule category, visual look, and music track |
| Size & Encounters | `Size (cells)` + `Resize` (`4`..`96`), `Steps between battles` (`StepsMin`–`StepsMax`), `Only in tall grass`, `Random battles (empty = none)` (`EncounterId`, `Weight`) | Resizes `MapDef.Rows` and configures weighted random encounters |
| `Map Edges` | `Top`, `Bottom`, `Left`, `Right` (a map or `(closed)`), `Shift`, `Go` | Joins a side to a neighbour map, both ways: the party walks over and the screen slides (see [Joined map edges](../world/warps-and-doors.md#joined-map-edges)) |
| `Return and Travel` | `Return map` + `Arrive at` (`ReturnMap`, `ReturnX`, `ReturnY`), `Travel point` + `Arrive at` (`TravelPoint`, `TravelX`, `TravelY`) | Where a `Return Home` item sends the party from this map; whether waystones list this town, and the cell the party arrives on |
| Toolbar | `Paint`, `Rect`, `Pick`, `Select`, `Place` + kind (`Npc`, `Warp`, `Chest`, `Event`, `Gate`, `Trap`), `Art` (the map in the game's own art; off = one colour per cell kind with prop letters), layer toggles (`Npcs`, `Warps`, `Chests`, `Events`, `Gimmicks`), `Zoom` (`12`..`32` px) | Edits cells, selects/drags placements, toggles overlays, zooms grid |
| Palette | `.` Ground, `,` Path, `"` Tall grass, `#` Wall / tree, `~` Water, `h` House, `s` Stall, `u` Lever (give it a touch event), `v` Camp fire, `y` Waystone, `Prop letter` (`a`..`z` except `c`) | Selects cell character brush |
| Placement Inspector | Contextual fields for `NpcPlacement`, `WarpDef`, `ChestDef`, `MapEventDef`, `GateDef`, `TrapDef` | Edits flags, warp targets/conditions, chest loot, event triggers, gates, and traps |
| NPC: `Wander (cells)` | `NpcPlacement.Wander` slider (`0`..`5`) | `0` = stands still; otherwise the NPC strolls within this many cells of its placement |
| Chest: `Mimic fight` | `ChestDef.EncounterId` | `(a plain chest)` or the fight a mimic chest starts when opened |
| Event: `On confirm (else on step)`, `On arriving on the map`, `Once` | `MapEventDef.OnTouch`, `OnEnter`, `Once` | `On arriving on the map` runs the event when the party arrives on the map; `X` / `Y` are not used and the cell shows a `*` marker (see [Chests and events](../world/chests-and-events.md)) |
| Gate | `Id`, `Kind` (`Switch`, `Key`, `Secret`), `Opens on flag`, `Key item`, `Key is used up` | A door, a locked door, or a hidden passage (see [Gimmicks and travel](../world/gimmicks-and-travel.md)) |
| Trap | `Damage % of max HP`, `Hidden`, `Ambush fight` | A trap floor |
| `Play Test Here` | `Story point`, `Party level (0 = story)`, `Full party`, `Best gear`, `No random battles` | Right-click any walkable cell to launch `PlayTestLauncher.LaunchHere` |

## Workflow

1. Open `Maps` and select a map or click `+ New` (creates a `20x14` `Town` map).
2. Configure `Id`, `Name`, `Kind`, `Look`, and `Music` in `Map Settings`.
3. Use `Paint`, `Rect`, and `Pick` with the palette swatches or `Prop letter` input to lay out ground, paths, walls, water, grass, props, levers, camp fires, and waystones.
4. Switch to `Place`, select `Npc`, `Warp`, `Chest`, `Event`, `Gate`, or `Trap`, and click a cell to place it (for `Npc`, the inspector's `Person` list picks who; `(a new person)` makes a villager with a walk sheet and a Hello line each click; a new `Warp` leads to the first other map); use `Select` to edit properties in the right inspector, drag to move, or right-click to remove, `Set Start Here`, or start `Play Test Here`.
5. Configure `Steps between battles` and `Random battles` if the map has encounters, and fill `Return and Travel`.

Placement rules: NPCs need a walkable cell, a warp and an event do not share a cell, a gate stands on open ground (or on a wall for a hidden passage), and a trap needs a floor cell.

## Wandering NPCs

With `Wander (cells)` above `0`, the NPC steps to a random neighbour cell every few seconds and stays within that many cells of its placement on each axis. It never steps onto the party, a warp, gate, chest, trap, or another event cell. Positions are not saved and reset when the party leaves the map. `Validate` accepts `0`..`9`. Sample: Nell strolls by the Brookvale well.

## Figure

![Quest Studio Maps tab showing grid editor, palette, layers, placement inspector, and Play Test Here.](../../assets/studio-maps.png)

Quest Studio `Maps` tab showing grid editor, palette, layers, placement inspector, and `Play Test Here`.

## Check your result

Run `Validate` to check that all warps point to valid walkable cells, `MapDef.Rows` have uniform width, and chests sit on `'c'` cells (note: placing a `ChestDef` marks the cell `'c'` automatically, and removing a map is blocked if a warp or a joined edge of another map leads to it).

## Related pages

- [Map layout and looks](../world/maps-and-looks.md)
- [Warps and locked doors](../world/warps-and-doors.md)
- [Chests and events](../world/chests-and-events.md)
- [Play Test Here](../playtesting/play-test-here.md)
