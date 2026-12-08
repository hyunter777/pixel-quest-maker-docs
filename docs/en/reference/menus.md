# Menu reference

Complete directory of Unity Editor menu items under `Tools/Pixel Quest RPG Maker/`, asset creation menus, and in-game menus.

## Prerequisites

- `Assets/PixelQuest/` loaded in Unity `6000.0.47f1`.

## Unity Editor menus

**Menu root:** `Tools/Pixel Quest RPG Maker/`

| Menu Path | Script / Method | Action |
|---|---|---|
| `Tools/Pixel Quest RPG Maker/Quest Studio` | `QuestStudioWindow.Open` | Opens the 12-tab Quest Studio authoring window |
| `Tools/Pixel Quest RPG Maker/New Game...` | `NewGameWindow.ShowWindow` | Makes your own game in `Assets/<name>/` with a starting town and copies of the sample heroes, enemies, skills and items, and points the Quest scene at it |
| `Tools/Pixel Quest RPG Maker/Rebuild Sample Content` | `SampleContentBuilder.RebuildSampleContent` | Regenerates sample heroes, enemies, skills, items, and `QuestDatabase.asset` in place |
| `Tools/Pixel Quest RPG Maker/Rebuild Art Set` | `QuestSceneBuilder.BuildArtSet` | Rebuilds `Assets/PixelQuest/Art/QuestArtSet.asset` from `Art/` and `Audio/` |
| `Tools/Pixel Quest RPG Maker/Rebuild Scene` | `QuestSceneBuilder.BuildScene` | Calls `BuildArtSet` and rebuilds `Assets/PixelQuest/Scenes/Quest.unity`, keeping the game it plays |

## Asset creation menus (`CreateAssetMenu`)

| Menu Path | Class | Default Filename |
|---|---|---|
| `Assets > Create > Pixel Quest RPG Maker > Quest Database` | `QuestDatabaseAsset` | `QuestDatabase` |
| `Assets > Create > Pixel Quest RPG Maker > Hero` | `HeroAsset` | `New Hero` |
| `Assets > Create > Pixel Quest RPG Maker > Enemy` | `EnemyAsset` | `New Enemy` |
| `Assets > Create > Pixel Quest RPG Maker > Skill` | `SkillAsset` | `New Skill` |
| `Assets > Create > Pixel Quest RPG Maker > Item` | `ItemAsset` | `New Item` |
| `Assets > Create > Pixel Quest RPG Maker > Art Set` | `QuestArtSet` | `QuestArtSet` |

## In-game runtime menus

| Context | Labels | Source |
|---|---|---|
| Title main menu | `New Game`, `Continue`, `Load` (`Auto`, `Slot 1`..`Slot 3`), `Options`, `Quit` | `QuestDirector.Title.cs` |
| Field main menu (`X` / `Escape`) | `Items`, `Skills`, `Equip`, `Status`, `Quests`, `Save`, `Options` | `QuestDirector.Menus.cs` |
| Field `Skills` | Pick a hero -> pick a skill -> pick a target; only `Heal` and `Revive` skills that target `OneAlly`, `AllAllies`, or `Self` are listed (`PartyRules.IsFieldSkill`) | `QuestDirector.Menus.cs` |
| Options submenu | `Music Volume`, `Sound Volume`, `Text Speed`, `Battle Speed`, `Always Run`, `Screen Shake`, `Fullscreen`, `Controls`, `Reset Defaults` | `QuestDirector.Menus.cs` |
| Shop menu | `Buy`, `Sell`, `Leave` | `QuestDirector.Menus.cs` |
| Shop quantity | `Buy how many?` / `Sell how many?` with the price total; `Left` / `Right` +-1, `Up` / `Down` +-10, wraps around | `QuestDirector.Menus.cs` |
| Travel (waystone) | Visited towns with `Travel point`, with a region map; `(No other town yet)` when there is none | `QuestDirector.Menus.cs` |
| Camp fire save | Opens the `Save` slot list directly (`EffectKind.OpenSave`) | `QuestDirector.Menus.cs` |
| Defeated menu | `Retry the battle`, `Wake up in town` | `QuestDirector.Battle.cs` |
| Battle commands | `Attack` (or `Burst` when the burst gauge is full; `Left` / `Right` switches), `Skill`, `Item`, `Defend`, `Flee` (press `Tab` or the gamepad's north button to turn on auto battle) | `QuestDirector.Battle.cs` |

## Field skills

- `Heal` restores `Mag x Power / 100` HP with no random spread; `Revive` brings a fallen hero back at `Power` % of max HP (`0` = 25%).
- The skill costs MP. If nothing would change, `No effect.` is shown and no MP is spent.
- The target cursor starts on the most hurt ally (the first fallen one for a revive).

## Workflow

1. Use `Tools/Pixel Quest RPG Maker/Quest Studio` for daily authoring and Play Test launches.
2. Run `Tools/Pixel Quest RPG Maker/Rebuild Art Set` after replacing PNGs or OGG audio files.
3. Run `Tools/Pixel Quest RPG Maker/Rebuild Scene` when restoring or regenerating `Quest.unity`.

## Figure

![Expanded Tools/Pixel Quest RPG Maker/ menu and Create > Pixel Quest RPG Maker asset menu.](../../assets/ref-menus.png)

Expanded `Tools/Pixel Quest RPG Maker/` menu and `Create > Pixel Quest RPG Maker` asset menu.

## Check your result

Verify all five commands under `Tools/Pixel Quest RPG Maker/` appear in the Unity top menu bar with zero missing-menu warnings.

## Related pages

- [Installation](../getting-started/installation.md)
- [Quest Studio overview](../studio/index.md)
- [Options and controls](../saves/options.md)
