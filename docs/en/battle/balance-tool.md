# Balancing battles

Tune progression curves, combat percentages, enemy stats, encounter weights, and battle frequency inside Quest Studio, then verify fights immediately with `▶ Battle Test` and `Play Test Here`.

## Prerequisites

- `Assets/PixelQuest/Content/QuestDatabase.asset` open in `Tools/Pixel Quest RPG Maker/Quest Studio`.
- Zero `ProblemSeverity.Error` entries in the `PROBLEMS` panel.

## Entry point and studio tuning controls

**Studio window:** `Tools/Pixel Quest RPG Maker/Quest Studio`  
**Core definitions:** `RulesDef`, `EnemyDef`, `EncounterDef`, `MapDef`, `PlayTestSetup`

| Studio Tab | Card / Section | Tunable Fields (Defaults in `RulesDef`) |
|---|---|---|
| `Rules` | `Progression` | `MaxPartySize` (`4`), `MaxLevel` (`20`), `ExpBase` (`20`), `ExpStep` (`15`), `ExpCurve` (`0`; level `L` to `L+1` requires `ExpBase + ExpStep * (L - 1) + ExpCurve * (L - 1)^2`), `MaxItemStack` (`99`) |
| `Rules` | `Battle Tuning` | `FleeChancePercent` (`60`), `CritChancePercent` (`5`), `DefendDamagePercent` (`50`), `DamageVariancePercent` (`10`) |
| `Rules` | `Battle Depth` | `DefendMpPercent`, `PreemptivePercent`, `AmbushPercent`, `BurstPerAction`, `BurstPerHurt` (all `0` by default) |
| `Enemies` | `Stats` | `HP` (`MaxHp`), `MP` (`MaxMp`), `ATK` (`Atk`), `DEF` (`Def`), `MAG` (`Mag`), `SPD` (`Spd`), `EXP` (`Exp`), `GOLD` (`Gold`) |
| `Enemies` | `Skills`, `Drops`, `Immune To` | `SkillIds`, `Skill Chance %` (`SkillChancePercent`, default `30`), `Drops` (`DropDef.ItemId`, `DropDef.ChancePercent`), `Immune` (`StatusKind`) |
| `Enemies` | `Elements and Evasion`, `Battle Script`, `Boss Phases` | Element rates, `Evade %`, `Runs Away %`, script rules, and phases (see [Elements and foe scripts](elements-and-scripts.md)) |
| `Encounters` | `Encounter` | `EnemyIds` (1 to 4 enemies), `Can Flee` (`CanFlee`), `Win Flag` (`WinFlag`), `Backdrop`, `Music` |
| `Maps` | `Map Settings` | `Steps between battles` (`StepsMin`, `StepsMax`, defaults `12`–`24`), `Only in tall grass` (`EncountersOnGrassOnly`), `Random battles` (`EncounterEntry.Weight`) |

## Playtesting presets for battle verification

- **`▶ Battle Test`** (`Enemies` tab, `Encounters` tab, or Studio topbar): Launches combat directly against the selected enemy (3-enemy group `__playtest_enemy`) or the selected `EncounterDef`.
- **`Play Test Here`** (`Maps` tab right-click on a walkable cell): Tests encounters at a chosen map and story progression point using `PlayTestSetup.StoryPoints`:
  - `Start` (Lv 0/1), `After Old Mine` (Lv 4), `After Thornback Troll` (Lv 6), `After Dune Wyrm` (Lv 9), `After Frost Warden` (Lv 10), `Before Hollow King` (Lv 13)
  - Optional overrides: `Party level (0 = story)` (`0`..`99`), `Full party`, `Best gear`, and `No random battles`.

## Workflow

1. Open `Rules` in Quest Studio to tune `ExpBase`, `ExpStep`, `ExpCurve`, the `Battle Depth` values, `FleeChancePercent`, `CritChancePercent`, `DefendDamagePercent`, and `DamageVariancePercent`.
2. Open `Enemies` to balance `HP`, `MP`, `ATK`, `DEF`, `MAG`, `SPD`, `EXP`, `GOLD`, `Skill Chance %`, element rates, `Evade %`, `Drops`, and `Immune To` flags.
3. Open `Encounters` to compose 1-to-4 enemy groups, verify placement in `Lineup`, and set `Can Flee` or `Win Flag`.
4. Open `Maps` to adjust `Steps between battles` (`StepsMin`–`StepsMax`), `Only in tall grass`, and `Random battles` weights.
5. Click `▶ Battle Test` to test an individual enemy or encounter, or right-click a map cell and pick `Play Test Here` with a `Story point` preset and `Party level` override to test mid-game or boss balance.

## Figure

![Balancing battles in Quest Studio using Rules, Enemies, Encounters, and Play Test Here.](../../assets/battle-balance-tool.png)

Balancing battles in Quest Studio using `Rules`, `Enemies`, `Encounters`, and `Play Test Here`.

## Check your result

Verify that `Validate` passes with zero errors and that target party levels clear encounters at the intended difficulty in `▶ Battle Test` and `Play Test Here`.

## Related pages

- [Rules](../studio/rules.md)
- [Enemies](../studio/enemies.md)
- [Encounters](../studio/encounters.md)
- [Play Test Here](../playtesting/play-test-here.md)
