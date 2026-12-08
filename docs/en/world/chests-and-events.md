# Chests and events

Place one-time treasure chests and mimics (`ChestDef`), step, confirm, and arrival map events (`MapEventDef`), and flag-controlled NPC placements (`NpcPlacement`) using deterministic `WorldRules` flags.

## Prerequisites

- Maps authored on the `Maps` tab in Quest Studio.
- Items and dialogues created for chest contents and event scripts.

## Entry point and placement fields

**Studio path:** `Tools/Pixel Quest RPG Maker/Quest Studio` -> `WORLD` -> `Maps` -> `Place` (`Chest`, `Event`, `Npc`)  
**Core types:** `ChestDef`, `MapEventDef`, `NpcPlacement`, `WorldRules.Step`, `WorldRules.Interact`, `InteractResult`, `InteractKind`

| Placement | Key Fields | Flag & Rule Behavior |
|---|---|---|
| `ChestDef` | `X`, `Y`, `ItemId` (empty = gold only), `Count`, `Gold`, `EncounterId` (`Mimic fight`) | Requires `'c'` prop cell; sets `"chest:<mapId>:<x>,<y>"` when opened via `WorldRules.Interact`; a mimic starts its fight first and gives its loot after a win |
| `MapEventDef` | `Id`, `X`, `Y`, `OnTouch`, `OnEnter`, `Once`, `Conditions`, `DialogueId` | `OnTouch = false` fires on step (`!` vs `»` marker); `OnTouch = true` fires on confirm; `OnEnter = true` fires on arrival (`*` marker); `Once = true` sets `"event:<mapId>:<Id>"` |
| `NpcPlacement` | `NpcId`, `X`, `Y`, `Facing`, `ShowFlag`, `HideFlag`, `Wander` | Visible only while `ShowFlag` is empty or set, and `HideFlag` is empty or unset (`WorldRules.NpcPresent`); `Wander > 0` lets the NPC stroll (see [Maps](../studio/maps.md)) |

## Workflow

1. On the `Maps` tab, choose `Place` -> `Chest` and click a cell; Studio marks the cell `'c'`. Select it to set `ItemId`, `Count`, and `Gold`.
2. Choose `Place` -> `Event` and click a cell. Set a unique `Id`, choose `On confirm (else on step)` (`OnTouch`) and `Once`, pick `Dialogue`, and optionally add `Runs when` (`Conditions`).
3. Choose `Place` -> `Npc` and click a walkable cell. Set `NpcId`, `Facing`, and optional `Show flag` / `Hide flag` (for example `HideFlag = <boss>_defeated` on a boss NPC, or `HideFlag = joined_cleric` on a recruitable hero NPC).
4. Drag placements with the `Select` tool to reposition them cleanly.

Levers, doors, traps, camp fires, and waystones are built from the same events and placements; see [Gimmicks and travel](gimmicks-and-travel.md).

## Arrival events

Turn on `On arriving on the map` (`MapEventDef.OnEnter`) to run an event when the party arrives on the map: a new game, a load, a warp, travel, or waking up after a defeat.

- The event's `Conditions` are checked first; a `Once` event runs one time only.
- `X` / `Y` are not used (the cell only holds the `*` marker), and `OnEnter` wins over `OnTouch`.
- `Validate` warns about an `OnEnter` event that is not `Once` and has no condition, because it would run on every arrival.

Sample: the opening scene is a `Once` arrival event on Brookvale. A tremor shakes the village and the elder names the sealed ruins past the eastern desert and the goblins in the Old Mine.

## Number variable example: the wishing well

Brookvale's well at `(23, 12)` stacks three confirm events on one cell; the first whose conditions hold runs:

| Event | Conditions | Effect |
|---|---|---|
| `well_reward` (`Once`) | `VariableAtLeast well_coins 5` | Gives a `Lucky Charm` and 3 `Quiet Incense` |
| `well_wish` | `HasGold 10` | Choice `Toss in 10 gold.`: `TakeGold 10`, `AddVariable well_coins 1` |
| `well_look` | — | Description only |

## Figure

![In-game party opening a chest (c) and triggering a touch event (!) on a dungeon map.](../../assets/world-chests-events.png)

In-game party opening a chest (`c`) and triggering a touch event (`!`) on a dungeon map.

## Check your result

Run `Validate` to verify every `ChestDef` has a valid `ItemId` or `Gold > 0`, every `MapEventDef` points to an existing `DialogueId`, and no two placements collide unintentionally.

## Related pages

- [Maps](../studio/maps.md)
- [Bosses and fixed battles](../battle/bosses-and-fixed-battles.md)
- [Story flags and ending](../story/flags-and-ending.md)
