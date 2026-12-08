# Start your own game

Make your own game next to the sample with `Tools/Pixel Quest RPG Maker/New Game...`. It gets its own folder, a small town to start in, and its own copies of the heroes, enemies, skills and items, so nothing you change touches the sample adventure.

## Prerequisites

- The sample content in `Assets/PixelQuest/Content` (the new game copies its heroes, enemies, skills, items, jobs and rules).
- The Quest scene, `Assets/PixelQuest/Scenes/Quest.unity`.

## Entry point and fields

**Menu path:** `Tools/Pixel Quest RPG Maker/New Game...`

| Field / Button | Purpose |
|---|---|
| `Folder name` | Name of the game. The game is made in `Assets/<name>/`, with its database at `Assets/<name>/<name>.asset`. Letters, digits, spaces, `-` and `_` are kept |
| `Create` | Makes the game, points the Quest scene at it, and opens it in Quest Studio on its starting town |

## What you get

| Part | Contents |
|---|---|
| `Heroes/`, `Enemies/`, `Skills/`, `Items/` | Copies of every sample hero, enemy, skill and item asset. Their sprites still point at the toolkit art in `Assets/PixelQuest/Art`; replace them on each page |
| Database | The copies above, the sample jobs and rules, and one map |
| `town` map | A 20 x 14 village with two houses, a road, a well and a few props. The party starts on the road at (9, 7) |
| Start | The sample's starting party, gold and items |
| Story | Nothing yet: no quests, people, dialogues, shops, battles or ending flag |

## Workflow

1. Choose `Tools/Pixel Quest RPG Maker/New Game...`, type a `Folder name` and click `Create`.
2. Quest Studio opens on the `Maps` page with `Starting Town` selected. Paint the town, resize it or add maps.
3. Click `+ Quest Giver` in the Studio topbar to add your first quest and the person who gives it (see [NPCs](../studio/npcs.md#quest-giver-wizard)).
4. Click `▶ Play Test`. The game starts in your town.

!!! note "Which game is played"
    The Quest scene plays one database at a time: the one its `Quest Director` holds. `New Game` and `▶ Play Test` set it to the game you are working on, so a build ships that game. To go back to the sample, pick `QuestDatabase` in Quest Studio's database field and click `▶ Play Test`. `Rebuild Scene` keeps the game the scene plays.

## Figure

![The New Game window with a folder name typed in.](../../assets/new-game-window.png)

The `New Game` window.

## Check your result

Quest Studio's database field shows your game's name, the status badge reads `Valid`, and `▶ Play Test` starts the party on the road of `Starting Town`.

## Related pages

- [Sample game](sample-game.md)
- [First quest in ten minutes](first-quest.md)
- [NPCs](../studio/npcs.md)
- [Play Test](../playtesting/play-test.md)
