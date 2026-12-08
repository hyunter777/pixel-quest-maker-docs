# Dialogue pages

Build linear and branching conversations out of `DialogueDef` node graphs, speaker tokens, and `DialogueSession` runtime progression.

## Prerequisites

- NPCs and dialogues open in `Tools/Pixel Quest RPG Maker/Quest Studio`.

## Entry point and dialogue classes

**Studio path:** `Tools/Pixel Quest RPG Maker/Quest Studio` -> `WORLD` -> `Dialogues` / `NPCs`  
**Core types:** `DialogueDef`, `DialogueNode`, `DialogueChoice`, `NpcDialogueRule`, `StoryRules.DialogueFor`, `DialogueSession`

| Member | Type | Role |
|---|---|---|
| `DialogueDef.Id` | `string` | Unique conversation ID |
| `DialogueDef.Nodes` | `List<DialogueNode>` | Page list; `Nodes[0]` (`START`) is always the entry page |
| `DialogueNode.Id` | `string` | Page ID targeted by `Next` and `DialogueChoice.Next` |
| `DialogueNode.Speaker` | `string` | `""` = talked-to NPC, `"player"` = party leader, or an explicit NPC ID |
| `DialogueNode.Text` | `string` | Text rendered inside `DialogueBoxView` |
| `DialogueNode.Next` | `string` | Target page ID when no visible choices exist (`""` ends the dialogue) |
| `DialogueNode.Choices` | `List<DialogueChoice>` | Optional player choices with `Text`, `Next`, `Conditions`, and `Effects` |
| `DialogueSession` | Runtime class | Tracks `Current` node, visible choices filtered by `StoryRules.CheckAll`, and `Advance` / `Choose` |

## Workflow

1. When talking to an NPC via `WorldRules.Interact`, `StoryRules.DialogueFor(db, state, npcId)` evaluates `NpcDef.Dialogues` from top to bottom and picks the first `NpcDialogueRule` whose `Conditions` all pass.
2. `DialogueSession` starts at `DialogueDef.Nodes[0]` and immediately executes any `DialogueNode.Effects` (`When shown`).
3. If `DialogueSession` finds one or more choices whose `Conditions` pass (`Shown when`), `DialogueBoxView` renders those choices; picking a choice executes `DialogueChoice.Effects` (`On pick`) and moves to `choice.Next`.
4. If no visible choices exist, pressing `Confirm` advances to `node.Next` (or ends the conversation when `Next` is empty).
5. Event cues on a page (`Wait`, `Fade`, `Shake`, `Emote`, `MoveNpc`, `Camera`, `Sound`, `Music`) are recorded in `EffectOutcome.Cues` and played in order before the page text shows. A page with no text plays its cues and moves on by itself.

## Speakers, portraits, and narrator lines

| Speaker | Dialogue box |
|---|---|
| An NPC | Name plate and the NPC's `Dialogue portrait`, or a bust cut from its field sprite when no portrait is set |
| `"player"` | Name plate and the party leader's portrait |
| Nobody (an empty speaker in a map event, such as a sign, a waystone, or a narrator line) | A plain box with no name plate and no portrait; the text uses the full width |

The six boss NPCs of the sample game show a face close-up in dialogue. On the field they stand at 0.7x of their battle art, about twice a hero's height.

## Arrival events and the opening

A map event with `On arriving on the map` runs its dialogue when the party arrives on the map. The sample game opens this way: a `Once` arrival event on Brookvale plays a short scene with a screen shake, balloons, and camera pans that sets out the story (see [Chests and events](../world/chests-and-events.md#arrival-events)).

## Figure

![In-game DialogueBoxView showing speaker portrait, text, and branching choices.](../../assets/story-dialogue-flow.png)

In-game `DialogueBoxView` showing speaker portrait, text, and branching choices.

## Check your result

Inspect the `Preview` outline card at the bottom of the `Dialogues` tab to verify every page path terminates cleanly and no page references an unknown `Next` ID.

## Related pages

- [Dialogues](../studio/dialogues.md)
- [NPCs](../studio/npcs.md)
- [Conditions and effects](conditions-and-effects.md)
