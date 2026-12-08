# NPCs

Author non-player characters on the `NPCs` tab of Quest Studio, assigning their field sprite, an optional dialogue portrait, and priority-ordered conditional dialogue rules.

## Prerequisites

- `QuestDatabaseAsset` open in `Tools/Pixel Quest RPG Maker/Quest Studio`.
- Dialogues authored on the `Dialogues` tab (or created inline from the NPC card).

## Entry point and reference fields

**Studio path:** `Tools/Pixel Quest RPG Maker/Quest Studio` -> `WORLD` -> `NPCs`  
**Storage:** Inline `List<NpcEntry>` inside `QuestDatabaseAsset.Npcs`

| Card / Field | Type | Purpose |
|---|---|---|
| `NPC` (`Id`, `Name`) | `string` | Unique NPC ID and display name |
| `Field sprite` | `Sprite` | One picture (`Art/Units/`), or a 5 x 4 walk sheet of 32 px frames such as `Art/Field/*_walk.png`: the NPC then walks and turns, and the dialogue box cuts its bust from the front frame. `QuestDatabaseAsset.Validate()` emits a `Warning` when empty |
| `Dialogue portrait` | `Sprite` (`NpcEntry.Portrait`) | Optional face shown in the dialogue box, up to 62 x 62 pixels; when empty, the dialogue box cuts a bust from the field sprite |
| `Placed on` | Read-only summary | Lists map IDs where this NPC appears (or `not placed`) |
| `What they say` | `List<NpcDialogueRule>` | Priority list evaluated top-to-bottom by `StoryRules.DialogueFor` |
| Rule controls | `DialogueId` picker, `✎` (`Open dialogue`), `▲` / `▼` reorder, `✕` remove, `When` (`ConditionList`) | Reorders rules and sets `DialogueCondition` rows per rule |
| Add buttons | `+ Rule`, `+ Rule with new dialogue` | Adds a rule or creates `<npcId>_talk` dialogue and binds it immediately |

## Workflow

1. Open `NPCs` and click `+ New` or select an existing NPC.
2. Enter `Id`, `Name`, and assign `Field sprite` and, if you have one, a `Dialogue portrait`.
3. Under `What they say`, click `+ Rule with new dialogue` (or `+ Rule`) to add rules.
4. Put the most specific conditional rules at the top (for example `QuestStatusIs = Completed`, `ReadyToTurnIn`, `Active`) and leave the default fallback rule with an empty `When` list at the bottom.
5. Click `✎` to jump directly to the linked dialogue on the `Dialogues` tab, then place the NPC on a map via the `Maps` tab.
6. To make the NPC stroll around its spot, set `Wander (cells)` on its placement in the `Maps` tab (see [Wandering NPCs](maps.md#wandering-npcs)).

## Quest giver wizard

`+ Quest Giver` in the Studio topbar makes a quest and the person who gives it in one form, with their rules already in order. It is one undo step.

| Card / Field | Purpose |
|---|---|
| `Who` | `A new person` (with `Name`, `Field sprite` and `Stand on map`) or `Someone already made` (`Person`) |
| `Stand on map` | Stands a new person on a free ground spot of that map, two steps from the start cell on the start map. Move them on the `Maps` page |
| `Quest name`, `Goal`, `Enemy` / `Item` / `Person`, `How many` | The quest. A warning shows when no map has battles with the chosen enemy, or the chosen person stands on no map |
| `Journal text` | Quest log text. Empty: written for you, for example `Defeat Moss Slime x3.` |
| `Gold`, `Exp`, `Item` | The reward |
| `Offer`, `Accept choice`, `Decline choice`, `After declining` | The first talk: the question and the two answers. `Accept choice` takes the quest |
| `While working`, `On reward`, `Afterwards` | Said while the quest runs, when the goal is met (the reward is given on this line), and after it is done |

It makes the quest, four dialogues (`<quest>_offer`, `<quest>_wait`, `<quest>_done`, `<quest>_after`) and four rules at the top of `What they say`: `ReadyToTurnIn`, `Active`, `NotStarted`, `Completed`. For someone already made, clear `Afterwards` to leave out the last rule; they then go back to their earlier lines once the quest is done.

![The New Quest Giver window filled in for a potion errand.](../../assets/quest-giver-wizard.png)

## Figure

![Quest Studio NPCs tab with Elder selected and priority-ordered What they say rules.](../../assets/studio-npcs.png)

Quest Studio `NPCs` tab with Elder selected and priority-ordered `What they say` rules.

## Check your result

Verify `Placed on` lists the intended map(s) and `Validate` passes with no dangling `DialogueId` or `ConditionKind` IDs.

## Related pages

- [Dialogues](dialogues.md)
- [Maps](maps.md)
- [Dialogue pages](../story/dialogues.md)
- [Conditions and effects](../story/conditions-and-effects.md)
