# Options and controls

Configure the nine player options and device-isolated keyboard and gamepad control bindings stored in `settings.json`, shared identically between the title screen and the in-game field menu.

## Prerequisites

- `QuestDirector` initialized in `Quest.unity` (`QuestDirector.Menus.cs`, `QuestDirector.Title.cs`, `GameSettings.cs`, `QuestInput.cs`).

## Entry point and settings schema

**Settings file:** `Application.persistentDataPath/PixelQuest/settings.json`  
**Menus:** Title screen -> `Options` and Field menu (`X` / `Escape`) -> `Options`

| Option (`OptionKind`) | Range / Labels | Default | Static Access / Behavior |
|---|---|---|---|
| `Music Volume` | `0`..`10` | `8` | Updates `QuestAudio.MusicVolume` immediately (`ApplyAudio()`) |
| `Sound Volume` | `0`..`10` | `8` | Updates `QuestAudio.SoundVolume` immediately (`ApplyAudio()`) |
| `Text Speed` | `Slow` (`0`), `Normal` (`1`), `Fast` (`2`), `Instant` (`3`) | `Fast` (`2`) | `GameSettings.TextCharsPerSecond`: `20f`, `40f`, `80f`, `0f` |
| `Battle Speed` | `Normal` (`0`), `Fast` (`1`), `Very Fast` (`2`) | `Fast` (`1`) | `GameSettings.BattleTimeScale`: `1.0f`, `1.5f`, `2.0f` |
| `Always Run` | `On` / `Off` | `Off` (`false`) | `GameSettings.AlwaysRun` (saved as `alwaysRun`); when `On` the party runs by default and holding `Shift` or `Cancel` walks |
| `Screen Shake` | `On` / `Off` | `On` (`true`) | `GameSettings.ShakeEnabled` |
| `Fullscreen` | `On` / `Off` | `On` (`true`) | Sets `FullScreenWindow` vs `Windowed` in player builds |
| `Controls` | `Up`, `Down`, `Left`, `Right`, `Confirm`, `Cancel`, `Menu`, `Back` | `WASD` / `Z` / `X` and `D-Pad` / `South` / `East` / `North` | Separate `KeyBindings` (`Keyboard`) and `PadBindings` (`Gamepad`); swap-rebinds within the same device and rejects fixed keys (`Escape`, `Enter`, `NumpadEnter`, `Start`, `leftStick`) |
| `Reset Defaults` | Action | — | Calls `input.ResetBindings()` and `settings.ResetToDefaults()`, then applies and saves |

## Workflow

1. Open `Options` from either the title menu or the field menu (`QuestDirector.Menus.cs` provides the shared `BuildOptionsMenuModel`, `BuildControlsMenuModel`, `AdjustOption`, and `ResetOptionsToDefaults`).
2. Press `Left` / `Right` (or `Confirm` on toggles) to adjust values; every change runs `settings.Apply()` and `settings.Save()` immediately.
3. Select `Controls`, select any of the 7 `QuestInput.RebindableKeys`, and press a keyboard key or gamepad button to rebind that device's primary slot (matching an already bound key swaps the two slots cleanly).
4. Select `Reset Defaults` to restore all 9 settings and both keyboard and gamepad bindings.

## Running

Hold `Shift` or `Cancel` while walking on the field to run (about `0.085` s per cell instead of `0.15` s). On the keyboard `X` is both `Cancel` and `Menu`, so pressing it from a standstill opens the field menu; `Shift` runs without that. With `Always Run` set to `On` this is inverted: the party runs by default and holding `Shift` or `Cancel` walks.

## Fixed keys

| Key | Action |
|---|---|
| `Tab` (gamepad: north button) | Turns on auto battle while choosing battle commands; `Cancel` stops it |
| `F5` / `F9` | `QuickSave` / `QuickLoad` during exploration |

## Figure

![In-game Options menu and Controls rebinding screen for keyboard and gamepad.](../../assets/saves-options.png)

In-game `Options` menu and `Controls` rebinding screen for keyboard and gamepad.

## Check your result

Inspect `settings.json` in `persistentDataPath/PixelQuest/` after changing volume, text speed, battle speed, and key bindings, then restart Play Mode to confirm all preferences reload and apply automatically.

## Related pages

- [Save slots](save-slots.md)
- [Five-minute tour](../getting-started/five-minute-tour.md)
- [Music and sounds](../art-audio/music-and-sounds.md)
