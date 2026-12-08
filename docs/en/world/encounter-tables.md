# Encounter tables

Configure weighted random encounters per map, step countdown intervals, and tall-grass filters so field and dungeon maps trigger battles at controlled pacing.

## Prerequisites

- Encounters authored on the `Encounters` tab in Quest Studio.
- A `Field` or `Dungeon` map on the `Maps` tab.

## Entry point and encounter fields

**Studio path:** `Tools/Pixel Quest RPG Maker/Quest Studio` -> `WORLD` -> `Maps` -> `Map Settings` (`Steps between battles`, `Random battles`)  
**Core API:** `MapDef.Encounters`, `EncounterEntry`, `WorldRules.DrawSteps`, `WorldRules.Step`

| Field | Type | Purpose |
|---|---|---|
| `StepsMin`, `StepsMax` | `int` (`Steps between battles`) | Range `[StepsMin, StepsMax]` used by `WorldRules.DrawSteps` after each battle or map entry |
| `EncountersOnGrassOnly` | `bool` (`Only in tall grass`) | When true, steps only decrement `GameState.StepsToEncounter` on `"` (`CellKind.Grass`) cells |
| `Encounters` | `List<EncounterEntry>` | Weighted encounter pool (`EncounterId`, `Weight`); empty disables random battles on the map |
| `GameState.StepsToEncounter` | `int` | Saved step counter decremented on each step (`MoveOutcome.Encounter` triggers when reaching `0`) |

## Sample region settings

| Region / Map | Recommended Level | `StepsMin`–`StepsMax` | `Only in tall grass` | Pool Count |
|---|---|---|---|---|
| `old_mine` (Mine) | 2–5 | `8`–`16` | `false` | 6 encounters |
| `whisperwood` (Forest) | 1–3 | `12`–`24` | `true` | 6 encounters (including the rare `forest_gilded`) |
| `dune_sea` (Desert) | 5–8 | `12`–`24` | `true` | 6 encounters (including the rare `desert_crystal`) |
| `frost_cavern` (Snow) | 7–10 | `10`–`18` | `false` | 5 encounters |
| `hollow_ruins` (Ruins) | 9–12 | `10`–`18` | `false` | 5 encounters |

## Workflow

1. Open a field or dungeon map on the `Maps` tab.
2. In `Map Settings`, set `Steps between battles` (`StepsMin` and `StepsMax`) and toggle `Only in tall grass` for outdoor `Field` maps containing `"` grass cells.
3. Click `+` next to `Random battles (empty = none)`, select each `EncounterId`, and set relative integer `Weight` values.
4. Keep `Random battles` empty on `Town` maps (`brookvale`, `sandmere`) so towns remain encounter-free.

A random battle (a step encounter) can open with a preemptive strike or an ambush (`RulesDef.PreemptivePercent`, `AmbushPercent`; see [Turn order](../battle/turn-order.md#preemptive-strikes-and-ambushes)). An encounter ward item such as `Quiet Incense` stops step encounters for a number of steps (see [Items](../studio/items.md#encounter-wards)).

## Figure

![Quest Studio Maps settings card showing Steps between battles, Only in tall grass, and weighted encounters.](../../assets/world-encounters.png)

Quest Studio `Maps` settings card showing `Steps between battles`, `Only in tall grass`, and weighted encounters.

## Check your result

Run `Validate` to verify every `EncounterId` exists and `Weight > 0`, and test encounter pacing using `▶ Play Test` or `Play Test Here`.

## Related pages

- [Encounters](../studio/encounters.md)
- [Balancing battles](../battle/balance-tool.md)
- [Play Test Here](../playtesting/play-test-here.md)
