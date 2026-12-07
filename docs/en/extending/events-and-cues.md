# Game events and custom cues

Two more ways to add your own C#: listen to moments of the game (a map entered, a battle won, a quest finished), and play your own presentation inside a dialogue (lightning, a cut-in, a minigame) that the dialogue waits for.

## Prerequisites

- [Custom effects and conditions](custom-effects.md): your own assembly that references `PixelQuest.Core`.

## Game events

Subscribe to `PqEvents` from any script. Every event hands over the running `GameState` first.

```csharp
using PixelQuest.Core;
using UnityEngine;

public class Achievements : MonoBehaviour
{
    void OnEnable()
    {
        PqEvents.BattleEnded += OnBattleEnded;
        PqEvents.QuestChanged += OnQuestChanged;
    }

    void OnDisable()
    {
        PqEvents.BattleEnded -= OnBattleEnded;
        PqEvents.QuestChanged -= OnQuestChanged;
    }

    void OnBattleEnded(GameState state, string encounterId, BattleOutcome outcome)
    {
        if (outcome == BattleOutcome.Victory) state.SetVariable("wins", state.VariableOf("wins") + 1);
    }

    void OnQuestChanged(GameState state, string questId, QuestStatus status)
    {
        if (status == QuestStatus.Completed) Debug.Log("Quest done: " + questId);
    }
}
```

| Event | Arguments after `GameState` | When |
|---|---|---|
| `MapEntered` | map id | The party arrives on a map (also after loading a save), before the arrival autosave and the map's arrival event |
| `DialogueStarted` | dialogue id, npc id (`""` for a map event) | A dialogue begins |
| `DialogueEnded` | dialogue id, npc id | A dialogue ends, after its effects |
| `BattleStarted` | encounter id | A battle begins |
| `BattleEnded` | encounter id, `Victory` / `Defeat` / `Fled` | A battle ends, after the rewards or the defeat penalty. A retried defeat ends with `Defeat`, then `BattleStarted` comes again |
| `QuestChanged` | quest id, new status | `Active`, `ReadyToTurnIn` (and back), `Completed` (after the reward is given) |
| `FlagChanged` | flag, `true` on / `false` off | A story flag really changes |
| `VariableChanged` | name, old value, new value | A number variable really changes |
| `CustomChanged` | key, old value, new value (`""` = not set) | A [custom save value](save-data-and-battle-ai.md) really changes |
| `Saved` | slot (`slot1`..`slot3`, `auto`, `playtest`, `memory`) | The game was saved |
| `Loaded` | slot | A save was loaded and is now the running game |

The quest, flag and variable events fire whenever the rules change them, also while **Play Test Here** builds a story point. Loading a save fires only `Loaded`. A listener that throws is skipped and logged to the Console; the other listeners still run.

## Custom cues

A cue plays before the page text, in page order, like the built-in `Wait`, `Fade` or `Shake`. Yours is a coroutine:

```csharp
using System.Collections;
using PixelQuest.Core;
using UnityEngine;

public static class MyCues
{
    [PqCue("lightning", Label = "Lightning", Help = "Amount = flashes")]
    static IEnumerator Lightning(CustomCueContext ctx)
    {
        var director = (MonoBehaviour)ctx.Host;   // the QuestDirector playing the cue
        for (int i = 0; i < Mathf.Max(1, ctx.Amount); i++)
        {
            // show your flash here (a full-screen image, a light, a sound)
            yield return new WaitForSeconds(0.15f);
        }
    }
}
```

1. In Quest Studio add an effect to a dialogue page and set its kind to `CustomCue`.
2. Pick your cue from the list (by its label), and fill `Value` and `Amount`.

| Rule | Detail |
|---|---|
| Signature | `static IEnumerator Name(CustomCueContext ctx)` |
| Context | `Db`, `State`, `Key`, `Value`, `Amount`, `Effect`, `Host` (the `QuestDirector`) |
| Waiting | `yield return` anything a Unity coroutine accepts, including another `IEnumerator`. Yield nested routines directly rather than through `StartCoroutine`, so an error in them is caught too |
| Errors | A cue that throws stops there; the dialogue goes on and the Console names the key |
| Unknown key | Skipped; **Validate** warns. A row with no key is an error |
| Registering in code | `PqExtensions.RegisterCue("key", ctx => MyRoutine(ctx), "Label")` |

The dialogue box hides while cues play and comes back for the page text.

A cue can also open from the field menu, and can show a list in the game's own window: see [Menu rows](skills-damage-menu.md#menu-rows).

## Next steps

- [Custom effects and conditions](custom-effects.md)
- [Custom save data and enemy AI](save-data-and-battle-ai.md)
- [Custom skills, damage and menu rows](skills-damage-menu.md)
- [Conditions and effects](../story/conditions-and-effects.md)
