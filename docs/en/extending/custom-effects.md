# Custom effects and conditions

Add your own C# to dialogues, map events, choices and NPC rules. A dialogue page can run your code (open a minigame, roll a random reward, start a timer), and a choice or NPC rule can ask your code a yes/no question (is it night, has the player won the race). You do not change any file of the package, so your code survives package updates.

## Prerequisites

- [Conditions and effects](../story/conditions-and-effects.md): where effects and conditions sit on a dialogue page.
- A folder for your own scripts, for example `Assets/MyGame/Scripts/`.

## 1. Make an assembly for your scripts

1. In `Assets/MyGame/Scripts/`, choose **Create > Scripting > Assembly Definition** and name it `MyGame`.
2. In its Inspector, add `PixelQuest.Core` to **Assembly Definition References** (add `PixelQuest.Data` and `PixelQuest.Presentation` too when your code needs them).
3. Apply.

Scripts without an assembly definition (the default `Assembly-CSharp`) also work; the package assemblies are referenced automatically.

## 2. Write an effect and a condition

```csharp
using PixelQuest.Core;

public static class MyEffects
{
    [PqEffect("give_random_potion", Label = "Give random potion", Help = "Amount = how many")]
    static void GiveRandomPotion(CustomEffectContext ctx)
    {
        string[] potions = { "potion", "ether", "antidote" };
        string id = potions[new System.Random().Next(potions.Length)];
        ctx.State.Inventory.Add(id, ctx.Amount, 99);
        ctx.Message("Got " + ctx.Db.Item(id).Name);
    }

    [PqCondition("steps_at_least", Label = "Walked at least", Help = "Amount = steps (variable 'steps')")]
    static bool StepsAtLeast(CustomConditionContext ctx)
    {
        return ctx.State.VariableOf("steps") >= ctx.Amount;
    }
}
```

| Rule | Detail |
|---|---|
| Effect signature | `static void Name(CustomEffectContext ctx)` (public or private) |
| Condition signature | `static bool Name(CustomConditionContext ctx)` |
| Key | Any text; trimmed; case-sensitive; one method per key |
| Found | On first use, in every assembly that references `PixelQuest.Core` (test assemblies are skipped) |

## 3. Use it in Quest Studio

1. Open a dialogue page (or a choice, map event or NPC rule).
2. Add an effect and set its kind to `Custom`. The list next to it shows every registered effect by its label (`Give random potion  (give_random_potion)`).
3. Fill `Value` (text) and `Amount` (number); what they mean is up to your code. The tooltip shows the `Help` text.
4. For a condition, set the condition kind to `Custom` the same way.

A key that no code registers shows as `(missing)` in the list. **Validate** reports it as a warning: the effect does nothing and the condition is never met. A `Custom` row with no key is an error.

## What the context gives you

| `CustomEffectContext` | Use |
|---|---|
| `Db` | The game data (`Item(id)`, `Hero(id)`, `Quest(id)`, ...) |
| `State` | The running game: `Gold`, `Inventory`, `Party`, flags (`HasFlag`), number variables (`VariableOf`, `SetVariable`) |
| `Key`, `Value`, `Amount` | The row's key, text and number |
| `Effect` | The whole row (`DialogueEffect`) |
| `Message(text)` | Adds a line to the toast shown after the page |

`CustomConditionContext` has `Db`, `State`, `Key`, `Value`, `Amount` and `Condition`.

A custom effect changes the game state and adds toast lines. To open a shop, start a battle or show the save screen from the same page, add the standard `OpenShop`, `StartBattle` or `OpenSave` effect next to it.

Flags and number variables are saved with the game, so they are the place to keep what your code needs to remember.

## Registering from code

Instead of the attributes you can register at startup, for example when the key comes from your own data:

```csharp
using PixelQuest.Core;
using UnityEngine;

static class MyHooks
{
    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
    static void Register()
    {
        PqExtensions.RegisterEffect("night_falls", ctx => ctx.State.SetVariable("hour", 21), "Night falls");
        PqExtensions.RegisterCondition("is_night", ctx => ctx.State.VariableOf("hour") >= 20, "Is night");
    }
}
```

A key registered in code replaces a marked method with the same key, and registering a key again replaces it, so the call is safe to repeat (also with Enter Play Mode Options that skip the domain reload). To see such keys in Quest Studio while editing, also register them from an editor script (`[InitializeOnLoadMethod]`).

## When something goes wrong

| Problem | What happens |
|---|---|
| Your method throws | The effect is skipped (the condition counts as not met), the rest of the page goes on, and the Console shows the key and the exception |
| Wrong signature, generic method, empty or repeated key | Not registered; **Validate** lists it under `Code` |
| Player builds | Every type with a `[PqEffect]` or `[PqCondition]` method is kept at any Managed Stripping Level. Keys registered only with `RegisterEffect` are kept by the call itself |

## Next steps

- [Game events and custom cues](events-and-cues.md)
- [Custom save data and enemy AI](save-data-and-battle-ai.md)
- [Effect and condition reference](../reference/effects-and-conditions.md)
- [Validate](../playtesting/validate.md)
