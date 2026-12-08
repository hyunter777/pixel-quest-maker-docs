# Encounters

Assemble 1-to-4 enemy battle groups on the `Encounters` tab of Quest Studio with a live `Lineup` stage preview, flee settings, win flags, and backdrop and music overrides.

## Prerequisites

- `QuestDatabaseAsset` open in `Tools/Pixel Quest RPG Maker/Quest Studio`.
- Enemies created on the `Enemies` tab.

## Entry point and reference fields

**Studio path:** `Tools/Pixel Quest RPG Maker/Quest Studio` -> `ADVENTURE` -> `Encounters`  
**Storage:** Inline `List<EncounterDef>` inside `QuestDatabaseAsset.Encounters`

| Card / Field | Type | Purpose |
|---|---|---|
| `Lineup` | Visual stage preview | Displays 1 to 4 enemies at their `BattleLayout.EnemyFeet` positions and `BattleScale`, with the total `Rewards: <exp> EXP · <gold> gold`; a group with a boss is labelled `Boss Fight` |
| `▶ Battle Test` | Top button | Launches `PlayTestLauncher.LaunchBattleEncounter` directly into this fight |
| `Id`, `Name` | `string` | Unique encounter ID and display name |
| `Enemies` (`EnemyIds`) | `List<string>` | 1 to 4 enemy IDs (the same ID can repeat; `BattleRules.Start` appends `" A"`, `" B"`, ...) |
| `Can Flee` | `bool` (`CanFlee`) | Allows the `Flee` command and the `Smoke Ball`; automatically overridden to locked when any enemy has `IsBoss = true` |
| `Win Flag` | `string` (`WinFlag`) | Story flag set automatically on victory in `BattleRules.Finish` (empty = none) |
| `Backdrop` | `string` (`Backdrop`) | Optional battle backdrop key overriding the current map's look |
| `Music` | `string` (`Music`) | The track this fight plays, from `Audio/Bgm`; `(battle or boss track)` = `battle`, `boss`, or `boss_final` for a boss on a `Ruins` map. A picked track also wins over music set by a dialogue's `Music` cue |
| `Used In` | Read-only summary | Lists maps (`(random)`) and dialogues (`StartBattle`) referencing this encounter |

## Workflow

1. Open `Encounters` and click `+ New` (or select an existing encounter).
2. Set `Id` and `Name`, then use `+ Enemy` (up to 4 slots) to add enemies; verify spacing in the `Lineup` card.
3. Uncheck `Can Flee` for fixed guard or boss battles and enter a `Win Flag` (such as `mine_cleared` or `<boss>_defeated`) if winning unlocks story progress or hides a boss NPC.
4. Link the encounter to a map's `Random battles` table on the `Maps` tab, to a dialogue's `EffectKind.StartBattle` effect, to a trap's `Ambush fight`, or to a chest's `Mimic fight`.
5. Click `▶ Battle Test` to fight the lineup in Play Mode.

## Figure

![Quest Studio Encounters tab showing the Lineup stage preview and Win Flag.](../../assets/studio-encounters.png)

Quest Studio `Encounters` tab showing the `Lineup` stage preview and `Win Flag`.

## Check your result

Verify `Validate` reports zero errors (every encounter requires 1 to 4 valid enemy IDs) and `Used In` confirms where the encounter can be triggered.

## Related pages

- [Enemies](enemies.md)
- [Encounter tables](../world/encounter-tables.md)
- [Bosses and fixed battles](../battle/bosses-and-fixed-battles.md)
- [Play Test](../playtesting/play-test.md)
