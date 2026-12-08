# Skills and status effects

Configure skill formulas (`SkillKind`), target scopes (`TargetKind`), and the ten battle status effects (`StatusKind`) along with status immunities and cure behavior.

## Prerequisites

- Skills created on the `Skills` tab in Quest Studio.

## Entry point and skill/status definitions

**Studio path:** `Tools/Pixel Quest RPG Maker/Quest Studio` -> `PARTY & COMBAT` -> `Skills`  
**Core types:** `SkillDef`, `SkillKind`, `TargetKind`, `StatusKind`, `StatusApply`, `EnemyDef.Immune`, `ItemDef.Immune`

| `SkillKind` | Formula / Behavior |
|---|---|
| `Physical` | `max(1, Atk x Power / 100 - Def / 2)`; `Atk` is `x0.75` with `Weaken`, the target's `Def` is `x1.5` with `Fortify`; can miss against evasion |
| `Magic` | `max(1, Mag x Power / 100 - Def / 4)`; `Mag` is `x0.75` with `Weaken`; always lands |
| `Heal` | Restores HP using `Mag` and `Power`% with variance; never critical |
| `Support` | Deals zero damage and heals nothing; only applies `Statuses` and `Cures` |
| `Revive` | Revives knocked-out allies with `Power`% of `MaxHp` (`Power = 0` defaults to `25%`, at least 1 HP) |

| `StatusKind` | Effect | Duration & Clearing |
|---|---|---|
| `Poison` | Loses `max(1, MaxHp / 10)` HP at round end; stops at `1` HP | `1`..`9` rounds (`StatusApply.Rounds`) |
| `Sleep` | Skips the combatant's turn (`BattleEventKind.TurnSkipped`) | Clears when damaged by a waking hit or when rounds expire |
| `Silence` | Blocks `Skill` commands (`Attack`, `Item`, and `Defend` still work) | `1`..`9` rounds |
| `Weaken` | Multiplies `Atk` and `Mag` by `0.75` (`75%`) | `1`..`9` rounds |
| `Fortify` | Multiplies `Def` by `1.5` (`150%`) | `1`..`9` rounds |
| `Regen` | Restores `max(1, MaxHp / 10)` HP at round end (gear `Regen %` adds to it) | `1`..`9` rounds |
| `Blind` | Plain attacks and physical skills miss half the time, on top of the target's evasion | `1`..`9` rounds |
| `Stun` | Loses its next turn, then the stun ends; damage does not end it | Ends with the lost turn |
| `Haste` | `Spd` x1.5 for the turn order | `1`..`9` rounds |
| `Slow` | `Spd` x0.5 for the turn order | `1`..`9` rounds |

## Workflow

1. Assign `SkillKind` and `TargetKind` (`OneEnemy`, `AllEnemies`, `OneAlly`, `AllAllies`, `Self`) on each `SkillDef`.
2. Add `StatusApply` rows (`Kind`, `ChancePercent`, `Rounds` `1..9`) to inflict statuses on surviving targets (targets knocked out by the hit receive no statuses).
3. Re-applying an existing `StatusKind` refreshes `RoundsLeft` without stacking; knocked-out combatants and finished battles clear all statuses (nothing persists outside battle).
4. Add `StatusKind` entries to `EnemyDef.Immune` to make bosses or specific enemies emit `StatusResisted`, or to `Immune to` on armor and accessories (`ItemDef.Immune`) to protect the wearer (sample: `clarity_amulet` blocks `Sleep` and `Silence`). Weapons can also try statuses on each plain attack (`On hit`, sample `venom_dagger`).
5. Add `Cures` (`StatusKind`) to `SkillDef` or `ItemDef` (such as `cleanse`, `antidote`, `clear_herb`, `bell_tonic`, `eye_drops`) to remove active statuses.

For elements, weak points, and hit chance, see [Elements and foe scripts](elements-and-scripts.md).

## Figure

![In-game battle showing active status badges (Poison, Sleep, Silence, Weaken, Fortify, Regen).](../../assets/battle-statuses.png)

In-game battle showing active status badges (`Poison`, `Sleep`, `Silence`, `Weaken`, `Fortify`, `Regen`).

## Check your result

Test status application, resistance, and cures directly in `▶ Battle Test` on an enemy with `Immune` flags configured.

## Related pages

- [Skills](../studio/skills.md)
- [Enemies](../studio/enemies.md)
- [Turn order](turn-order.md)
- [Effect and condition reference](../reference/effects-and-conditions.md)
