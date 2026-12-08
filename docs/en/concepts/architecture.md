# Architecture

Pixel Quest RPG Maker separates gameplay rules, Unity data assets, runtime gameplay flow, visual views, and editor tools into five assemblies so rule verification runs without UnityEngine.

## Prerequisites

- Familiarity with Unity assembly definitions and `Assets/PixelQuest/` folder layout.

## Entry point and assembly boundaries

**Core directory:** `Assets/PixelQuest/Core/`  
**Dependency chain:** `PixelQuest.Core <- PixelQuest.Data <- PixelQuest.Presentation <- PixelQuest.Data.Editor <- PixelQuest.Editor`

| Assembly / Folder | References | Responsibility |
|---|---|---|
| `PixelQuest.Core` (`Core/`) | None (`noEngineReferences`) | `Defs` (`Definitions`, `GameDatabase`), `State` (`GameState`), `Rules` (`GameFactory`, `PartyRules`, `ShopRules`, `QuestRules`, `StoryRules`, `WorldRules`, `DatabaseValidator`), `Battle` (`BattleRules`), `Save` (`SaveCodec`, `MiniJson`, `GameInvariants`) |
| `PixelQuest.Data` (`Data/`) | `PixelQuest.Core`, `UnityEngine` | `HeroAsset`, `EnemyAsset`, `SkillAsset`, `ItemAsset`, `QuestDatabaseAsset`, `DefCopy` |
| `PixelQuest.Presentation` (`Presentation/`) | `PixelQuest.Core`, `PixelQuest.Data`, `UnityEngine`, `Unity.InputSystem` | Gameplay state machine (`QuestDirector`, `QuestInput`, `GameSettings`, `SaveService`, `PlayTestRequest`) and visual views (`Views/`, `ViewContracts.cs`, `QuestArtSet`, `QuestAudio`) |
| `PixelQuest.Data.Editor` (`Data/Editor/`) | `Core`, `Data`, `Presentation`, `UnityEditor` | `QuestStudioWindow`, `NewEnemyWizard`, `NewSkillWizard`, `PlayTestLauncher`, `PlayTestSetup`, `SampleContentBuilder` |
| `PixelQuest.Editor` (`Editor/`) | `Data`, `Presentation`, `UnityEditor`, `URP` | `QuestSceneBuilder`, `ArtImportRules` |
| `PixelQuest.Examples` (`Examples/Extending/`) | `Core`, `Presentation` | Optional [code examples](../extending/overview.md#try-the-examples); safe to delete |
| `Tests/EditMode` (`Assets/PixelQuest/Tests/EditMode/`) | `Core`, `Data`, `Presentation`, `Data.Editor`, `NUnit` | 65 Unity EditMode tests (`DataTests`, `ExtensionTests`, `GameStartTests`, `OptionsTests`, `PlayTestTests`, `StudioTests`) |

## Workflow

1. Author static game content in `PixelQuest.Data` assets through `QuestStudioWindow`.
2. Let `QuestDirector` call `QuestDatabaseAsset.BuildDatabase()` at startup (and whenever `QuestDatabaseAsset.Changed` fires during Play Test) to obtain an isolated `GameDatabase`.
3. Route player input from `QuestInput` through `QuestDirector` into `Core` static rule methods (`WorldRules.Step`, `StoryRules`, `BattleRules`).
4. Render outcomes through `ViewContracts` (`WorldView`, `BattleView`, `DialogueView`, `MenuView`, `HudView`, `TitleView`, `TransitionView`) without modifying `Core` logic.

## Figure

![Diagram of Core <- Data <- Presentation <- Data.Editor <- Editor dependencies.](../../assets/architecture.png)

Diagram of `Core <- Data <- Presentation <- Data.Editor <- Editor` dependencies.

## Check your result

Open `Window > General > Test Runner` (`EditMode`) and run all 65 tests under `Assets/PixelQuest/Tests/EditMode/` to verify `PixelQuest.Core` rules, data validation, options, and Studio utilities.

## Related pages

- [Definitions and state](definitions-and-state.md)
- [Rules and events](rules-and-events.md)
- [Balancing battles](../battle/balance-tool.md)
