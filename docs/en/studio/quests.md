# Quests

Define defeat, item-collection, and talk-to quests on the `Quests` tab of Quest Studio with target IDs, counts, gold/EXP/item rewards, turn-in inventory rules, and quest chains.

## Prerequisites

- `QuestDatabaseAsset` open in `Tools/Pixel Quest RPG Maker/Quest Studio`.
- Target enemies, items, or NPCs already defined for `TargetId`.

## Entry point and reference fields

**Studio path:** `Tools/Pixel Quest RPG Maker/Quest Studio` -> `ADVENTURE` -> `Quests`  
**Storage:** Inline `List<QuestDef>` inside `QuestDatabaseAsset.Quests`

| Field | Type | Purpose |
|---|---|---|
| `Id` | `string` | Unique quest ID referenced by `AcceptQuest`, `TurnInQuest`, and `QuestStatusIs` |
| `Name` | `string` | Quest title displayed in the `Quests` field menu and notifications |
| `Journal text` | `string` (`Description`) | Quest log description shown to the player |
| `Goal` | `QuestGoal` | `DefeatEnemies`, `CollectItems`, or `TalkTo` |
| `Enemy` / `Item` / `Person` | `string` (`TargetId`) | Picked by name from the enemies (`DefeatEnemies`), items (`CollectItems`) or NPCs (`TalkTo`); the list changes with `Goal` |
| `How many` | `int` (`Count`) | Required count (`>= 1`); hidden for `TalkTo` |
| `Reward` card: `Gold` | `int` (`RewardGold`) | Gold awarded on `QuestRules.TurnIn` |
| `Reward` card: `Exp` | `int` (`RewardExp`) | Experience awarded to the party via `PartyRules.GainExp` on turn-in |
| `Reward` card: `Item` | `string` (`RewardItemId`) | Optional item picked by name, granted on turn-in (`(none)` = no item reward) |
| `Take the items on turn-in` | `bool` (`TakeItemsOnTurnIn`) | For `CollectItems`, removes `Count` target items from `Inventory` on turn-in (`false` keeps key items such as `sun_sigil` and `frost_sigil`) |
| `Quest Chain` card: `Follows` | `string` (`RequiresQuestId`) | The quest this one follows; it can only be accepted once that quest is `Completed`. `(starts a chain or stands alone)` = no chain |

## Workflow

1. Open `Quests` and click `+ New` (or select an existing quest).
2. Set `Id`, `Name`, and `Journal text`.
3. Choose `Goal` (`DefeatEnemies`, `CollectItems`, or `TalkTo`), pick the enemy, item or person from the list, and set `How many`.
4. Fill the `Reward` card (`Gold`, `Exp`, optional `Item`), and turn off `Take the items on turn-in` when a collected key item stays in the bag.
5. To chain quests, pick the earlier quest in `Follows` on the `Quest Chain` card.
6. Connect `AcceptQuest` and `TurnInQuest` effects in NPC dialogues on the `Dialogues` tab.

## Figure

![Quest Studio Quests tab showing the Goal, target, count, and reward fields.](../../assets/studio-quests.png)

Quest Studio `Quests` tab showing the `Goal` card with its target picker and the `Reward` card.

## Check your result

Run `Validate` to verify the target and reward item exist in the database and `Count >= 1`. A target marked `(missing)` in a list was renamed or removed.

## Related pages

- [Quest types](../story/quests.md)
- [Dialogues](dialogues.md)
- [First quest in ten minutes](../getting-started/first-quest.md)
