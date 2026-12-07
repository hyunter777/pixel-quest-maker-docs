# Conditions and effects

Drive story branching, quest rewards, shops, inns, party recruitment, boss battles, scripted warps, camps, waystones, and staged scenes using the `ConditionKind` checks and `EffectKind` actions in `StoryRules`, including number variables and event cues.

## Prerequisites

- Conversations authored on the `Dialogues` tab in Quest Studio.

## Entry point and execution rules

**Core API:** `StoryRules.Check`, `StoryRules.CheckAll`, `StoryRules.ApplyAll`, `EffectOutcome`  
**Studio controls:** `ConditionList` (`Shown when` / `When` / `Opens when` / `Runs when`) and `EffectList` (`When shown` / `On pick`)

| `ConditionKind` | Fields Read | Evaluation Rule |
|---|---|---|
| `QuestStatusIs` | `Arg` (quest ID), `Status` (`QuestStatus`) | True when `state.StatusOf(Arg) == Status` |
| `FlagSet` | `Arg` (flag name) | True when `state.HasFlag(Arg)` |
| `FlagNotSet` | `Arg` (flag name) | True when `!state.HasFlag(Arg)` |
| `HasItem` | `Arg` (item ID), `Amount` | True when `Inventory.Count(Arg) >= max(1, Amount)` |
| `HasGold` | `Amount` | True when `state.Gold >= Amount` |
| `HeroInParty` | `Arg` (hero ID) | True when hero ID is currently in `state.Party` |
| `VariableAtLeast` | `Arg` (variable name), `Amount` | True when the variable `>= Amount` |
| `VariableBelow` | `Arg` (variable name), `Amount` | True when the variable `< Amount` |
| `VariableIs` | `Arg` (variable name), `Amount` | True when the variable `== Amount` |

| `EffectKind` | Fields Read | Behavior |
|---|---|---|
| `AcceptQuest` / `TurnInQuest` | `Arg` (quest ID) | Starts quest (only once the quest it follows is `Completed`) or turns in ready quest, populating `EffectOutcome.Rewards` |
| `GiveItem` / `TakeItem` | `Arg` (item ID), `Amount` | Adds or removes items in `Inventory` respecting `MaxItemStack` |
| `GiveGold` / `TakeGold` | `Amount` | Adds gold or deducts gold if `state.Gold >= Amount` |
| `SetFlag` / `ClearFlag` | `Arg` (flag name) | Inserts or removes flag in sorted `GameState.Flags` |
| `OpenShop` | `Arg` (shop ID) | Sets `EffectOutcome.OpenShopId` so `QuestDirector` opens `Shop` mode |
| `HealParty` | None | Calls `PartyRules.HealAll` and updates `RespawnMap` / `RespawnX` / `RespawnY` to current cell |
| `AddHero` / `RemoveHero` | `Arg` (hero ID), `Amount` (join level) | Joins at `max(1, Amount)` with full HP/MP and start gear (up to `MaxPartySize`), or removes hero |
| `StartBattle` | `Arg` (encounter ID) | Sets `EffectOutcome.StartEncounterId` so `QuestDirector` launches combat after the page |
| `Warp` | `Arg` (map ID), `X`, `Y`, `Facing` | Teleports party after all non-`Warp` effects on the same page complete |
| `SetVariable` / `AddVariable` | `Arg` (variable name), `Amount` | Sets the variable to `Amount`, or adds `Amount` (negative to subtract) |
| `OpenSave` | None | Opens the save slots after the page (a camp fire) |
| `FastTravel` | None | Opens the travel list of visited towns after the page (a waystone) |
| `Wait`, `Fade`, `Shake`, `Emote`, `MoveNpc`, `Camera`, `Sound`, `Music` | See [Dialogues](../studio/dialogues.md#event-cue-commands) | Event cues: recorded in `EffectOutcome.Cues` and played before the page text |

## Workflow

1. Gate NPC dialogue rules (`NpcDialogueRule.Conditions`), choices (`DialogueChoice.Conditions`), locked warps (`WarpDef.Conditions`), and map events (`MapEventDef.Conditions`) with `ConditionKind` rows.
2. Attach `DialogueEffect` actions to page `When shown` or choice `On pick` lists.
3. Combine `TakeGold` + `HealParty` behind a `HasGold` condition to build paid inns (such as `innkeeper` 30G and `oasis_keeper` 60G), use `HealParty` alone for free rests (`hermit`), or `HealParty` + `OpenSave` for a camp fire (`camp_rest`).
4. Place `EffectKind.Warp` on the same page as `SetFlag` when returning the player after an ending sequence (`scholar_crown` sets `game_cleared` and warps to `brookvale` `(14, 9)`).

## Number variables

Variables are named whole numbers that start at `0` and are stored in the save file under `"variables"`. An empty variable name is a `Validate` error.

Sample: in Brookvale, examining the wishing well lets the player toss 10 gold (`TakeGold 10`, `AddVariable well_coins 1`). A one-time event with `VariableAtLeast well_coins 5` gives a `Lucky Charm` and 3 `Quiet Incense`.

## Figure

![Quest Studio Dialogues card displaying multiple ConditionKind and EffectKind rows.](../../assets/story-conditions-effects.png)

Quest Studio `Dialogues` card displaying multiple `ConditionKind` and `EffectKind` rows.

## Check your result

Run `Validate` to verify every quest, item, shop, hero, encounter, and map argument exists and every `Warp` destination cell is walkable.

## Related pages

- [Dialogue pages](dialogues.md)
- [Effect and condition reference](../reference/effects-and-conditions.md)
- [Quest types](quests.md)
