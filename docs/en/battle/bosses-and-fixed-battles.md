# Bosses and fixed battles

Create story-critical boss fights and fixed encounters using `EnemyDef.IsBoss`, battle scripts, boss phases, charged moves, `EncounterDef.WinFlag`, `NpcPlacement.HideFlag`, `EffectKind.StartBattle`, and `IBattleAI`.

## Prerequisites

- Boss enemy asset created on the `Enemies` tab with `Boss` (`IsBoss`) enabled.
- Boss encounter created on the `Encounters` tab.

## Entry point and boss configuration

**Studio paths:**
- `Enemies` tab -> `Identity` -> `Boss` (`EnemyDef.IsBoss`), `Battle Scale`, `Battle Script`, `Boss Phases`
- `Encounters` tab -> `Win Flag` (`EncounterDef.WinFlag`), `Can Flee` (`EncounterDef.CanFlee`)
- `Maps` tab -> NPC placement -> `Hide flag` (`NpcPlacement.HideFlag`)

| Field / API | Behavior |
|---|---|
| `EnemyDef.IsBoss` | `SideBattleView` displays the boss larger with `BossIntro(bossName)`; fleeing is locked even if `CanFlee = true`, and the battle never opens with a preemptive strike or an ambush |
| `EnemyDef.Actions` / `EnemyDef.Phases` | Battle script rules and boss phases (a banner line and self statuses at HP thresholds) |
| `SkillDef.Charge` | A big move the boss announces one turn ahead (`gathers power!`) so the party can defend |
| `EncounterDef.WinFlag` | Set automatically in `GameState.Flags` by `BattleRules.Finish` on `Victory` |
| `EncounterDef.CanFlee` | When `false`, disables the `Flee` command for fixed guard or boss battles |
| `EffectKind.StartBattle` | Dialogue effect (`Arg = encounterId`) that launches combat after the dialogue page closes |
| `NpcPlacement.HideFlag` | Set equal to `EncounterDef.WinFlag` so the boss NPC disappears once defeated |
| `BattleRules.DefaultAI` / `IBattleAI` | Default enemy AI follows the foe's battle script; with no script it picks a usable skill at `SkillChancePercent`, or attacks a living hero (`Choose(db, b, enemy)`) |

## Workflow

1. Enable `Boss` (`IsBoss = true`) on the boss `EnemyAsset`, set `Battle Scale` (for example `1.5`), configure `Immune To` flags (the sample bosses resist `Stun` and `Sleep`), and add `Battle Script` rules, `Boss Phases`, and a `Charge` skill (see [Elements and foe scripts](elements-and-scripts.md)).
2. Create an `EncounterDef` on the `Encounters` tab, assign the boss enemy, uncheck `Can Flee`, and set `Win Flag` (for example `thornback_troll_defeated`).
3. Create a boss `DialogueDef` whose first choice uses `EffectKind.StartBattle` targeting the encounter ID, and whose second choice lets the player step back.
4. Place the boss NPC on the map via `Maps` -> `Place` -> `Npc` and set `Hide flag` to the encounter's `Win Flag` (`thornback_troll_defeated`).
5. Keep boss encounters out of random `MapDef.Encounters` tables so they only trigger from their scripted dialogue or event.
6. Give the boss NPC a `Dialogue portrait` on the `NPCs` tab for a face close-up in its dialogue.

## Sample boss fights

| Encounter | Foes | Phases | Win flag |
|---|---|---|---|
| `boss_ogre_chief` | Ogre Chief + 2 Goblin Scouts | 1 | `mine_cleared` |
| `thornback_troll_fight` | Thornback Troll + 2 Moss Slimes | 1 | `thornback_troll_defeated` |
| `dune_wyrm_fight` | Dune Wyrm + Sand Wraith + Dune Lizard | 1 | `dune_wyrm_defeated` |
| `frost_warden_fight` | 2 Frost Giants (a fixed battle with no boss flag) | — | `frost_warden_defeated` |
| `hollow_king_fight` | Hollow King + Rune Gargoyle + Shade Knight | 2 | `hollow_king_defeated` |
| `ember_tyrant_fight` | Ember Tyrant (optional superboss after the ending; drops `tyrant_heart`) | 2 | `ember_tyrant_defeated` |

## Figure

![In-game boss intro banner and scaled boss sprite in SideBattleView.](../../assets/battle-boss.png)

In-game boss intro banner and scaled boss sprite in `SideBattleView`.

## Check your result

Use `Play Test Here` next to the boss NPC, trigger the dialogue, defeat the boss, and verify `WinFlag` is set and the boss NPC vanishes from the map.

## Related pages

- [Enemies](../studio/enemies.md)
- [Encounters](../studio/encounters.md)
- [Story flags and ending](../story/flags-and-ending.md)
- [Play Test Here](../playtesting/play-test-here.md)
