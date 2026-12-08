# Validate

Inspect content errors and warnings in Quest Studio's `PROBLEMS` panel using `DatabaseValidator` and `QuestDatabaseAsset.Validate()`, and click any row to jump directly to the source entry.

## Prerequisites

- `QuestDatabaseAsset` open in `Tools/Pixel Quest RPG Maker/Quest Studio`.

## Entry point and validation checks

**Studio button:** `Validate` (topbar) and status badge (`Valid`, `N warnings`, `N errors`)  
**Core & Data API:** `DatabaseValidator.Validate(GameDatabase db)` and `QuestDatabaseAsset.Validate()`

| Check Layer | Examples of `ProblemSeverity.Error` | Examples of `ProblemSeverity.Warning` |
|---|---|---|
| `DatabaseValidator` (Core) | Empty or duplicate IDs per kind; missing `StartMap` or unwalkable `StartX/Y`; empty `StartParty` or exceeding `MaxPartySize`; dangling hero/job/enemy/skill/item/quest/dialogue/NPC/shop/map IDs; encounters with `0` or `> 4` enemies; uneven `MapDef.Rows`; unwalkable warp targets; wrong `ItemKind` in hero start slots; empty variable names; an unknown battle script skill or burst skill; a quest that follows an unknown quest or itself; a switch gate with no flag, an unknown key item, a gate with no id or outside the map; a trap on a blocked cell; an unknown trap or mimic encounter; an unwalkable return or travel cell | Skills with `MpCost` above every user's `MaxMp`; enemies with `0` EXP and `0` gold; shop items with `Price == 0`; a script skill that costs more than the foe's MP; boss phases out of order; a boss that runs away; an event id used twice on a map; an arrival event with no condition that is not `Once` |
| `QuestDatabaseAsset.Validate` (Data) | Null entries or duplicate asset references in lists; `HeroAsset` or `EnemyAsset` missing `Sprite` | `NpcEntry` missing field `Sprite` |

## Workflow

1. Edit entries in Quest Studio; validation runs automatically `0.25` seconds after edits, or immediately when clicking `Validate` in the topbar.
2. Click the topbar status badge (`Valid`, `N warning(s)`, or `N error(s)`) to toggle the `PROBLEMS` panel at the bottom of the window.
3. Click any row in `PROBLEMS` to jump directly (`SelectProblemTarget`) to the matching `Hero`, `Enemy`, `Skill`, `Item`, `Encounter`, `Quest`, `Rules`, `Job`, `Dialogue`, `Npc`, `Shop`, or `Map` entry.
4. Resolve all `Error` items before launching `▶ Play Test`, `▶ Battle Test`, or `Play Test Here`, as `PlayTestLauncher` blocks entry whenever `Error` count is above `0`.

## Figure

![Quest Studio PROBLEMS panel open at bottom with clickable error and warning rows.](../../assets/playtest-validate.png)

Quest Studio `PROBLEMS` panel open at bottom with clickable error and warning rows.

## Check your result

Verify the status badge in Quest Studio's topbar reads `Valid` (or has 0 errors) and `PROBLEMS  (0)` shows `No problems`.

## Related pages

- [Quest Studio overview](../studio/index.md)
- [Play Test](play-test.md)
- [Troubleshooting](../reference/troubleshooting.md)
