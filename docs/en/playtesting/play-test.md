# Play Test

Launch full-game or single-encounter Play Mode tests directly from the Quest Studio topbar while preserving your open scene and keeping live edits active.

## Prerequisites

- `Assets/PixelQuest/Content/QuestDatabase.asset` open in `Tools/Pixel Quest RPG Maker/Quest Studio`.
- `Assets/PixelQuest/Scenes/Quest.unity` present in the project.

## Entry point and request flow

**Studio buttons:** `▶ Play Test` (topbar) and `▶ Battle Test` (topbar, `Enemies` detail, `Encounters` detail)  
**Editor & Runtime bridge:** `PlayTestLauncher` -> `PlayTestRequest` (`EditorPrefs`) -> `QuestDirector`

| Mode (`PlayTestMode`) | Launcher Method | Runtime Behavior |
|---|---|---|
| `Full` (`0`) | `PlayTestLauncher.LaunchFull(db, onValidationFailed)` | Starts a fresh run from `Rules` using `SaveService.PlayTestSlot` (`playtest.json`); the `Auto` slot is never written |
| `Battle` (`1`) | `PlayTestLauncher.LaunchBattleEnemy` / `LaunchBattleEncounter` | Initializes a new game (with optional `partyLevel`) and enters combat immediately (`__playtest_enemy` for single foes) |
| `Here` (`2`) | `PlayTestLauncher.LaunchHere(db, setup, onValidationFailed)` | Starts on a specific map cell with custom story flags, level, gear, and memory-only saving |

## Workflow

1. Click `▶ Play Test` in Quest Studio to test from the beginning, or select an enemy/encounter and click `▶ Battle Test`.
2. `PlayTestLauncher` runs `QuestDatabaseAsset.Validate()`; if any `ProblemSeverity.Error` exists, launch aborts, displays a dialog, and highlights the `PROBLEMS` panel.
3. If zero errors exist, Unity saves assets, prompts to save unsaved scene edits, writes `EditorPrefs` keys (`PixelQuest.PlayTest.*`), opens `Assets/PixelQuest/Scenes/Quest.unity`, and enters Play Mode.
4. Edit fields in Quest Studio during Play Mode: `QuestDatabaseAsset.Changed` triggers `QuestDirector` to rebuild `GameDatabase` immediately while keeping your active `GameState`.
5. Stop Play Mode: `PlayTestLauncher.OnPlayModeStateChanged` clears the `EditorPrefs` keys and restores your previous scene automatically.

## Figure

![Quest Studio topbar highlighting Battle Test and Play Test launching Quest.unity.](../../assets/playtest-full.png)

Quest Studio topbar highlighting `▶ Battle Test` and `▶ Play Test` launching `Quest.unity`.

## Check your result

Verify that player save files (`slot1.json`..`slot3.json`) remain untouched during `▶ Play Test` and your previous scene reopens cleanly upon exiting Play Mode.

## Related pages

- [Play Test Here](play-test-here.md)
- [Validate](validate.md)
- [Quest Studio overview](../studio/index.md)
