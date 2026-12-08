# Screenshot and diagram inventory

All 50 image slots are listed below. Each asset lives under `docs/assets/<asset-id>.png` (or `.svg` for diagrams) once prepared by PM.

| Asset id | Status | Used on | What to show |
|---|---|---|---|
| `game-overview` | ready | `index.md` | Split view of Quest Studio next to an active sample battle in Play Mode |
| `feature-map` | ready | `introduction/features.md` | Diagram of Core rules, Quest Studio authoring, Play Test, and Balance CLI |
| `project-requirements` | ready | `introduction/requirements.md` | Unity Package Manager showing URP 2D, Input System, and Test Framework |
| `package-manager` | ready | `getting-started/installation.md` | Project window showing `Assets/PixelQuest/` folders and `Tools/Pixel Quest RPG Maker/` menu |
| `sample-game` | ready | `getting-started/sample-game.md` | Collage of Brookvale village, Whisperwood, Sandmere, Frost Cavern, and Hollow Ruins |
| `five-minute-tour` | ready | `getting-started/five-minute-tour.md` | Title screen with New Game, Continue, Load, Options, and Quit over pixel backdrop |
| `first-quest-wizard` | ready | `getting-started/first-quest.md` | New Enemy and New Skill wizard windows side by side |
| `architecture` | ready | `concepts/architecture.md` | Diagram of `Core <- Data <- Presentation <- Data.Editor <- Editor` dependencies |
| `definitions-state` | ready | `concepts/definitions-and-state.md` | Diagram showing `QuestDatabaseAsset.BuildDatabase()` feeding `GameDatabase` alongside `GameState` |
| `rules-events` | ready | `concepts/rules-and-events.md` | Diagram of pure rule call returning `MoveResult`, `EffectOutcome`, and `BattleEvent` |
| `studio-overview` | ready | `studio/index.md` | Quest Studio window showing topbar, 4 sidebar groups with count badges, list, form, and `PROBLEMS` panel |
| `studio-heroes` | ready | `studio/heroes.md` | Quest Studio `Heroes` tab with Knight selected, Job picker, `BaseStats`, and `Growth` |
| `studio-jobs` | ready | `studio/jobs.md` | Quest Studio `Jobs` tab showing `StatBonus`, `Skills`, and `EquipTags` |
| `studio-enemies` | ready | `studio/enemies.md` | Quest Studio `Enemies` tab showing the animated `Battle Look` 6-pose strip and stats |
| `studio-skills` | ready | `studio/skills.md` | Quest Studio `Skills` tab showing the looping `Battle Effect` strip preview and `Statuses` |
| `studio-items` | ready | `studio/items.md` | Quest Studio `Items` tab showing `Equipment` stat bonus, `Equip Tag`, and `Found At` |
| `studio-maps` | ready | `studio/maps.md` | Quest Studio `Maps` tab showing grid editor, palette, layers, placement inspector, and `Play Test Here` |
| `studio-npcs` | ready | `studio/npcs.md` | Quest Studio `NPCs` tab with Elder selected and priority-ordered `What they say` rules |
| `studio-dialogues` | ready | `studio/dialogues.md` | Quest Studio `Dialogues` tab showing `START` page card, choices, effects, and live `Preview` outline |
| `studio-shops` | ready | `studio/shops.md` | Quest Studio `Shops` tab showing `Goods` list with item icons and gold prices |
| `studio-encounters` | ready | `studio/encounters.md` | Quest Studio `Encounters` tab showing the `Lineup` stage preview and `Win Flag` |
| `studio-quests` | ready | `studio/quests.md` | Quest Studio `Quests` tab showing `Goal`, `TargetId`, `Count`, and reward fields |
| `studio-rules` | ready | `studio/rules.md` | Quest Studio `Rules` tab showing `Starting Setup`, `Progression`, and `Battle Tuning` cards |
| `world-map-looks` | ready | `world/maps-and-looks.md` | Side-by-side in-game views of `Village`, `Forest`, `Desert`, `Ice`, `Dungeon`, and `Ruins` looks |
| `world-warps` | ready | `world/warps-and-doors.md` | Quest Studio `Maps` inspector with a conditional `WarpDef` (`Opens when` and `Locked dialogue`) |
| `world-chests-events` | ready | `world/chests-and-events.md` | In-game party opening a chest (`c`) and triggering a touch event (`!`) on a dungeon map |
| `world-gimmicks-travel` | ready | `world/gimmicks-and-travel.md` | In-game Frost Cavern lever and switch door next to the `Travel` list with the region map opened from a waystone |
| `world-encounters` | ready | `world/encounter-tables.md` | Quest Studio `Maps` settings card showing `Steps between battles`, `Only in tall grass`, and weighted encounters |
| `story-dialogue-flow` | ready | `story/dialogues.md` | In-game `DialogueBoxView` showing speaker portrait, text, and branching choices |
| `story-conditions-effects` | ready | `story/conditions-and-effects.md` | Quest Studio `Dialogues` card displaying multiple `ConditionKind` and `EffectKind` rows |
| `story-quests` | ready | `story/quests.md` | In-game `WindowMenuView` showing the `Quests` log with active and ready-to-turn-in entries |
| `story-flags-ending` | ready | `story/flags-and-ending.md` | In-game `EndingView` dawn road and credits screen after `EndFlag` is set |
| `battle-turn-order` | ready | `battle/turn-order.md` | In-game `SideBattleView` during command selection for the 4-hero party |
| `battle-statuses` | ready | `battle/skills-and-statuses.md` | In-game battle showing active status badges (`Poison`, `Sleep`, `Silence`, `Weaken`, `Fortify`, `Regen`) |
| `battle-elements-scripts` | ready | `battle/elements-and-scripts.md` | In-game target plate showing a foe's `WEAK` icons beside the Quest Studio `Battle Script` and `Boss Phases` cards |
| `battle-boss` | ready | `battle/bosses-and-fixed-battles.md` | In-game boss intro banner and scaled boss sprite in `SideBattleView` |
| `battle-balance-tool` | ready | `battle/balance-tool.md` | Terminal output of `dotnet run -c Release --project tools/Balance -- ladder` and generated `ladder.md` table |
| `playtest-full` | ready | `playtesting/play-test.md` | Quest Studio topbar highlighting `▶ Battle Test` and `▶ Play Test` launching `Quest.unity` |
| `playtest-here` | ready | `playtesting/play-test-here.md` | Quest Studio `Maps` right-click context menu and `Play Test Here` preset card |
| `playtest-validate` | ready | `playtesting/validate.md` | Quest Studio `PROBLEMS` panel open at bottom with clickable error and warning rows |
| `saves-slots` | ready | `saves/save-slots.md` | In-game 3-slot Save/Load menu showing leader name, level, map name, and play time |
| `saves-options` | ready | `saves/options.md` | In-game `Options` menu and `Controls` rebinding screen for keyboard and gamepad |
| `art-sprites` | ready | `art-audio/replacing-sprites.md` | Sprite sheet layout diagram showing 4x5 walk sheet (`_walk.png`) and 7-pose battle sheet (`_battle.png`) |
| `art-tilesets` | ready | `art-audio/tilesets-per-look.md` | Inspector view of `QuestArtSet` showing `LookArt` fields and 47-tile blob sheet |
| `art-audio` | ready | `art-audio/music-and-sounds.md` | Project view of `Assets/PixelQuest/Audio/Bgm`, `Audio/Sfx`, and `SOURCES.md` |
| `ref-menus` | ready | `reference/menus.md` | Expanded `Tools/Pixel Quest RPG Maker/` menu and `Create > Pixel Quest RPG Maker` asset menu |
| `ref-effects` | ready | `reference/effects-and-conditions.md` | Diagram mapping `ConditionKind` and `EffectKind` to their `Arg`, `Amount`, `Status`, and `Warp` fields |
| `ref-faq` | ready | `reference/faq.md` | Diagram of project-owned `Content/` and headless `tools/CoreTests` workflow |
| `ref-troubleshooting` | ready | `reference/troubleshooting.md` | Sample validation error in `PROBLEMS` panel paired with the fix in Quest Studio |
| `ref-changelog` | ready | `reference/changelog.md` | Overview collage of Pixel Quest RPG Maker 1.0.0 features |
