# Welcome

Pixel Quest RPG Maker is a turn-based party RPG toolkit for Unity. Build maps, parties, jobs, skills, items, enemies, foe battle scripts, encounters, dungeon gimmicks, dialogues with event cues, shops, and quests in Quest Studio without editing runtime code.

This manual covers designers authoring game data in Quest Studio, developers extending or verifying rules with the included EditMode tests, and artists replacing sprites, tilesets, and audio. Start with the included sample adventure (7 maps, 6 boss fights, 17 quests) or inspect the core assembly boundaries before creating your own database.

## Product purpose

Pixel Quest RPG Maker separates static definitions (`GameDatabase`) from mutable save state (`GameState`) and visual presentation (`ViewContracts`). Content changes made in Quest Studio update the database without mixing UI code into gameplay rules.

## Core authoring loop

1. Open `Tools/Pixel Quest RPG Maker/Quest Studio` to load `Assets/PixelQuest/Content/QuestDatabase.asset`.
2. Author or adjust entries across the 12 Quest Studio tabs (`Heroes`, `Jobs`, `Enemies`, `Skills`, `Items`, `Maps`, `NPCs`, `Dialogues`, `Shops`, `Encounters`, `Quests`, `Rules`).
3. Click `Validate` to inspect errors and warnings in the `PROBLEMS` panel.
4. Click `▶ Play Test` or `▶ Battle Test` to run the game immediately inside Unity.
5. Run the 65 EditMode tests under `Assets/PixelQuest/Tests/EditMode/` in Unity's `Window > General > Test Runner` window.

## Entry point and key types

**Menu path:** `Tools/Pixel Quest RPG Maker/Quest Studio`

| Symbol / Asset | Role |
|---|---|
| `QuestStudioWindow` | UI Toolkit editor window for authoring and Play Test |
| `QuestDatabaseAsset` | Root catalog asset stored at `Assets/PixelQuest/Content/QuestDatabase.asset` |
| `RulesDef` | Global starting party, map, level curve, and battle tuning rules |
| `GameState` | Serializable runtime save state referring to definitions by ID |

## Documentation paths

- **New users:** Start with [Feature overview](introduction/features.md), [Requirements](introduction/requirements.md), [Installation](getting-started/installation.md), and [Five-minute tour](getting-started/five-minute-tour.md).
- **Content authors:** Follow [Quest Studio overview](studio/index.md), [World building](world/maps-and-looks.md), and [Story and quests](story/dialogues.md).
- **Programmers and balancers:** Read [Architecture](concepts/architecture.md), [Balancing battles](battle/balance-tool.md), and [Effect and condition reference](reference/effects-and-conditions.md).

## Figure

![Split view of Quest Studio next to an active sample battle in Play Mode.](../assets/game-overview.png)

Split view of Quest Studio next to an active sample battle in Play Mode.

## Check your result

Verify that `Assets/PixelQuest/Content/QuestDatabase.asset` opens in Quest Studio with the `Valid` status badge in the topbar before starting edits.

## Related pages

- [Feature overview](introduction/features.md)
- [Requirements](introduction/requirements.md)
- [Sample game](getting-started/sample-game.md)
- [Quest Studio overview](studio/index.md)
