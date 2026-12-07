# Story flags and ending

Track world state with sorted story flags in `GameState.Flags` and connect `RulesDef.EndFlag` to trigger the game's ending screen and post-victory return.

## Prerequisites

- Global rules accessible on the `Rules` tab in Quest Studio.
- Final boss encounter or ending dialogue authored.

## Entry point and flag conventions

**Asset field:** `QuestDatabaseAsset.Rules.EndFlag` (`RulesDef.EndFlag`, set in the Studio's Rules page, `Ending` card)  
**Core API:** `GameState.Flags`, `GameState.HasFlag`, `StoryRules.SetFlag`, `StoryRules.IsGameCleared`, `RulesDef.EndFlag`

| Flag Pattern | Created By | Purpose |
|---|---|---|
| `"chest:<mapId>:<x>,<y>"` | `WorldRules.ChestFlag` | Marks a chest opened permanently |
| `"event:<mapId>:<Id>"` | `WorldRules.EventFlag` | Marks a `Once = true` map event completed |
| `gate:<mapId>:<gateId>`, `trap:<mapId>:<x>,<y>`, `mimic:<mapId>:<x>,<y>` | `WorldRules.GateFlag`, `TrapFlag`, `MimicFlag` | Opened key doors and found secret passages, fired hidden traps, beaten mimics |
| `visited:<mapId>` | `WorldRules.VisitedFlag` | Towns the party has reached (listed by waystones) |
| `weak:<enemyId>:<Element>` | `BattleRules.RateFlag` | Element rates the party has seen on a foe |
| `<WinFlag>` (e.g. `mine_cleared`, `<boss>_defeated`) | `BattleRules.Finish` (`EncounterDef.WinFlag`) | Records fixed battle victory and hides boss `NpcPlacement` via `HideFlag` |
| Custom flag (e.g. `goblin_quest_taken`, `joined_cleric`) | `EffectKind.SetFlag` / `ClearFlag` | Controls dialogue rules, NPC visibility, and locked warps |
| `RulesDef.EndFlag` (e.g. `game_cleared`) | `EffectKind.SetFlag` (e.g. `scholar_crown`) | Sets `StoryRules.IsGameCleared(db, state) == true` and triggers `EndingView` |

## Workflow

1. Keep `RulesDef.EndFlag` set to your completion flag (such as `game_cleared` in the sample game).
2. Avoid manually creating flags prefixed with `chest:`, `event:`, `gate:`, `trap:`, `mimic:`, `visited:`, or `weak:` so automatic flags stay isolated.
3. On the final encounter, set `WinFlag` (for example `hollow_king_defeated`) and set `HideFlag = hollow_king_defeated` on the boss NPC.
4. In the post-boss NPC dialogue or event (`scholar_crown`), add `EffectKind.SetFlag` (`game_cleared`) followed by `EffectKind.Warp` returning the party to a safe town cell (`brookvale`, `(14, 9)`).
5. When `StoryRules.IsGameCleared` becomes true, `QuestDirector` presents `EndingView` and returns control to exploration or title flow.
6. Content after the ending can key off the end flag: in the sample game the optional superboss NPC `ember_tyrant_npc` appears in Hollow Ruins with `ShowFlag = game_cleared` and `HideFlag = ember_tyrant_defeated`.

## Figure

![In-game EndingView dawn road and credits screen after EndFlag is set.](../../assets/story-flags-ending.png)

In-game `EndingView` dawn road and credits screen after `EndFlag` is set.

## Check your result

Verify in `Play Test Here` (`Before Hollow King` preset) that defeating the final boss and completing the post-boss dialogue triggers `EndingView` cleanly.

## Related pages

- [Rules](../studio/rules.md)
- [Chests and events](../world/chests-and-events.md)
- [Bosses and fixed battles](../battle/bosses-and-fixed-battles.md)
