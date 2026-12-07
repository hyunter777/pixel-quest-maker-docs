# FAQ

Answers to common questions about Pixel Quest Maker scope, data ownership, audio and art licensing, and EditMode tests.

## Prerequisites

- Overview of [Welcome](../index.md) and [Architecture](../concepts/architecture.md).

## Entry point and reference answers

**Project root:** `Assets/PixelQuest/`

| Topic | Summary |
|---|---|
| Single-player & combat model | Pixel Quest Maker builds single-player, round-based party command RPGs (up to 4 heroes vs 4 enemies) without a battle grid or networking; foes follow editable battle scripts |
| Cutscenes | Short scenes are dialogue pages with event cues (`Wait`, `Fade`, `Shake`, `Emote`, `MoveNpc`, `Camera`, `Sound`, `Music`), started by an NPC or a map event, including arrival events |
| Authoring without code edits | Heroes, jobs, skills, items, enemies (including battle scripts and boss phases), encounters, maps (including gimmicks and travel points), NPCs, dialogues, shops, quests, and rules are all authored as data in `QuestDatabaseAsset` via Quest Studio |
| Updating sample vs project content | `Tools/Pixel Quest Maker/Rebuild Sample Content` updates sample assets in place while keeping GUIDs; create new assets in your own `Content/` folders to keep custom games separate |
| Audio and art rules | Bundled audio uses CC0 1.0 (OpenGameArt, SubspaceAudio) and self-made synthesized jingles; replacement audio follows CC0 or self-made rules documented in `Assets/PixelQuest/Audio/SOURCES.md` |
| EditMode verification | Run the 48 EditMode tests under `Assets/PixelQuest/Tests/EditMode/` (`DataTests`, `OptionsTests`, `PlayTestTests`, `StudioTests`) via `Window > General > Test Runner` |
| Headless core tests | `tools/CoreTests` runs the pure C# core suite with `cd tools/CoreTests && dotnet test`: battle rules, gimmicks, region layout, and a full sample playthrough |
| Live Play Test editing | Edits made in Quest Studio during `▶ Play Test` fire `QuestDatabaseAsset.Changed`, updating runtime definitions without losing `GameState` |

## Workflow

1. Check `Tools/Pixel Quest Maker/Quest Studio` before modifying any C# file; most game tuning lives in `Rules` and data tabs.
2. Run `Validate` after every content change and run `Assets/PixelQuest/Tests/EditMode/` in Unity's `Window > General > Test Runner` after modifying rules or data.

## Figure

![Diagram of project-owned Content/ and EditMode test verification workflow.](../../assets/ref-faq.png)

Diagram of project-owned `Content/` and EditMode test verification workflow.

## Check your result

Confirm your workflow separates custom content under `Assets/PixelQuest/Content/` (or your own database asset) from `Core` rules and keeps `Validate` green.

## Related pages

- [Feature overview](../introduction/features.md)
- [Troubleshooting](troubleshooting.md)
- [Music and sounds](../art-audio/music-and-sounds.md)
