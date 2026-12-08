# First quest in ten minutes

Create a new enemy, skill, quest, and dialogue rule in Quest Studio without writing any code, validate the database, and verify the encounter with Battle Test.

## Prerequisites

- `QuestDatabase.asset` open in `Tools/Pixel Quest RPG Maker/Quest Studio`.
- An optional PNG sprite for the new enemy (or an existing sprite asset).

## Entry point and wizard fields

**Menu path:** `Tools/Pixel Quest RPG Maker/Quest Studio`  
**Wizards:** `+ New Enemy` (`NewEnemyWizard`) and `+ New Skill` (`NewSkillWizard`)

| Wizard / Tab | Key Fields | Purpose |
|---|---|---|
| `+ New Skill` | `Name`, `Id (snake_case)`, `Kind`, `Target`, `MP Cost`, `Power (%)`, `Description`, Hero Level 1 | Creates a `SkillAsset` under `Content/Skills/` and optionally teaches it to a hero |
| `+ New Enemy` | `Name`, `Id (snake_case)`, `Sprite Asset`, `Max HP`, `Max MP`, `ATK`, `DEF`, `MAG`, `SPD`, `Exp`, `Gold`, `Skill Chance (%)`, `Make an encounter` with the maps it appears on | Creates an `EnemyAsset` under `Content/Enemies/`, imports PNG at `32` PPU Point, and optionally makes a 3-enemy encounter for the maps you tick |
| `Quests` tab | `Id`, `Name`, `Goal` (`DefeatEnemies`), `Enemy`, `How many`, `Reward` (`Gold`, `Exp`, `Item`) | Defines the defeat target and rewards |
| `Dialogues` tab | `Speaker`, `Text`, `Next`, `Choices`, `Shown when`, `On pick` (`AcceptQuest`, `TurnInQuest`) | Grants and completes the quest |
| `NPCs` tab | `What they say` (`NpcDialogueRule` + `Conditions`: `QuestStatusIs`) | Picks dialogue based on current `QuestStatus` |

## Workflow

!!! tip "Shortcut"
    Steps 3 to 5 can be done in one form: `+ Quest Giver` makes the quest, its dialogues and the NPC's rules together (see [NPCs](../studio/npcs.md#quest-giver-wizard)). The steps below show what it does by hand.


1. Click `+ New Skill` in the Studio topbar, enter a `Name` (the `Id (snake_case)` auto-fills), set `Kind` to `Physical`, `Target` to `OneEnemy`, `MP Cost` to `4`, `Power (%)` to `150`, and choose a hero in `Give to hero` (Level 1).
2. Click `+ New Enemy`, enter a `Name`, drop a PNG or assign `Sprite Asset`, tune `Max HP`, `ATK`, `DEF`, and `SPD`, select skills, keep `Make an encounter` on and tick the maps where it appears, and click `Create` (or `▶ Create & Battle Test`).
3. Switch to the `Quests` tab, click `+ New`, set `Id` and `Name`, set `Goal` to `DefeatEnemies`, pick your new enemy under `Enemy`, set `How many` to `3`, and fill the `Reward` card.
4. Switch to the `Dialogues` tab, create a quest offer dialogue with an `On pick` effect `AcceptQuest` targeting your quest ID, and a turn-in dialogue with `TurnInQuest`.
5. Switch to the `NPCs` tab, select an NPC (or create one and place it on a map), and add `What they say` rules ordered from most specific (`QuestStatusIs` = `ReadyToTurnIn`, then `Active`, then `NotStarted` at the bottom).
6. Click `Validate` in the topbar, resolve any entries in `PROBLEMS`, select your new enemy or encounter, and click `▶ Battle Test`.

## Figure

![New Enemy and New Skill wizard windows side by side.](../../assets/first-quest-wizard.png)

`New Enemy` and `New Skill` wizard windows side by side.

## Check your result

Confirm `Validate` reports `Valid` (0 errors) and `▶ Battle Test` enters combat against your new enemy with your hero's new skill available in the `Skill` menu.

## Related pages

- [Quest Studio overview](../studio/index.md)
- [Enemies](../studio/enemies.md)
- [Quests](../studio/quests.md)
- [Validate](../playtesting/validate.md)
