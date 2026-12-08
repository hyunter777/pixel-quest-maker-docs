# Elements and foe scripts

Give skills, items, and foes an element, set weak points and resistances, make physical hits miss, and script how each foe acts, including boss phases, charged moves, and rare foes that run away.

## Prerequisites

- Skills, items, and enemies created in `Tools/Pixel Quest RPG Maker/Quest Studio`.
- Overview of [Turn order](turn-order.md).

## Entry point and element rates

**Studio paths:** `Enemies` tab -> `Elements and Evasion`, `Battle Script`, `Boss Phases`; `Skills` tab -> `Use` (`Element`, `Charge`); `Items` tab -> `Use` (`Element`) and `Special Effects`  
**Core types:** `Element`, `ElementRate`, `EnemyActionRule`, `AiCondition`, `AiTarget`, `EnemyPhase`, `BattleOpening`

There are six elements. `Element.None` is the plain element and the Studio and the battle screen show it as `Physical`.

| `Element` | Shown as |
|---|---|
| `None` | `Physical` |
| `Fire`, `Ice`, `Thunder`, `Light`, `Dark` | Their own names and icons |

Every enemy has a rate per element (`EnemyDef.Elements`; a missing element is `100`). The rate is the percent of damage the foe takes:

| Preset in Studio | Rate | Result on the battle screen |
|---|---|---|
| `Weak (150)` | `150` | Damage x1.5, popup `WEAK!` |
| `Normal (100)` | `100` | Plain damage |
| `Resist (50)` | `50` | Damage halved, popup `RESIST` |
| `Null (0)` | `0` | No damage and no status, popup `NULL` |
| `Absorb (-100)` | `-100` | The hit heals the foe, popup `ABSORB` |
| `Custom` | Any number | Any other percent |

Where a hit takes its element from:

| Action | Element |
|---|---|
| `Attack` (plain attack) | The weapon's `Attack Element` (`ItemDef.Element` on the worn weapon) |
| `Physical`-kind skill whose `Element` is `Physical` (`None` in code) | The weapon's element |
| `Physical` or `Magic` skill with an element | The skill's `Element` |
| Damage item (bomb) | The item's `Element` |

Heroes take element damage through their gear: each worn piece's element resistances (`ItemDef.Resists`) multiply together, and two absorbing pieces still absorb.

## Weak points the party has seen

When a hit with a rate other than `100` lands on a foe, the party learns that rate. The flag `weak:<enemyId>:<Element>` is set (`BattleRules.RateFlag`) and stays in the save. When the cursor targets a foe, a plate shows its name, a `WEAK` label with the icons of known weak elements, and the known `RESIST` / `NULL` / `ABSORB` rates. A foe with rates the party has not found yet shows `? ? ?`.

## Hit chance and evasion

- Plain attacks and `Physical` skills can miss. The chance to miss is the target's evasion: `Evade %` on an enemy, and the sum of `Evade +%` on a hero's gear (each capped at `95`).
- A `Blind` attacker misses half of the hits that evasion lets through.
- `Magic` skills, heals, and items always land. Items never deal a critical hit.
- A missed hit carries no status.

## Battle scripts

A foe with an empty `Battle Script` uses the default: each turn, `Skill Chance %` picks a random skill it has the MP for, otherwise it attacks a random hero. A foe with script rules reads them top to bottom on each turn. The first rule whose condition holds, whose skill is usable, and whose chance roll passes decides the action. When no rule wins, the foe attacks a random hero.

| Field | Values | Meaning |
|---|---|---|
| Condition (`AiCondition`) | `Always`, `HP at or below` (`HpBelow`), `Every N rounds` (`EveryNRounds`), `First round` (`FirstRound`), `Foes at most` (`AlliesAtMost`), `HP above` (`HpAbove`) | When the rule can fire |
| Value | `int` | HP percent, round step (`3` = rounds 3, 6, 9), or the number of standing foes, by condition |
| Skill | Skill ID or `(attack)` | The move; `(attack)` is a plain attack |
| Target (`AiTarget`) | `Random`, `Lowest HP` (`LowestHp`), `No status yet` (`NoStatus`), `Highest HP` (`HighestHp`) | Who a single-target move aims at; ally moves aim at the most hurt ally |
| Chance | `0`..`100` | Rolled when the condition holds |

A rule is skipped when its skill is unknown, costs more MP than the foe has, the foe is `Silence`d, it is a self buff the foe already has, or it is a heal while no ally is hurt.

## Boss phases

`Boss Phases` (`EnemyDef.Phases`) are listed highest `At HP %` first. The first time the foe starts a turn at or below that HP percent, the battle banner shows the phase `Line` and the phase `Statuses` are put on the foe (for example `Haste` or `Fortify`). Each phase runs once. `Validate` warns when the phases are out of order.

## Charged moves

A skill with `Charge` on is a big move a foe announces. On the turn the foe picks it, the battle shows `<name> gathers power!` and nothing else happens. On its next turn the move lands on the same target, so the party can `Defend` in between. Heroes use a `Charge` skill at once. In the sample game, five boss foes each have one charged move: `ogre_chief_quake`, `thornback_troll_crush`, `dune_wyrm_sandstorm`, `hollow_king_eclipse`, and `ember_tyrant_inferno`.

## Rare foes that run away

`Runs Away %` (`EnemyDef.EscapePercent`) is the chance, at the start of each of the foe's turns, that it runs away instead of acting. A foe that ran away gives no EXP, gold, or drops. When the last foe runs away, the battle ends. Bosses never run away, whatever the value; `Validate` warns about a boss with `Runs Away %` above `0`.

Sample rare foes: `Gilded Slime` (`forest_gilded`) and `Crystal Lizard` (`desert_crystal`). Both have `40` evade, run away at `45`%, take no damage from four of the five named elements, have one weak element (`Thunder` for the slime, `Light` for the lizard), and have very low HP, so plain attacks and the weak element finish them.

## Workflow

1. On the `Skills` tab, set `Element` on fire, ice, thunder, light, and dark skills, and turn on `Charge` for a boss's big move.
2. On the `Items` tab, set `Element` on bombs and `Attack Element` on elemental weapons; add element resistances under `Special Effects` on armor and accessories.
3. On the `Enemies` tab, open `Elements and Evasion`, pick a preset per element, and set `Evade %` and, for a rare foe, `Runs Away %`.
4. Add `Battle Script` rules with `+ Rule`, order them with `▲`, and add `Boss Phases` with `+ Phase` and `+ Status`.
5. Click `▶ Battle Test` and target the foe to check the weak point plate.

## Check your result

Run `Validate`: an unknown script skill is an error, and a script skill that costs more than the foe's MP, phases out of order, and a boss that runs away are warnings. In `▶ Battle Test`, a hit on a weak point shows `WEAK!` and the target plate lists it afterwards.

## Related pages

- [Turn order](turn-order.md)
- [Skills and status effects](skills-and-statuses.md)
- [Bosses and fixed battles](bosses-and-fixed-battles.md)
- [Enemies](../studio/enemies.md)
- [Items](../studio/items.md)
