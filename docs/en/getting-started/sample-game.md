# Sample game

Pixel Quest RPG Maker ships with a complete sample RPG spanning 7 maps, 6 boss fights (one an optional superboss after the ending), 17 quests, 4 playable heroes across 4 jobs, 73 skills, 55 items, 28 enemies, 38 encounters, 20 NPCs, 103 dialogues, and 2 shops.

## Prerequisites

- `Assets/PixelQuest/Content/QuestDatabase.asset` built by `SampleContentBuilder`.
- `Assets/PixelQuest/Scenes/Quest.unity` built by `QuestSceneBuilder`.

## Entry point and sample content inventory

**Menu path:** `Tools/Pixel Quest RPG Maker/Rebuild Sample Content`  
**Source data:** `Assets/PixelQuest/Data/Editor/Content/SampleContentData.cs`

| Category | Count | Sample IDs / Details |
|---|---|---|
| Maps | 7 | `brookvale` (Town), `old_mine` (Dungeon), `whisperwood` (Field), `sandmere` (Town), `dune_sea` (Field), `frost_cavern` (Dungeon), `hollow_ruins` (Dungeon) |
| Boss fights | 6 | `boss_ogre_chief`, `thornback_troll_fight`, `dune_wyrm_fight`, `frost_warden_fight`, `hollow_king_fight`, and the optional `ember_tyrant_fight` |
| Heroes & Jobs | 4 / 4 | `knight` Rowan (`job_knight`), `mage` Orin (`job_mage`), `ranger` Tess (`job_ranger`), `cleric` Brin (`job_cleric`); each job learns 8 skills at levels 1, 3, 5, 8, 11, 14, 17, and 20, and each hero has a burst move |
| Skills & Items | 73 / 55 | Hero, burst, and enemy skills; 15 consumables (including 3 element bombs, `smoke_ball`, `return_stone`, and `quiet_incense`), 13 weapons, 9 armors, 11 accessories, and 7 key items |
| Enemies & Encounters | 28 / 38 | Region foes across forest, mine, desert, snow, and ruins, 5 boss foes, 2 rare foes (`gilded_slime`, `crystal_lizard`), and a `mimic` |
| Quests | 17 | 5 main (`goblin_trouble`, `troll_road`, `sun_sigil`, `frost_sigil`, `hollow_crown`) and 12 side quests, including 2 quest chains with unique rewards (`forge_ore` -> `forge_steel` -> `forge_master` gives `dawnbreaker`; `lizard_hunt` -> `buried_blade` gives `flame_sword`) |
| NPCs & Dialogues | 20 / 103 | Conditional rules (`elder` 7 rules, `smith` 13 rules, `seer` 10 rules), shops, inns (`innkeeper`, `oasis_keeper`, `hermit`), a dialogue portrait for every NPC |
| Shops | 2 | `smithy` (Brookvale) and `bazaar` (Sandmere) |
| Chests & Events | 21 / 21 | 21 `ChestDef` placements (one a mimic) and 21 `MapEventDef` entries, including the Brookvale opening scene, the wishing well, levers, camp fires, and waystones |
| Gimmicks | 4 gates / 8 traps | A key door in Old Mine, two lever doors in Frost Cavern, a secret passage and traps in Hollow Ruins (see [Gimmicks and travel](../world/gimmicks-and-travel.md)) |

## Story start and party joins

A new game starts in Brookvale `(14, 9)` with two heroes (`knight` and `mage`), 120 gold, and 3 `potion` items. An arrival event plays the opening scene: a tremor shakes the village and the elder names the sealed ruins past the eastern desert and the goblins in the Old Mine. The ranger Tess joins in Whisperwood (`joined_ranger`), and the cleric Brin joins in Brookvale after the goblin quest (`joined_cleric`).

## Map progression and target boss levels

| Stage | Map(s) | Main Quest | Boss Encounter | Target Level | Win Flag |
|---|---|---|---|---|---|
| 1 | `brookvale` -> `old_mine` | `goblin_trouble` | `boss_ogre_chief` (Ogre Chief) | 4 | `mine_cleared` |
| 2 | `whisperwood` | `troll_road` | `thornback_troll_fight` | 6 | `thornback_troll_defeated` |
| 3 | `sandmere` -> `dune_sea` | `sun_sigil` | `dune_wyrm_fight` (Dune Wyrm) | 9 | `dune_wyrm_defeated` |
| 4 | `frost_cavern` | `frost_sigil` | `frost_warden_fight` (two Frost Giants) | 10 | `frost_warden_defeated` |
| 5 | `hollow_ruins` | `hollow_crown` | `hollow_king_fight` | 13 | `hollow_king_defeated` (`game_cleared` ending) |
| After the ending | `hollow_ruins` | — | `ember_tyrant_fight` (Ember Tyrant, optional) | — | `ember_tyrant_defeated` |

## Workflow

1. Open `Tools/Pixel Quest RPG Maker/Quest Studio` to inspect the populated `QuestDatabase.asset`.
2. Switch to the `Maps` tab and select `brookvale`, `whisperwood`, `sandmere`, `dune_sea`, `frost_cavern`, or `hollow_ruins` to inspect warps, chests, NPCs, gimmicks, and encounter tables.
3. Click `▶ Play Test` in the topbar to start from the title screen and choose `New Game`.
4. If you overwrite sample assets and want to restore the baseline definitions, run `Tools/Pixel Quest RPG Maker/Rebuild Sample Content` (existing GUIDs stay intact).

## Figure

![Collage of Brookvale village, Whisperwood, Sandmere, Frost Cavern, and Hollow Ruins.](../../assets/sample-game.png)

Collage of Brookvale village, Whisperwood, Sandmere, Frost Cavern, and Hollow Ruins.

## Check your result

Run `Validate` in Quest Studio and run `DataTests` in `Window > General > Test Runner` (`EditMode`) to verify map warps, chests, and quest links across the sample adventure.

## Related pages

- [Installation](installation.md)
- [Five-minute tour](five-minute-tour.md)
- [Map layout and looks](../world/maps-and-looks.md)
- [Balancing battles](../battle/balance-tool.md)
