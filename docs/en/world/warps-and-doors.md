# Warps and locked doors

Connect maps with `WarpDef` cells, gate exits behind `DialogueCondition` checks with locked-door dialogues, and maintain safe town respawn coordinates when the party is defeated.

## Prerequisites

- At least two maps authored on the `Maps` tab in Quest Studio.
- Optional `DialogueDef` entries for locked-door messages (`LockedDialogueId`).

## Entry point and warp fields

**Studio path:** `Tools/Pixel Quest RPG Maker/Quest Studio` -> `WORLD` -> `Maps` -> `Place` (`Warp`) / `Select`  
**Core types:** `WarpDef`, `WorldRules.Step`, `WorldRules.WarpArrive`, `MoveOutcome.Warped`

| Field | Type | Purpose |
|---|---|---|
| `X`, `Y` | `int` | Source cell on the current map (`W` marker, or `L` marker when conditions exist) |
| `ToMap` | `string` | Target `MapDef.Id` |
| `ToX`, `ToY` | `int` | Arrival cell on `ToMap`: type it, or click the small view of the target map under the fields (green = arrival, purple = warps there) |
| `ToFacing` | `Facing` | `Down`, `Up`, `Left`, or `Right` facing after arriving |
| `Conditions` | `List<DialogueCondition>` | Empty = always open; every condition must hold via `StoryRules.CheckAll` for the warp to trigger |
| `LockedDialogueId` | `string` | Dialogue started when stepping onto a locked warp (`MoveOutcome.Event`), keeping the party on `(X, Y)` |

## Workflow

1. Open the source map on the `Maps` tab, choose `Place` -> `Warp`, and click the exit cell (for example `(27, 8)` in `brookvale`).
2. Switch to `Select`, click the warp marker, pick `To map`, then click the arrival cell on the small target map and set `Facing`.
3. To lock a warp until story progress is met (such as `dune_sea` `(41, 24)` -> `hollow_ruins` requiring `HasItem sun_sigil` and `HasItem frost_sigil`), add conditions under `Opens when (empty = always)`.
4. Select or create a `Locked dialogue` (`sealed_door` in the sample game) to explain why the passage is sealed.
5. Click `Make the way back`: it puts a warp on the target map beside the arrival cell (behind the party as it arrives) that leads back next to this warp. It refuses when the target map already leads back here or has no free cell there. Click `Go to target` to check it.

For doors inside a map (lever doors, key doors, and secret passages), and for fast travel between towns, see [Gimmicks and travel](gimmicks-and-travel.md). Arriving in a `Town` through a warp also marks it visited for waystones.

## Joined map edges

Two outdoor maps can also meet edge to edge. The party walks off one map straight onto the other, and the screen slides along instead of fading. Sample: the south gate of Sandmere opens onto the Dune Sea this way.

1. Open the map, go to the `Map Edges` card, and pick the neighbour for `Top`, `Bottom`, `Left`, or `Right`. The other map gets the way back.
2. Studio picks the smallest `Shift` at which both maps have an open cell in line. Change it to move the neighbour along that side (in cells).
3. The badge shows how many cells the party can cross, and the grid marks them with a purple bar. Open more border cells on both maps for a wider crossing.
4. Remove warps on those border cells: a warp takes the party before it reaches the edge. `Validate` warns when a warp covers the whole crossing.

| `MapEdgeDef` field | Type | Purpose |
|---|---|---|
| `Side` | `Facing` | The side of this map: `Up` (top), `Down` (bottom), `Left`, or `Right`; one neighbour per side |
| `ToMap` | `string` | The neighbour's `MapDef.Id` |
| `Offset` | `int` | Added to the row or column on the way over (the Studio's `Shift` with the opposite sign) |

- An edge has no conditions. To close the way until later, use a warp with conditions, or stand a gate or an NPC in the crossing.
- The arrival cell does not start a step event, trap, or warp, the same as after a warp. Put those one cell further in.
- `WorldRules.Step` returns `MoveOutcome.Warped` with `OverEdge` set. A custom `WorldView` that does not override `KeepMapForSlide` and `SlideIn` fades as with a warp.
- The map name shows on arrival only when it differs from the last map's name, so fields that share a name read as one place.

![The party walks from Sandmere into the Dune Sea while the screen slides.](../../assets/world-edges.png)

The party walks from one map onto its neighbour while the screen slides.

## Figure

![Quest Studio Maps inspector with a conditional WarpDef (Opens when and Locked dialogue).](../../assets/world-warps.png)

Quest Studio `Maps` inspector with a conditional `WarpDef` (`Opens when` and `Locked dialogue`).

## Check your result

Verify `Validate` reports zero `not walkable` warp destination errors and confirm in `▶ Play Test` that stepping onto a `Town` warp updates `GameState.RespawnMap`, `RespawnX`, and `RespawnY`.

## Related pages

- [Map layout and looks](maps-and-looks.md)
- [Chests and events](chests-and-events.md)
- [Conditions and effects](../story/conditions-and-effects.md)
