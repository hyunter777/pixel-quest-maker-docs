# Custom save data and enemy AI

Two more places for your own C#: keep your own values in every save, and decide in code what an enemy does on its turn.

## Prerequisites

- [Custom effects and conditions](custom-effects.md): your own assembly that references `PixelQuest.Core`.

## Custom save data

`GameState` keeps text values by key for you. They are written into every save slot (manual, auto, play test) and come back when the save loads.

```csharp
using PixelQuest.Core;

public static class Reputation
{
    [PqEffect("rep_add", Label = "Add reputation", Help = "Amount = points")]
    static void Add(CustomEffectContext ctx)
    {
        int rep = ctx.State.CustomInt("mygame.reputation") + ctx.Amount;
        ctx.State.SetCustom("mygame.reputation", rep);
        ctx.Message("Reputation " + rep);
    }

    [PqCondition("rep_at_least", Label = "Reputation at least", Help = "Amount = points")]
    static bool AtLeast(CustomConditionContext ctx) => ctx.State.CustomInt("mygame.reputation") >= ctx.Amount;
}
```

| Member | What it does |
|---|---|
| `SetCustom(key, text)` / `SetCustom(key, number)` | Sets a value. `""` or `null` removes the key |
| `CustomOf(key)` | The value, or `""` when it is not set |
| `CustomInt(key, fallback)` | The value as a whole number, or `fallback` (default `0`) |
| `HasCustom(key)` / `RemoveCustom(key)` | Checks or removes a key |
| `Custom` | Every value, sorted by key |

- Keys are case-sensitive. Start them with a prefix of your own (`mygame.`) so values from different code never meet.
- Store lists or records as text you write and read yourself, for example with `JsonUtility`.
- `PqEvents.CustomChanged` (key, old value, new value) fires when a value really changes. Loading a save does not fire it.
- A save without custom values has the same shape as before, and older saves load with no custom values.
- For numbers the story uses in conditions, the built-in [variables](../story/conditions-and-effects.md) need no code.

## Custom enemy AI

Each turn an enemy asks its AI for a command. The built-in AI follows the enemy's **Battle Script** rules and **Skill Chance**. Your AI is a class:

```csharp
using System.Linq;
using PixelQuest.Core;

[PqBattleAI("focus_weakest", Label = "Focus the weakest", Help = "Attacks the hero with the least HP")]
public sealed class FocusWeakest : IBattleAI
{
    public BattleCommand Choose(GameDatabase db, BattleState battle, Combatant enemy)
    {
        // below half HP: let the built-in AI use the battle script (heals, buffs)
        if (enemy.Hp * 2 < enemy.Stats.MaxHp) return BattleRules.DefaultAI.Choose(db, battle, enemy);

        Combatant target = battle.Party.Where(h => h.Alive).OrderBy(h => h.Hp).FirstOrDefault();
        return target == null ? null : BattleCommand.Attack(enemy.Index, target.Index);
    }
}
```

1. In Quest Studio open the enemy. In the **Battle Script** card, set **AI** to your AI (by its label).
2. Every enemy with that AI uses it; the others keep the built-in AI.

| Rule | Detail |
|---|---|
| Class | Implements `IBattleAI`, not abstract or generic, with a constructor without parameters |
| One instance | Made once and shared by every enemy with the key. Keep per-battle memory in a `ConditionalWeakTable<BattleState, T>`, not in plain fields, so it goes away with the battle |
| Commands | `Attack` or `Skill` (`SkillId`, `TargetIndex`; the skill's own target decides the side). `Flee` makes the foe run away for good and it gives no rewards; a boss attacks instead. When every foe has run, the battle counts as won, also for the win flag of a fixed battle. Other kinds become `Attack`. A charged skill fails at once when the foe is silenced or short of MP. `null` attacks the first living hero. `Actor` is always set to the enemy |
| Randomness | Use `battle.Rng`, so a battle replays the same way from a save |
| Not replaced | Phases, Runs Away % and a charged skill released this turn still happen before your AI is asked |
| Errors | An AI that throws is logged to the Console with its key, and the built-in AI picks that turn |
| Unknown key | The built-in AI is used; **Validate** warns |
| Registering in code | `PqExtensions.RegisterBattleAI("key", new MyAI(), "Label")` |

## Next steps

- [Game events and custom cues](events-and-cues.md)
- [Enemies](../studio/enemies.md)
- [Elements and foe scripts](../battle/elements-and-scripts.md)
