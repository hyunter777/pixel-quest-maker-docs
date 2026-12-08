# Changelog

Release history for Pixel Quest RPG Maker.

## Prerequisites

- Unity `6000.0.47f1` with URP 2D and Input System.

## Entry point and release notes

**Project version:** `1.0.0` (`Assets/PixelQuest/`)

## Version 1.0.0

First release of Pixel Quest RPG Maker for Unity `6000.0.47f1` (URP 2D). It includes the pure C# `PixelQuest.Core` simulation, the `QuestStudioWindow` authoring environment, a complete sample RPG, and 65 EditMode tests. Measured on RTX 4080 SUPER at 1920x1080: average 161 fps with 165 Hz vsync.

| Area | Release Highlights |
|---|---|
| Battle | Round-based side battle at 1x for up to 4 heroes vs 4 enemies; turn order strip of faces; 6 elements (`Physical`, `Fire`, `Ice`, `Thunder`, `Light`, `Dark`) with weak points the party learns; accuracy and evasion; 10 statuses (`Poison`, `Sleep`, `Silence`, `Weaken`, `Fortify`, `Regen`, `Blind`, `Stun`, `Haste`, `Slow`) and status immunities; `Defend` restores MP; preemptive strikes and ambushes; burst gauge and burst moves; auto battle (`Tab` / gamepad north button); `Retry the battle` after a defeat |
| Foes | Battle scripts (ordered rules with conditions, targets, and chance), boss phases at HP thresholds, charged moves announced one round ahead, rare foes that run away, mimic chests, 6 boss fights including an optional superboss after the ending |
| Growth & Equipment | 4 jobs (`Knight`, `Mage`, `Ranger`, `Cleric`) with equipment rules and 8 skills each; curved experience (`ExpCurve`); equipment effects (element attack and guard, status immunity, regen, status on hit, crit, evade, and flee bonuses); battle items (element bombs, `Smoke Ball`, `Return Stone`); encounter ward items (`Quiet Incense`) |
| World & Story | 7 maps across 6 looks (`Village`, `Dungeon`, `Forest`, `Desert`, `Ice`, `Ruins`); warps and locked doors; levers and doors, key doors, secret passages, and traps; camp fires; waystones with a region map; running and `Always Run`; wandering NPCs; dialogue with event cues (`Wait`, `Fade`, `Shake`, `Emote`, `MoveNpc`, `Camera`, `Sound`, `Music`), narrator lines, and NPC dialogue portraits; arrival events and an opening scene; number variables; field skills; heroes who join on the way; quest chains; ending screen (`RulesDef.EndFlag`) |
| Sample content | 4 heroes, 73 skills, 55 items (including 11 accessories), 28 enemies, 38 encounters, 17 quests, 103 dialogues, 20 NPCs, 2 shops, 3 inns, 21 chests, and 21 map events |
| Quest Studio | 12-tab UI Toolkit editor (`Heroes`, `Jobs`, `Enemies`, `Skills`, `Items`, `Maps`, `NPCs`, `Dialogues`, `Shops`, `Encounters`, `Quests`, `Rules`), `New Game...` menu, `+ New Enemy`, `+ New Skill` and `+ Quest Giver` wizards, live pose/VFX/lineup previews, grid map editor with gimmick placements, `PROBLEMS` validation panel |
| Playtesting & Tests | `▶ Play Test`, `▶ Battle Test`, `Play Test Here` with 6 story presets, 65 Unity EditMode tests in `Assets/PixelQuest/Tests/EditMode/` (`DataTests`, `ExtensionTests`, `GameStartTests`, `OptionsTests`, `PlayTestTests`, `StudioTests`), and the headless core suite in `tools/CoreTests` |
| Saves, Options & Audio | 3 player save slots (`slot1`..`slot3`) and an `Auto` slot written on each map arrival, `QuickSave` (`<Keyboard>/f5`) and `QuickLoad` (`<Keyboard>/f9`), 9 player options (`Music Volume`, `Sound Volume`, `Text Speed`, `Battle Speed`, `Always Run`, `Screen Shake`, `Fullscreen`, `Controls`, `Reset Defaults`) with keyboard and gamepad rebinding, shop quantity picker, 40 SFX + 13 BGM (CC0 1.0 works and 5 jingles) |

## Workflow

1. Check [Requirements](../introduction/requirements.md) and [Installation](../getting-started/installation.md) when setting up `1.0.0`.
2. Run `Tools/Pixel Quest RPG Maker/Quest Studio` and click `Validate` after importing.

## Figure

![Overview collage of Pixel Quest RPG Maker 1.0.0 features.](../../assets/ref-changelog.png)

Overview collage of Pixel Quest RPG Maker `1.0.0` features.

## Check your result

Verify `Assets/PixelQuest/Content/QuestDatabase.asset` opens cleanly with 0 validation errors in Quest Studio.

## Related pages

- [Welcome](../index.md)
- [Feature overview](../introduction/features.md)
- [Sample game](../getting-started/sample-game.md)
