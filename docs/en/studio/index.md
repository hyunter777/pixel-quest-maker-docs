# Quest Studio overview

Quest Studio (`QuestStudioWindow`) is the central UI Toolkit editor window for browsing, authoring, duplicating, validating, and play-testing all content in `QuestDatabaseAsset`.

## Prerequisites

- `Assets/PixelQuest/` imported cleanly in Unity.
- A `QuestDatabaseAsset` at `Assets/PixelQuest/Content/QuestDatabase.asset` (or click `Create QuestDatabase` when the empty card appears).

## Opening Quest Studio and window controls

**Menu path:** `Tools/Pixel Quest RPG Maker/Quest Studio` (also opens automatically on double-clicking a `HeroAsset`, `EnemyAsset`, `SkillAsset`, `ItemAsset`, or `QuestDatabaseAsset` via `[OnOpenAsset]`).

| Area | Controls / Labels | Function |
|---|---|---|
| Topbar | `QuestDatabaseAsset` picker, status badge (`Valid` / `warnings` / `errors`), `Validate`, `+ New Enemy`, `+ New Skill`, `▶ Battle Test`, `▶ Play Test` | Selects database, toggles `PROBLEMS` panel, runs validation, opens wizards, launches Play Mode |
| Sidebar (`PARTY & COMBAT`) | `Heroes`, `Jobs`, `Enemies`, `Skills`, `Items` | Party roster, job rules, foes, combat skills, items |
| Sidebar (`WORLD`) | `Maps`, `NPCs`, `Dialogues`, `Shops` | Tile grids, placements, NPC rules, conversations, shops |
| Sidebar (`ADVENTURE`) | `Encounters`, `Quests` | Enemy battle groups and quest objectives |
| Sidebar (`SYSTEM`) | `Rules` | Global `RulesDef` starting setup, experience curve, battle percentages, and battle depth |
| List pane | `ToolbarSearchField`, `+ New`, `Remove`, `Ping` | Filters rows by name/ID, creates entries, removes entries, pings asset in Project window |
| Inline header | `Duplicate` button | Clones inline entries (`Jobs`, `Dialogues`, `NPCs`, `Shops`, `Maps`, `Quests`) |
| Bottom panel | `PROBLEMS  (N)` | Lists `Error` and `Warning` items; clicking any row jumps to that entry |

## Workflow

1. Open `Tools/Pixel Quest RPG Maker/Quest Studio`.
2. Confirm the topbar field references `Assets/PixelQuest/Content/QuestDatabase.asset`.
3. Select any category in the left sidebar; each tab displays its live item count badge.
4. Use the search field to filter entries, edit fields in the detail pane (`Undo`/`Redo` are recorded automatically), and click `Validate` (or wait `0.25` seconds for auto-validation).
5. Click `▶ Play Test` to run the full game or `▶ Battle Test` when an enemy or encounter is selected.

## Figure

![Quest Studio window showing topbar, 4 sidebar groups with count badges, list, form, and PROBLEMS panel.](../../assets/studio-overview.png)

Quest Studio window showing topbar, 4 sidebar groups with count badges, list, form, and `PROBLEMS` panel.

## Check your result

Verify the topbar badge reads `Valid` and all 12 sidebar tabs display non-zero counts on the sample database.

## Related pages

- [Heroes](heroes.md)
- [Maps](maps.md)
- [Play Test](../playtesting/play-test.md)
- [Validate](../playtesting/validate.md)
