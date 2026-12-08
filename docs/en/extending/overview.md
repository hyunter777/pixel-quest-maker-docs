# Extending with code

Use the sample game as your template and put your own C# on top. Every extension point works from your own folder, so the package files stay as they are and a package update keeps your code.

## Prerequisites

- Basic C# in Unity.
- The sample game runs with **Play Test** in Quest Studio.

## Pick the extension point

| You want to | Use | Page |
|---|---|---|
| Run your code from a dialogue page, or ask it a yes/no question | `[PqEffect]`, `[PqCondition]` | [Custom effects and conditions](custom-effects.md) |
| Play your own moment inside a dialogue | `[PqCue]` | [Game events and custom cues](events-and-cues.md) |
| React to a map, battle, quest, flag or save | `PqEvents` | [Game events and custom cues](events-and-cues.md) |
| Keep your own values in the save | `GameState.SetCustom` | [Custom save data and enemy AI](save-data-and-battle-ai.md) |
| Decide what an enemy does | `[PqBattleAI]` | [Custom save data and enemy AI](save-data-and-battle-ai.md) |
| Give a skill or item an effect of its own | `[PqAction]` | [Custom skills, damage and menu rows](skills-damage-menu.md) |
| Use your own damage formula | `[PqDamage]` | [Custom skills, damage and menu rows](skills-damage-menu.md#damage-formula) |
| Put a row of your own in the field menu | `[PqCue]` and `Menu entries` | [Custom skills, damage and menu rows](skills-damage-menu.md#menu-rows) |
| Show a screen your own way | A view class | [Replace a screen](#replace-a-screen) |

Story numbers and switches need no code: see [Conditions and effects](../story/conditions-and-effects.md).

## Where your files go

| Folder | Contents |
|---|---|
| `Assets/PixelQuest/` | The package. Edit the game data in Quest Studio; leave the scripts alone |
| `Assets/MyGame/Scripts/` | Your scripts, with your own assembly definition that references `PixelQuest.Core` (and `PixelQuest.Presentation` for screens and sounds) |

## Try the examples

`Assets/PixelQuest/Examples/Extending/` holds one small script per extension point. The sample game does not use them, so you can delete `Assets/PixelQuest/Examples/` at any time.

| Script | In Quest Studio | What it does |
|---|---|---|
| `ExampleStory` | `Custom` effect `Example: campfire rest` | Standing heroes get back `Amount` percent of their max HP (`0` = 50 percent) |
| `ExampleStory` | `Custom` condition `Example: steps walked` | Met when the party has walked `Amount` steps |
| `ExampleLightning` | `CustomCue` effect `Example: lightning` | White flashes, a sound and a screen shake; the dialogue waits |
| `ExampleJournal` | `Custom` condition `Example: maps visited` | A component that remembers visited maps and beaten bosses in the save |
| `ExampleCowardAI` | Enemy `AI`: `Example: coward` | The foe runs away below 40 percent HP |
| `ExampleSteal` | Skill `Custom action`: `Example: steal` | Takes an item or gold from the foe; `Amount` is the chance in percent |
| `ExampleSteal` | Item `Custom action`: `Example: purse of gold` | Gives `Amount` gold |
| `ExampleSteal` | Rules `Damage formula`: `Example: defense in percent` | Defense cuts damage by a share instead of a fixed number |
| `ExampleCrafting` | Rules `Menu entries`: `Example: crafting` | Three potions become a greater one |

1. In Quest Studio open `Enemies`, select `Goblin Scout`, and set **AI** in the **Battle Script** card to `Example: coward`.
2. Click `▶ Battle Test` and hurt a goblin without beating it. It runs away on its next turn.
3. For the journal, open `Assets/PixelQuest/Scenes/Quest.unity` and put the `ExampleJournal` component on any object.

To make your own version, copy one script (not the whole folder) into `Assets/MyGame/Scripts/`, then change the namespace, the class name and the key. Two scripts with the same key give a **Validate** warning, and only the first one is used.

## Replace a screen

`QuestDirector` talks to the screen through view classes: `WorldView`, `TitleView`, `TransitionView`, `HudView`, `DialogueView`, `MenuView` and `BattleView`.

1. Write a class that inherits from one of them and implements its abstract methods. Methods marked `virtual` are optional.
2. Put the component in `Assets/PixelQuest/Scenes/Quest.unity`.
3. On the `QuestDirector` component, drag it into the matching field (for example `Hud View`), and disable the object of the old view.

```csharp
using PixelQuest.Presentation;
using UnityEngine;

public class LogHud : HudView
{
    public override void Toast(string text) => Debug.Log(text);
    public override void SetPrompt(string text) { }
    public override void SetQuestTracker(string text) { }
    public override void ShowMapName(string name) => Debug.Log("Map: " + name);
    public override void SetVisible(bool visible) { }
}
```

!!! warning
    **Tools > Pixel Quest RPG Maker > Rebuild Scene** makes `Quest.unity` from scratch, so components you put there and swapped views are gone. Keep them in a prefab of your own so they are quick to put back.

## Check your result

- **Validate** shows no warnings under `Code`.
- The Console has no `custom code ... failed` lines after a play test.

## Next steps

- [Custom effects and conditions](custom-effects.md)
- [Architecture](../concepts/architecture.md)
