# Enemies

Author enemies and bosses on the `Enemies` tab of Quest Studio with an animated `Battle Look` preview, stat grid, skill picker, element rates and evasion, a battle script, boss phases, an item drop table, and status immunity toggles.

## Prerequisites

- `QuestDatabaseAsset` open in `Tools/Pixel Quest RPG Maker/Quest Studio`.
- A portrait `Sprite` (`Art/Units/<id>.png`) and optional 7-pose battle sheet (`Art/Battle/<id>_battle.png`).

## Entry point and reference fields

**Studio path:** `Tools/Pixel Quest RPG Maker/Quest Studio` -> `PARTY & COMBAT` -> `Enemies`  
**Asset menu:** `Assets > Create > Pixel Quest RPG Maker > Enemy` (`EnemyAsset`, stored in `Assets/PixelQuest/Content/Enemies/`)  
**Wizard:** `+ New Enemy` in the Studio topbar (`NewEnemyWizard`)

| Card / Field | Type | Purpose |
|---|---|---|
| `Battle Look` | Stage + 6 pose cells | Plays `Idle` <-> `Breath` loop from `Art/Battle/<id>_battle.png`; click `Idle`, `Breath`, `Advance`, `Attack`, `Cast`, or `Hurt` to inspect poses |
| `Portrait Sprite` | `Sprite` | Used in the Studio list, dialogue portraits, and battles when no `_battle.png` sheet exists |
| `Sprite Faces Left` | `bool` | Checked when the portrait faces left |
| `Battle Scale` | `float` (`0.5`..`3.0`) | Size multiplier in `SideBattleView` (bosses commonly use `1.5`) |
| `Identity` (`Id`, `Name`, `Boss`) | `string`, `bool` (`IsBoss`) | `Boss` displays larger with `BossIntro` and prevents fleeing in all encounters containing this foe |
| `Stats` (`HP`, `MP`, `ATK`, `DEF`, `MAG`, `SPD`, `EXP`, `GOLD`) | `StatBlock`, `int` | Combat stats plus EXP and gold awarded per defeated enemy |
| `Skills` (`SkillIds`, `Skill Chance %`) | `List<string>`, `int` (`0`..`100`) | Skills the foe knows; with an empty `Battle Script`, `Skill Chance %` is the chance each turn to use a random skill it has the MP for instead of a plain attack |
| `Elements and Evasion` | `List<ElementRate>` (`Elements`), `Evade %` (`Evade`), `Runs Away %` (`EscapePercent`) | A rate per element (`Physical`, `Fire`, `Ice`, `Thunder`, `Light`, `Dark`) chosen from `Weak (150)`, `Normal (100)`, `Resist (50)`, `Null (0)`, `Absorb (-100)`, or `Custom`; the chance to dodge plain attacks and physical skills; the chance each turn to run away instead of acting |
| `Battle Script` | `List<EnemyActionRule>` (`Actions`) | Ordered rules: condition, value, skill (`(attack)` = plain attack), target, and chance; `+ Rule` adds, `▲` moves up, `✕` removes. `AI` (`AiKey`) picks who chooses the move: the built-in AI follows these rules, a [custom AI](../extending/save-data-and-battle-ai.md) comes from your code |
| `Boss Phases` | `List<EnemyPhase>` (`Phases`) | `At HP %`, `Line` (shown in the battle banner), and statuses the foe puts on itself; `+ Phase` and `+ Status` add rows |
| `Drops` (`DropDef.ItemId`, `DropDef.ChancePercent`) | `List<DropDef>` | Per-enemy item drop rolls (`0`..`100`%) executed in `BattleRules.Finish` |
| `Immune To` | `StatusKind` toggles | Statuses (`Poison`, `Sleep`, `Silence`, `Weaken`, `Fortify`, `Regen`, `Blind`, `Stun`, `Haste`, `Slow`) that never land; the battle shows `RESIST` |
| `Used In` | Read-only summary | Lists every `EncounterDef` containing this enemy ID |

See [Elements and foe scripts](../battle/elements-and-scripts.md) for how rates, evasion, scripts, phases, and running away work in battle.

## Workflow

1. Open `Enemies` and click `+ New` (which launches `NewEnemyWizard`) or select an existing `EnemyAsset`.
2. In `Identity`, set `Id`, `Name`, and toggle `Boss` if this foe is a boss.
3. Enter `HP`, `MP`, `ATK`, `DEF`, `MAG`, `SPD`, `EXP`, and `GOLD` in `Stats`.
4. Add skills in `Skills` and tune `Skill Chance %`; set weak points and resistances in `Elements and Evasion`.
5. For a smarter foe or a boss, add `Battle Script` rules and `Boss Phases`; add drop items and percentages in `Drops`.
6. Check any status immunities under `Immune To` and click `▶ Battle Test` to fight this enemy immediately.

## Figure

![Quest Studio Enemies tab showing the animated Battle Look 6-pose strip and stats.](../../assets/studio-enemies.png)

Quest Studio `Enemies` tab showing the animated `Battle Look` 6-pose strip and stats.

## Check your result

Verify the `Battle Look` stage animates cleanly (or displays `Portrait Sprite` when no sheet exists) and `▶ Battle Test` spawns the enemy at the expected `BattleScale`.

## Related pages

- [Encounters](encounters.md)
- [Bosses and fixed battles](../battle/bosses-and-fixed-battles.md)
- [Replacing sprites](../art-audio/replacing-sprites.md)
- [Play Test](../playtesting/play-test.md)
