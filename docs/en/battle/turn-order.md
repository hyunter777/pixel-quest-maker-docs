# Turn order

Understand how round-based party combat collects commands, shows the turn order, orders combatants by speed, resolves actions into `BattleEvent` logs, opens random battles with a preemptive strike or an ambush, fills the burst gauge, and handles victory, fleeing, and defeat.

## Prerequisites

- Overview of [Rules and events](../concepts/rules-and-events.md).

## Entry point and battle flow

**Core API:** `BattleRules.Start`, `BattleRules.CanUse`, `BattleRules.PredictOrder`, `BattleRules.ResolveRound`, `BattleRules.Finish`  
**Runtime director:** `QuestDirector.Battle.cs` + `SideBattleView`

| Symbol | Values / Members | Role |
|---|---|---|
| `CommandKind` | `Attack`, `Skill`, `Item`, `Defend`, `Flee`, `Burst` | Commands collected once per living hero each round |
| `BattleCommand` | `Kind`, `Actor`, `SkillId`, `ItemId`, `TargetSide`, `TargetIndex` | Input command submitted to `BattleRules.ResolveRound` |
| `BattleOpening` | `Normal`, `Preemptive`, `Ambush` | How a random battle opens |
| `BattleOutcome` | `Ongoing`, `Victory`, `Defeat`, `Fled` | End-of-round battle state |
| `BattleEventKind` | `ActionStart`, `Damage`, `Heal`, `RestoreMp`, `Miss`, `Defeated`, `FleeFailed`, `Fled`, `NoEffect`, `Victory`, `Defeat`, `StatusAdded`, `StatusRemoved`, `StatusResisted`, `TurnSkipped`, `Revived`, `Charging`, `PhaseChange`, `EnemyFled` | Ordered events played by `SideBattleView` |
| `BattleRewards` | `Exp`, `Gold`, `Drops`, `LevelUps` | Returned by `BattleRules.Finish` on `Victory` |

## The battle screen

Battles are shown at 1x, the same pixel grain as the field. While commands are chosen, a turn order strip of faces (top right) shows this round's order as speed tells it now (`BattleRules.PredictOrder`): each hero's bust and each foe's face. The party panel runs along the bottom with the heroes two by two: each card stacks HP over MP, each with its gauge and numbers, and shows the burst gauge in a brass frame with quarter notches. The skill and item lists open over the panel's left column, with the hero's MP on the title line and the chosen entry's note to the right, so the field stays clear. A target reacts on the frame the blow lands, while the effect plays out. Each foe has a slim HP gauge under its shadow.

## Round resolution sequence

1. `QuestDirector` collects one `BattleCommand` per living hero (`BeginCommandCollection`) and passes the list to `BattleRules.ResolveRound`.
2. If any hero chose `Flee` (`CanFlee = true`), `BattleRules` rolls `FleeChancePercent` plus every standing hero's `Flee +%` gear bonus before other actions: success ends the battle (`BattleOutcome.Fled`); failure emits `FleeFailed` and skips the remaining party commands for that round.
3. All `Defend` commands set `Combatant.Defending = true` before turns execute, reducing incoming damage by `RulesDef.DefendDamagePercent`. A defending hero also recovers `RulesDef.DefendMpPercent` of max MP (at least 1).
4. Living combatants act in speed order (`BuildOrder`; ties: party first, then lower index). Speed is `Spd`, x1.5 with `Haste`, x0.5 with `Slow`. A `Stun`ned actor loses its turn and the stun ends; a sleeping actor emits `TurnSkipped`.
5. On an enemy's turn, a new boss phase comes first, then a rare foe's run-away roll, then a charged move lands, or its script picks an action (see [Elements and foe scripts](elements-and-scripts.md)).
6. Plain attacks and `Physical` skills can miss (the target's evasion; `Blind` makes the attacker miss more). Damage and healing apply `RulesDef.DamageVariancePercent` (`[100 - spread, 100 + spread]`), `CritChancePercent` plus gear `Crit +%` (x1.5), and the target's element rate.
7. At round end, `EndOfRoundStatuses` applies `Poison` damage (never below 1 HP), applies `Regen` and gear regen healing, and decrements remaining status rounds.
8. On `Victory`, `BattleRules.Finish` revives knocked-out heroes to 1 HP, awards `Exp` (`PartyRules.GainExp`), `Gold`, `Drops` (nothing from a foe that ran away), increments `BattlesWon`, updates `DefeatEnemies` quests, and sets `EncounterDef.WinFlag`. Element rates seen during the battle stay known. On `Defeat`, the `Defeated` menu offers `Retry the battle` (restores the party, bag, and gold from before the battle and starts the same fight) or `Wake up in town`, which heals the party, halves `GameState.Gold`, and teleports to `RespawnMap` / `RespawnX` / `RespawnY` (falling back to `RulesDef.StartMap`).

## Preemptive strikes and ambushes

A random battle (a step encounter) rolls its opening at the start: `PreemptivePercent` for a preemptive strike, then `AmbushPercent` for an ambush. A fight with a boss, and every fixed battle started by a dialogue, trap, or mimic, opens normally.

| Opening | Banner | Effect |
|---|---|---|
| `Preemptive` | `Preemptive strike!` | The enemies lose round 1 |
| `Ambush` | `Ambush!` | The party loses round 1, and `Defend` does not count in that round |

## Burst gauge

Each hero has a burst gauge from `0` to `100` that starts empty in every battle. It fills by `BurstPerAction` when the hero attacks or uses a skill, and by `max(1, damage x BurstPerHurt / max HP)` when the hero is hurt. When it is full, the first command becomes `Burst`: the hero's own burst move (`HeroDef.BurstSkillId`). It costs no MP, works while `Silence`d, and empties the gauge. Press `Left` / `Right` on that row to switch back to `Attack`. With `BurstPerAction` and `BurstPerHurt` at `0`, the gauge stays empty.

## Auto battle

Press `Tab` (gamepad: the north button) while choosing commands to turn on auto battle. Each hero attacks the foe with the lowest HP (or uses `Defend` if there is none).

| State | On-screen plate (top left) | Input |
|---|---|---|
| On | `AUTO ON   <Cancel key>: STOP` | Press `Cancel` to stop |
| Off | `TAB: AUTO` | Press `Tab` (gamepad: north button) to start |

## Figure

![In-game SideBattleView during command selection for the 4-hero party.](../../assets/battle-turn-order.png)

In-game `SideBattleView` during command selection for the 4-hero party.

## Check your result

Verify battle round resolution in `▶ Battle Test` or via `Play Test Here` next to a target encounter.

## Related pages

- [Skills and status effects](skills-and-statuses.md)
- [Bosses and fixed battles](bosses-and-fixed-battles.md)
- [Balancing battles](balance-tool.md)
