# Feature overview

Pixel Quest RPG Maker provides turn-based party combat, grid-based tile exploration, branching dialogue, a visual Quest Studio window, and EditMode verification tests for single-player 2D RPGs in Unity.

## Prerequisites

- Unity `6000.0.47f1` with URP 2D and Input System configured.
- The `Assets/PixelQuest/` folder imported into your project.

## Entry point and systems

**Menu path:** `Tools/Pixel Quest RPG Maker/Quest Studio`

| System | Entry / Class | Capabilities |
|---|---|---|
| Party combat | `BattleRules` | Up to 4 heroes vs 4 enemies, speed turn order with a turn order strip, 6 `CommandKind` actions (including `Burst`), 10 `StatusKind` effects, 6 elements with weak points, accuracy and evasion, preemptive strikes and ambushes, auto battle |
| Foe behavior | `EnemyDef.Actions`, `EnemyDef.Phases` | Ordered battle script rules, boss phases at HP thresholds, charged moves announced one round ahead, rare foes that run away |
| Growth and gear | `PartyRules`, `JobDef`, `ItemDef` | Job equipment rules, 8 skills per job in the sample, curved experience (`ExpCurve`), burst moves, equipment effects (element attack and guard, status immunity, regen, status on hit, crit, evade, and flee bonuses) |
| World exploration | `WorldRules` | Step movement (`WalkStepSeconds = 8f / 60f`) and running, `WarpDef` transitions, `ChestDef` pickups, `MapEventDef` step, confirm, and arrival triggers, levers and doors, key doors, secret passages, traps, mimic chests, camp fires, waystones with a region map, wandering NPCs, encounter wards |
| Story and quests | `StoryRules`, `QuestRules` | Conditional NPC rules, 9 `ConditionKind` checks, 26 `EffectKind` actions (including event cues such as `Fade`, `Emote`, and `Camera`), number variables, 3 `QuestGoal` types, quest chains, narrator lines, NPC dialogue portraits |
| Quest Studio | `QuestStudioWindow` | 12 authoring tabs, live `Battle Look` and `Battle Effect` previews, visual map editor, `PROBLEMS` panel |
| Play testing | `PlayTestLauncher` | `▶ Play Test`, `▶ Battle Test`, and `Play Test Here` right-click cell launch |
| EditMode tests | `Assets/PixelQuest/Tests/EditMode/` | 65 tests (`DataTests`, `ExtensionTests`, `GameStartTests`, `OptionsTests`, `PlayTestTests`, `StudioTests`) via Unity Test Runner |
| Saves and options | `SaveService`, `GameSettings` | 3 save slots (`slot1`..`slot3`) plus an `Auto` slot, retry after defeat, atomic JSON writes, 9 player options, keyboard and gamepad rebinding |
| Art and audio | `QuestArtSet`, `QuestAudio` | 6 `MapLook` tile themes, 40 SFX clips, 13 BGM tracks (all CC0 1.0) |

## Workflow

1. Open `Tools/Pixel Quest RPG Maker/Quest Studio` to browse the 12 authoring tabs organized into `PARTY & COMBAT`, `WORLD`, `ADVENTURE`, and `SYSTEM`.
2. Inspect `Heroes`, `Jobs`, `Skills`, `Items`, `Enemies`, and `Encounters` to see how combat statistics and visuals connect.
3. Inspect `Maps`, `NPCs`, `Dialogues`, `Shops`, `Quests`, and `Rules` to trace the 7-map sample adventure.
4. Click `▶ Play Test` in the Studio topbar to test the full flow inside `Assets/PixelQuest/Scenes/Quest.unity`.
5. Open `Window > General > Test Runner` (`EditMode`) and click `Run All` to verify all 65 tests under `Assets/PixelQuest/Tests/EditMode/`.

## Figure

![Diagram of Core rules, Quest Studio authoring, Play Test, and EditMode tests.](../../assets/feature-map.png)

Diagram of Core rules, Quest Studio authoring, Play Test, and EditMode tests.

## Check your result

Run `Tools/Pixel Quest RPG Maker/Quest Studio`, click `Validate`, and confirm the status badge displays `Valid`. Measured on RTX 4080 SUPER at 1920x1080: average 161 fps with 165 Hz vsync.

## Related pages

- [Welcome](../index.md)
- [Requirements](requirements.md)
- [Sample game](../getting-started/sample-game.md)
- [Architecture](../concepts/architecture.md)
