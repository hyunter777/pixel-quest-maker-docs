# Quest types

Implement enemy-defeat, item-collection, and NPC talk-to quests and quest chains using `QuestDef`, `QuestProgress`, and `QuestRules` state transitions.

## Prerequisites

- Quests created on the `Quests` tab in Quest Studio.
- Dialogues configured with `AcceptQuest` and `TurnInQuest`.

## Entry point and quest lifecycle

**Studio path:** `Tools/Pixel Quest RPG Maker/Quest Studio` -> `ADVENTURE` -> `Quests`  
**Core API:** `QuestDef`, `QuestGoal`, `QuestStatus`, `QuestProgress`, `QuestRules`

| `QuestGoal` | `TargetId` | Progress Tracking | Ready Condition |
|---|---|---|---|
| `DefeatEnemies` | `EnemyDef.Id` | `QuestRules.OnEnemyDefeated` increments `Progress` after each won battle | `Progress >= Count` |
| `CollectItems` | `ItemDef.Id` | `QuestRules.Refresh` inspects `GameState.Inventory.Count(TargetId)` | `Inventory.Count(TargetId) >= Count` |
| `TalkTo` | `NpcDef.Id` | `QuestRules.OnTalkedTo` marks active `TalkTo` quests ready when speaking to `TargetId` | Spoke with `TargetId` while `Active` |

| `QuestStatus` | Meaning |
|---|---|
| `NotStarted` | Quest ID has no `QuestProgress` entry in `GameState.Quests` |
| `Active` | Accepted via `QuestRules.Accept` (`AcceptQuest`), objective not yet satisfied |
| `ReadyToTurnIn` | Objective satisfied; `QuestRules.TurnIn` (`TurnInQuest`) can run |
| `Completed` | Turned in; rewards (`RewardGold`, `RewardExp`, `RewardItemId`) granted |

## Workflow

1. Create a `QuestDef` on the `Quests` tab with `Goal`, `TargetId`, `Count`, `RewardGold`, `RewardExp`, and `RewardItemId`.
2. For `CollectItems` quests whose target items double as keys (such as `sun_sigil` and `frost_sigil`), uncheck `TakeItemsOnTurnIn` so the key items remain in `Inventory` to open locked warps.
3. Add an `AcceptQuest` effect in the quest-giver's offer dialogue and a `TurnInQuest` effect in the completion dialogue.
4. Set `NpcDialogueRule` rules using `QuestStatusIs` (`Completed`, `ReadyToTurnIn`, `Active`, `NotStarted`) so the NPC responds accurately at each stage.

## Quest chains

A quest with `RequiresQuestId` (`Follows` in Studio) is locked until the quest it follows is `Completed` (`QuestRules.IsUnlocked`); until then `AcceptQuest` does nothing. Gate the offer with `QuestStatusIs <previous> Completed` so the NPC only offers it when it can be taken. `Validate` reports a chain to an unknown quest or to itself as an error.

| Sample chain | Steps | Final reward |
|---|---|---|
| Bram's forge | `forge_ore` (collect 3 `ore_chunk`) -> `forge_steel` (defeat 3 `frost_giant`) -> `forge_master` (talk to `merchant`) | `dawnbreaker` (`Light` sword) |
| Buried blade | `lizard_hunt` (defeat 4 `dune_lizard`) -> `buried_blade` (talk to `nomad`) | `flame_sword` (`Fire` sword) |

## Figure

![In-game WindowMenuView showing the Quests log with active and ready-to-turn-in entries.](../../assets/story-quests.png)

In-game `WindowMenuView` showing the `Quests` log with active and ready-to-turn-in entries.

## Check your result

Verify in `▶ Play Test` that the `Quests` menu shows progress updates (`1/3`, `Ready`) and turning in the quest grants gold, EXP, and `RewardItemId`.

## Related pages

- [Quests](../studio/quests.md)
- [Conditions and effects](conditions-and-effects.md)
- [Sample game](../getting-started/sample-game.md)
