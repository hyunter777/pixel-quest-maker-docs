# Installation

Import Pixel Quest RPG Maker into a Unity `6000.0.47f1` URP 2D project, confirm automatic pixel import rules, and rebuild the art set and game scene when setting up from source.

## Prerequisites

- A Unity `6000.0.47f1` project with the required packages from [Requirements](../introduction/requirements.md).
- `Assets/PixelQuest/` placed inside the project `Assets/` directory.

## Entry point and setup menus

**Menu paths:**
- `Tools/Pixel Quest RPG Maker/Rebuild Art Set`
- `Tools/Pixel Quest RPG Maker/Rebuild Scene`
- `Tools/Pixel Quest RPG Maker/Rebuild Sample Content`

| Folder / Asset | Owner / Script | Role |
|---|---|---|
| `Assets/PixelQuest/Core/` | `PixelQuest.Core` | Pure C# definitions, state, rules, battle, save codec |
| `Assets/PixelQuest/Data/` | `PixelQuest.Data` | `HeroAsset`, `EnemyAsset`, `SkillAsset`, `ItemAsset`, `QuestDatabaseAsset` |
| `Assets/PixelQuest/Data/Editor/` | `PixelQuest.Data.Editor` | `QuestStudioWindow`, wizards, `PlayTestLauncher`, `SampleContentBuilder` |
| `Assets/PixelQuest/Presentation/` | `PixelQuest.Presentation` | `QuestDirector`, `QuestInput`, `GameSettings`, `SaveService`, runtime views |
| `Assets/PixelQuest/Editor/` | `PixelQuest.Editor` | `ArtImportRules`, `QuestSceneBuilder` |
| `Assets/PixelQuest/Content/QuestDatabase.asset` | `QuestDatabaseAsset` | Main project content database |
| `Assets/PixelQuest/Art/QuestArtSet.asset` | `QuestArtSet` | Tile sheets, props, field/battle actor sheets, VFX, audio clips |
| `Assets/PixelQuest/Scenes/Quest.unity` | `QuestSceneBuilder` | Main runtime scene wired with camera, `Light2D`, views, and `QuestDirector` |

## Workflow

1. In Unity Hub, create a project with Unity `6000.0.47f1` and the `Universal 2D` template. It already has URP with the 2D Renderer and the Input System package.
2. Open `Window > Package Manager`, select `My Assets`, then download and import Pixel Quest RPG Maker. Import every file and wait for script compilation to finish.
3. Open `Tools/Pixel Quest RPG Maker/Quest Studio` and click `Validate`. The `PROBLEMS` panel shows `0` problems for the sample game.
4. Click `▶ Play Test`, or open `Assets/PixelQuest/Scenes/Quest.unity` and press Play. The title screen names the keys along its bottom edge.
5. To build a player, open `File > Build Profiles` and add `Assets/PixelQuest/Scenes/Quest.unity` at the top of the scene list. A new project lists only the template's `SampleScene`.

## Rebuild menus

You do not need them after a normal import. Use them after you replace art or audio, or to repair the package files:

- `Tools/Pixel Quest RPG Maker/Rebuild Art Set` refreshes `Assets/PixelQuest/Art/QuestArtSet.asset` from `Art/Tiles/`, `Art/Props/`, `Art/Field/`, `Art/Battle/`, `Art/Vfx/`, `Audio/Bgm/`, and `Audio/Sfx/`.
- `Tools/Pixel Quest RPG Maker/Rebuild Scene` builds `Assets/PixelQuest/Scenes/Quest.unity` again. It asks first, because objects you added to that scene by hand are lost.
- `Tools/Pixel Quest RPG Maker/Rebuild Sample Content` puts the sample heroes, enemies, skills, items, and `QuestDatabase.asset` back to how they shipped, keeping their GUIDs. It asks first, because your Quest Studio edits to those assets are lost.

`ArtImportRules` (`Assets/PixelQuest/Editor/ArtImportRules.cs`) imports textures under `Assets/PixelQuest/Art/` with `FilterMode.Point`, `Uncompressed`, `32` pixels per unit, `SpriteMeshType.FullRect`, and a `BottomCenter` pivot for `Units/` and `Props/`.

## Figure

![Project window showing Assets/PixelQuest/ folders and Tools/Pixel Quest RPG Maker/ menu.](../../assets/package-manager.png)

Project window showing `Assets/PixelQuest/` folders and `Tools/Pixel Quest RPG Maker/` menu.

## Check your result

Open `Assets/PixelQuest/Scenes/Quest.unity` and verify the Hierarchy contains `Main Camera` (with `PixelPerfectViewport`), `Global Light 2D`, `Views`, and `Quest Director` with its `Content` field referencing `QuestDatabase.asset`.

## Related pages

- [Requirements](../introduction/requirements.md)
- [Sample game](sample-game.md)
- [Five-minute tour](five-minute-tour.md)
- [Menu reference](../reference/menus.md)
