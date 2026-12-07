# Save slots

Manage the three player save slots (`slot1`, `slot2`, `slot3`), the `auto` slot, the isolated `playtest` slot, `QuickSave`/`QuickLoad` input actions, JSON save format, and state invariant checks.

## Prerequisites

- A project running `QuestDirector` with `SaveService` and `SaveCodec`.

## Entry point and save file API

**Save directory:** `Application.persistentDataPath/PixelQuest/` (`slot1.json`, `slot2.json`, `slot3.json`, `auto.json`, `playtest.json`)  
**Core & Presentation API:** `SaveService`, `SaveCodec`, `SaveFile.WriteAtomic`, `GameInvariants.Check`

| Symbol | Details | Purpose |
|---|---|---|
| `SaveService.PlayerSlots` | `{ "slot1", "slot2", "slot3" }` | Three player-accessible slots shown in Title `Load` and Field `Save` |
| `SaveService.AutoSlot` | `"auto"` | Written each time the party arrives on a map (not during `▶ Play Test`); listed as `Auto` above `Slot 1`..`Slot 3` in `Load` and `Continue` |
| `SaveService.PlayTestSlot` | `"playtest"` | Separate slot used by `▶ Play Test` |
| `SaveCodec.Format` / `Version` | `"pixelquest-save"`, `1` | Envelope header validated by `SaveCodec.FromJson` |
| `SaveSummary` | `LeaderName`, `LeaderLevel`, `MapName`, `PlayTimeSeconds`, `SavedUnixSeconds` | Lightweight header read by `SaveCodec.ReadSummary` without deserializing full state |
| `LoadError` | `None`, `Corrupt`, `WrongFormat`, `NewerVersion`, `MissingContent` | Structured load failure codes (never throws) |
| `SaveFile.WriteAtomic` | Atomic write helper | Prevents truncated JSON if power or process exits mid-write |
| `GameInvariants.Check` | Core state verifier | Validates every hero, item, map, quest, and stack count against `GameDatabase` |

## Workflow

1. Open the field menu (`X` / `Escape`) and select `Save`, pick `Slot 1`..`Slot 3`, and confirm overwrite if occupied. Resting at a camp fire opens the same save list (`EffectKind.OpenSave`).
2. During exploration, `QuestInput` binds `QuickSave` (`<Keyboard>/f5`) to `QuestDirector.SaveNow()` and `QuickLoad` (`<Keyboard>/f9`) to `QuestDirector.LoadNow()` for the active slot.
3. On the title screen, pick `Continue` (loads `SaveService.FindMostRecentSlot()`, the newest of `Auto` and `Slot 1`..`Slot 3`) or `Load` to choose any valid slot.
4. Number variables set by `SetVariable` / `AddVariable` are stored in the save state under `"variables"`, together with flags such as opened gates, fired traps, visited towns, and seen weak points.
5. Keep `SaveCodec.ToJson` / `FromJson` separated from `settings.json` so user options persist independently of save files.

## Autosave and retry after defeat

The game autosaves to the `Auto` slot whenever the party arrives on a map (new game, load, warp, travel, waking up after a defeat). `▶ Play Test` never writes it.

When the party is defeated, a `Defeated` menu offers two choices:

| Choice | Result |
|---|---|
| `Retry the battle` | Restores the party, bag, and gold to the moment before the battle and starts the same fight again |
| `Wake up in town` | The standard rule: lose half the gold and wake at the last town (`RespawnMap`) |

## Figure

![In-game 3-slot Save/Load menu showing leader name, level, map name, and play time.](../../assets/saves-slots.png)

In-game 3-slot Save/Load menu showing leader name, level, map name, and play time.

## Check your result

Save in `Slot 1`, restart Play Mode, choose `Continue` or `Load`, and verify leader name, level, map, inventory, flags, and `RngState` resume cleanly with zero console errors.

## Related pages

- [Definitions and state](../concepts/definitions-and-state.md)
- [Options and controls](options.md)
- [Troubleshooting](../reference/troubleshooting.md)
