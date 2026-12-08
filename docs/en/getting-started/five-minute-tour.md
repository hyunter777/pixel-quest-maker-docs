# Five-minute tour

Open Quest Studio, inspect the core tabs, launch Play Test, and walk through the opening village, dialogue, field menu, and first battle in five minutes.

## Prerequisites

- Sample database loaded at `Assets/PixelQuest/Content/QuestDatabase.asset`.
- `Assets/PixelQuest/Scenes/Quest.unity` present in the project.

## Entry point and default controls

**Menu path:** `Tools/Pixel Quest RPG Maker/Quest Studio`  
**Launch button:** `▶ Play Test` (Studio topbar)

| Action | Keyboard Default | Gamepad Default | Fixed Secondary |
|---|---|---|---|
| Move (`Up`, `Down`, `Left`, `Right`) | `W`, `S`, `A`, `D` | D-Pad | Arrow keys, Left Stick |
| Confirm / Interact | `Z` | `buttonSouth` | `Enter`, `NumpadEnter`, `Space` |
| Cancel | `X` | `buttonEast` | `Escape`, `Backspace` |
| Field Menu | `X` | `buttonNorth` | `Escape`, `Start` |
| Run (hold while walking) | Hold `Shift` (or `X`, `Cancel`) | Hold `buttonEast` | `Backspace` |
| Auto battle (command selection) | `Tab` | `buttonNorth` | — |
| `QuickSave` / `QuickLoad` | `<Keyboard>/f5` / `<Keyboard>/f9` | — | — |

## Workflow

1. Open `Tools/Pixel Quest RPG Maker/Quest Studio` and verify the topbar object field shows `QuestDatabase` and the status badge displays `Valid`.
2. Click `Heroes` under `PARTY & COMBAT` to inspect `knight`, `mage`, `ranger`, and `cleric`.
3. Click `Maps` under `WORLD` and select `brookvale` to view the town grid, warp `(27, 8)` to `old_mine`, and warp `(14, 15)` to `whisperwood`.
4. Click `Rules` under `SYSTEM` to check `Start Map` (Brookvale), `Start X` (`14`), `Start Y` (`9`), and `Start Party` (Rowan, Orin).
5. Click `▶ Play Test` in the topbar. Unity saves assets, opens `Quest.unity`, and enters Play Mode at the title screen (`New Game`, `Continue`, `Load`, `Options`, `Quit`).
6. Choose `New Game` and watch the opening scene in Brookvale. Talk to `elder` using `Z` or `Enter` to accept `goblin_trouble`, open the field menu with `X` or `Escape` (`Items`, `Skills`, `Equip`, `Status`, `Quests`, `Save`, `Options`), and walk east through `(27, 8)` into `old_mine` for combat. In battle, press `Tab` to let the party fight on auto.
7. Exit Play Mode to return to your previous scene automatically.

## Figure

![Title screen with New Game, Continue, Load, Options, and Quit over pixel backdrop.](../../assets/five-minute-tour.png)

Title screen with `New Game`, `Continue`, `Load`, `Options`, and `Quit` over pixel backdrop.

## Check your result

Confirm that entering Play Mode via `▶ Play Test` writes the temporary run to `playtest.json` without overwriting `slot1.json`..`slot3.json`, and exiting Play Mode restores the scene you had open beforehand.

## Related pages

- [Sample game](sample-game.md)
- [First quest in ten minutes](first-quest.md)
- [Play Test](../playtesting/play-test.md)
- [Options and controls](../saves/options.md)
