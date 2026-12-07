# Custom skills, damage and menu rows

Three places where your own C# changes the game itself: what a skill or item does, how much a hit hurts, and which rows the field menu has.

## Prerequisites

- [Custom effects and conditions](custom-effects.md): your own assembly that references `PixelQuest.Core` (and `PixelQuest.Presentation` for menu screens).

## Skill and item actions

An action runs after the standard part of a skill or a consumable (damage, healing, statuses), once per use.

```csharp
using PixelQuest.Core;

public static class MyActions
{
    [PqAction("drain", Label = "Drain", Help = "Amount = HP taken from each target")]
    static void Drain(CustomActionContext ctx)
    {
        if (!ctx.InBattle) return;
        foreach (Combatant foe in ctx.Targets)
        {
            ctx.Damage(foe, ctx.Amount);
            ctx.Heal(ctx.Actor, ctx.Amount);
        }
        ctx.Message("HP drained!");
    }

    [PqAction("tent", Label = "Full rest", Help = "Only outside battle")]
    static void Tent(CustomActionContext ctx)
    {
        if (ctx.InBattle) { ctx.NoEffect(); return; }
        PartyRules.HealAll(ctx.Db, ctx.State);
        ctx.Message("The party slept well.");
    }
}
```

1. In Quest Studio open `Skills` (or `Items`, for a `Consumable`).
2. In the `Use` card pick your method under `Custom action`. A text value and an amount for your code appear beside it.
3. For a skill that only runs your code, set `Kind` to `Support` and add no statuses.

| Member | What it does |
|---|---|
| `Db`, `State` | The game data and the running game. `State` is `null` in a battle run without a game (some tools and tests) |
| `Skill`, `Item` | What was used; the other one is `null` |
| `Value`, `Amount` | The text and the number from Quest Studio |
| `InBattle`, `Battle`, `Actor`, `Targets` | The battle, the user and the fighters reached. A damaging skill lists only those it hit |
| `Heroes` | Field use: the party members it was used on. Change their `Hp` and `Mp` directly |
| `Damage`, `Heal`, `RestoreMp`, `Revive`, `AddStatus` | Battle only: change a fighter and show it on the screen |
| `Roll(percent)` | A chance, rolled with the game's own random numbers |
| `Message(text)` | A line in the battle banner, or on the screen after field use |
| `NoEffect()` | Nothing happened. In battle `NO EFFECT` shows; in the field an item that did nothing else is kept |

- From the field `Skills` menu only `Heal` and `Revive` skills can be used. For anything else in the field, use an item or a menu row.
- An action works on the fighters already in the battle; it cannot bring in new ones.

## Damage formula

One method replaces the damage formula for every plain attack and every `Physical` or `Magic` skill, for heroes and enemies alike.

```csharp
using PixelQuest.Core;

public static class MyDamage
{
    [PqDamage("percent_defense", Label = "Defense in percent")]
    static int Percent(DamageContext ctx)
    {
        int blow = ctx.Attack * ctx.Power / 100;
        return blow * 50 / (50 + ctx.Defense);
    }
}
```

Pick it on the `Rules` page, in the `Custom Code` card, under `Damage formula`. `(built-in)` is the standard formula.

| Member | Meaning |
|---|---|
| `Attack`, `Defense` | `ATK` (or `MAG` for magic) and `DEF`, with `Weaken` and `Fortify` counted in |
| `Power` | The skill's power in percent; `100` for a plain attack |
| `Magic`, `Element`, `Skill` | The kind of hit. `Skill` is `null` for a plain attack |
| `Actor`, `Target`, `Battle`, `Db`, `State` | Who hits whom, and the game around them |
| `Standard` | What the built-in formula gives; return it to leave this hit as it is |

The number you return is the damage before the random spread, critical hits, `Defend` and element rates, and counts as at least `1`. Thrown items keep their flat damage. A new formula shifts every fight, so check them again with `▶ Battle Test` (see [Balancing battles](../battle/balance-tool.md)).

## Menu rows

A row of your own in the field menu plays a [custom cue](events-and-cues.md#custom-cues): a crafting list, a world map, a journal. The rows sit between `Quests` and `Save`.

```csharp
using System.Collections;
using System.Collections.Generic;
using PixelQuest.Core;
using PixelQuest.Presentation;

public static class MyMenu
{
    [PqCue("rest_menu", Label = "Rest menu", Help = "Add it under Menu entries")]
    static IEnumerator Open(CustomCueContext ctx)
    {
        var game = (QuestDirector)ctx.Host;
        var rows = new List<MenuRow> { new MenuRow("Sleep here", "10G", ctx.State.Gold >= 10) };
        int choice = -1;
        yield return game.ShowList("Rest", rows, i => choice = i);
        if (choice < 0) yield break;
        ctx.State.Gold -= 10;
        PartyRules.HealAll(ctx.Db, ctx.State);
        game.Toast("The party slept well.");
    }
}
```

1. On the `Rules` page, in the `Custom Code` card, click `+` beside `Menu entries`.
2. Type the row's name and pick your cue. With no name the row shows the cue's label.

| `QuestDirector` member | What it does |
|---|---|
| `ShowList(title, rows, picked, selected, detail)` | A list in the game's own window, with its keys and sounds. Yield it; `picked` gets the row, or `-1` for Back. `detail` gives the text under the list |
| `HideMenu()` | Puts the menu windows away while you show a screen of your own |
| `Toast(text)` | A short line on the screen, also over an open menu |

The menu comes back when the cue ends. `ShowList` also works in a cue played from a dialogue.

## Check your result

- **Validate** shows no warnings under `Code`. It warns about a key that no code registers.
- Code that throws is named in the Console, and the game goes on: a failed action is skipped, and a failed formula falls back to `Standard`.

Working versions are in `Assets/PixelQuest/Examples/Extending/`: `ExampleSteal` and `ExampleCrafting`.

## Next steps

- [Extending with code](overview.md#try-the-examples)
- [Skills](../studio/skills.md)
- [Rules](../studio/rules.md)
