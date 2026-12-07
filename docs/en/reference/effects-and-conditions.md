# Effect and condition reference

Field-by-field reference tables for `ConditionKind`, `EffectKind`, `Emote`, `StatusKind`, `SkillKind`, `Element`, `ItemKind`, `TargetKind`, `QuestGoal`, `AiCondition`, `AiTarget`, `GateKind`, and `Stat` defined in `Assets/PixelQuest/Core/Defs/Definitions.cs`.

## Prerequisites

- Familiarity with [Conditions and effects](../story/conditions-and-effects.md).

## Entry point and `ConditionKind` table (10 kinds)

**Source file:** `Assets/PixelQuest/Core/Defs/Definitions.cs`

| `ConditionKind` | `Arg` | `Status` | `Amount` | True When |
|---|---|---|---|---|
| `QuestStatusIs` | Quest ID | `NotStarted` / `Active` / `ReadyToTurnIn` / `Completed` | — | `state.StatusOf(Arg) == Status` |
| `FlagSet` | Flag name | — | — | `state.HasFlag(Arg)` |
| `FlagNotSet` | Flag name | — | — | `!state.HasFlag(Arg)` |
| `HasItem` | Item ID | — | Minimum count (`0`/`1` = at least `1`) | `Inventory.Count(Arg) >= max(1, Amount)` |
| `HasGold` | — | — | Minimum gold | `state.Gold >= Amount` |
| `HeroInParty` | Hero ID | — | — | Hero ID is in `state.Party` |
| `VariableAtLeast` | Variable name | — | Value | Variable `>= Amount` (unset = `0`) |
| `VariableBelow` | Variable name | — | Value | Variable `< Amount` (unset = `0`) |
| `VariableIs` | Variable name | — | Value | Variable `== Amount` (unset = `0`) |
| `Custom` | Key of a registered condition | — | Handed to the code (with `Value` text) | Your code returns true (see [Custom effects and conditions](../extending/custom-effects.md)) |

## `EffectKind` table (28 kinds)

| `EffectKind` | `Arg` | `Amount` | `X`, `Y`, `Facing` | Action |
|---|---|---|---|---|
| `AcceptQuest` | Quest ID | — | — | Starts quest (`QuestRules.Accept`) |
| `TurnInQuest` | Quest ID | — | — | Completes ready quest (`QuestRules.TurnIn`) |
| `GiveItem` | Item ID | Count | — | Adds item(s) to `Inventory` |
| `TakeItem` | Item ID | Count | — | Removes item(s) from `Inventory` |
| `GiveGold` | — | Gold delta | — | Adds gold (`> 0`) or subtracts if sufficient |
| `TakeGold` | — | Gold amount | — | Subtracts gold if `state.Gold >= Amount` |
| `SetFlag` | Flag name | — | — | Inserts flag into sorted `GameState.Flags` |
| `ClearFlag` | Flag name | — | — | Removes flag from `GameState.Flags` |
| `OpenShop` | Shop ID | — | — | Opens `Shop` mode after dialogue |
| `HealParty` | — | — | — | Full HP/MP restore (including knocked out) and sets respawn cell |
| `AddHero` | Hero ID | Join level | — | Adds hero at `max(1, Amount)` if party has room |
| `RemoveHero` | Hero ID | — | — | Removes hero from `state.Party` |
| `StartBattle` | Encounter ID | — | — | Starts battle after page closes |
| `Warp` | Map ID | — | `X`, `Y`, `Facing` | Moves party after all other effects on the same page finish |
| `SetVariable` | Variable name | New value | — | Sets the variable to `Amount` |
| `AddVariable` | Variable name | Delta (negative subtracts) | — | Adds `Amount` to the variable |
| `OpenSave` | — | — | — | Opens the save slots after the page (a camp) |
| `FastTravel` | — | — | — | Opens the travel list of visited towns after the page (a waystone) |
| `Wait` | — | Tenths of a second | — | Event cue: pauses the scene |
| `Fade` | `out` or `in` | — | — | Event cue: fades the screen to black or back |
| `Shake` | — | Strength `1`..`3` | — | Event cue: shakes the screen |
| `Emote` | NPC ID (`""` = the speaker, `"player"` = the leader) | `Emote` value | — | Event cue: a balloon over a head |
| `MoveNpc` | NPC ID | — | `X`, `Y`, `Facing` | Event cue: the NPC walks to the cell (across, then up or down) |
| `Camera` | `""` (pan) or `back` | — | `X`, `Y` | Event cue: pans to the cell, or back to the party |
| `Sound` | Sound key | — | — | Event cue: plays `Audio/Sfx/<key>.ogg` |
| `Music` | Music key (`""` = the map's own) | — | — | Event cue: changes the music |
| `Custom` | Key of a registered effect | Handed to the code (with `Value` text) | — | Runs your code with the other effects of the page (see [Custom effects and conditions](../extending/custom-effects.md)) |
| `CustomCue` | Key of a registered cue | Handed to the code (with `Value` text) | — | Event cue: plays your coroutine before the page text (see [Game events and custom cues](../extending/events-and-cues.md)) |

## Combat, item, quest, and stat enums

| Enum | Exact Values (`Definitions.cs`) |
|---|---|
| `Stat` | `MaxHp`, `MaxMp`, `Atk`, `Def`, `Mag`, `Spd` |
| `TargetKind` | `OneEnemy`, `AllEnemies`, `OneAlly`, `AllAllies`, `Self` |
| `SkillKind` | `Physical`, `Magic`, `Heal`, `Support`, `Revive` |
| `StatusKind` | `Poison`, `Sleep`, `Silence`, `Weaken`, `Fortify`, `Regen`, `Blind`, `Stun`, `Haste`, `Slow` |
| `Element` | `None` (shown as `Physical`), `Fire`, `Ice`, `Thunder`, `Light`, `Dark` |
| `Emote` | `Exclaim`, `Question`, `Silence`, `Music`, `Anger`, `Idea` |
| `AiCondition` | `Always`, `HpBelow`, `EveryNRounds`, `FirstRound`, `AlliesAtMost`, `HpAbove` |
| `AiTarget` | `Random`, `LowestHp`, `NoStatus`, `HighestHp` |
| `GateKind` | `Switch`, `Key`, `Secret` |
| `CommandKind` (`Battle.cs`) | `Attack`, `Skill`, `Item`, `Defend`, `Flee`, `Burst` |
| `ItemKind` | `Consumable`, `Weapon`, `Armor`, `Accessory`, `Key` |
| `EquipSlot` | `Weapon`, `Armor`, `Accessory` |
| `QuestGoal` | `DefeatEnemies`, `CollectItems`, `TalkTo` |

## Workflow

1. Look up the required `Arg`, `Amount`, `Status`, and coordinate fields before adding rules in Quest Studio.
2. Run `Validate` in Quest Studio to confirm every referenced ID exists.

## Figure

![Diagram mapping ConditionKind and EffectKind to their Arg, Amount, Status, and Warp fields.](../../assets/ref-effects.png)

Diagram mapping `ConditionKind` and `EffectKind` to their `Arg`, `Amount`, `Status`, and `Warp` fields.

## Check your result

Verify in Quest Studio's `Dialogues`, `NPCs`, or `Maps` inspector that only fields relevant to the chosen `EffectKind` or `ConditionKind` are shown and populated.

## Related pages

- [Conditions and effects](../story/conditions-and-effects.md)
- [Dialogue pages](../story/dialogues.md)
- [Quest types](../story/quests.md)
