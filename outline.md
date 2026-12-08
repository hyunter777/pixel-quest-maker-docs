# Pixel Quest RPG Maker — documentation outline

English is the only published language for the first release. The source is arranged under `docs/en/`; additional locale folders can be enabled without changing the chapter model. This outline is completed before page authoring.

## Page contract

Every guide states its purpose, prerequisites, relevant Unity menu (`Tools/Pixel Quest RPG Maker/...`) or code entry point, a field or API table verified against source code, a practical workflow, validation checks, related pages and a figure slot. Screenshots use descriptive filenames, screen-specific captions and the asset manifest in `screenshots-needed.md`.

## 1. Introduction

| Page | Sections and coverage | Figure |
|---|---|---|
| `index.md` — Welcome | Product purpose; core authoring loop; `Tools/Pixel Quest RPG Maker/Quest Studio`; `QuestDatabaseAsset`, `RulesDef`, `GameState`; documentation paths | `game-overview` |
| `introduction/features.md` — Feature overview | Turn-based party battle (`BattleRules`, 4 heroes vs 4 enemies, elements, foe scripts, burst gauge); tile exploration (`WorldRules`); dialogue and quests (`StoryRules`, `QuestRules`); Quest Studio 12 pages; `PlayTestLauncher`; `tools/Balance`; CC0 audio | `feature-map` |
| `introduction/requirements.md` — Requirements | Unity `6000.0.47f1`; URP 2D (`com.unity.render-pipelines.universal` `17.0.4`); 2D feature (`com.unity.feature.2d` `2.0.1`); Input System (`com.unity.inputsystem` `1.14.0`); Unity Test Framework (`1.5.1`); `.NET 8` SDK for `tools/Balance` and `tools/CoreTests` | `project-requirements` |

## 2. Getting started

| Page | Sections and coverage | Figure |
|---|---|---|
| `getting-started/installation.md` — Installation | Package files under `Assets/PixelQuest/`; `ArtImportRules` (`FilterMode.Point`, `32` PPU, `Uncompressed`); `Tools/Pixel Quest RPG Maker/Rebuild Art Set`; `Tools/Pixel Quest RPG Maker/Rebuild Scene`; `Assets/PixelQuest/Scenes/Quest.unity` | `package-manager` |
| `getting-started/sample-game.md` — Sample game | 7 maps (`brookvale`, `old_mine`, `whisperwood`, `sandmere`, `dune_sea`, `frost_cavern`, `hollow_ruins`); 6 boss fights (`boss_ogre_chief`, `thornback_troll_fight`, `dune_wyrm_fight`, `frost_warden_fight`, `hollow_king_fight`, `ember_tyrant_fight`); 4 heroes, 4 jobs, 73 skills, 55 items, 28 enemies, 38 encounters, 17 quests, 103 dialogues, 20 NPCs, 2 shops; story joins; `Tools/Pixel Quest RPG Maker/Rebuild Sample Content` | `sample-game` |
| `getting-started/five-minute-tour.md` — Five-minute tour | Open `Tools/Pixel Quest RPG Maker/Quest Studio`; inspect `Heroes`, `Maps`, and `Rules`; click `▶ Play Test`; title menu (`New Game`, `Continue`, `Load`, `Options`, `Quit`); movement (`WASD` / Arrows, `WalkStepSeconds = 8f / 60f`), confirm (`Z` / `Enter` / `Space`), cancel/menu (`X` / `Escape`) | `five-minute-tour` |
| `getting-started/first-quest.md` — First quest in ten minutes | Create enemy with `+ New Enemy` (`NewEnemyWizard`) and skill with `+ New Skill` (`NewSkillWizard`); add `QuestDef` (`Goal = DefeatEnemies`, `TargetId`, `Count`, `RewardGold`, `RewardExp`, `RewardItemId`); connect `DialogueDef` (`AcceptQuest`, `TurnInQuest`, `QuestStatusIs`) on `NpcDef.Dialogues`; run `Validate` and `▶ Battle Test` | `first-quest-wizard` |

## 3. Core concepts

| Page | Sections and coverage | Figure |
|---|---|---|
| `concepts/architecture.md` — Architecture | Assembly split (`PixelQuest.Core` with no engine references, `PixelQuest.Data`, `PixelQuest.Presentation`, `PixelQuest.Data.Editor`, `PixelQuest.Editor`); dependency chain (`Core <- Data <- Presentation <- Data.Editor <- Editor`); `QuestDirector` and `ViewContracts` (`WorldView`, `BattleView`, `DialogueView`, `MenuView`, `HudView`, `TitleView`, `TransitionView`) | `architecture` |
| `concepts/definitions-and-state.md` — Definitions and state | Read-only `GameDatabase` built by `QuestDatabaseAsset.BuildDatabase()` via `DefCopy`; dynamic `GameState` (`Party`, `Inventory`, `Gold`, `MapId`, `X`, `Y`, `Facing`, `Quests`, `Flags`, `RngState`, `RespawnMap`); `Ordinal` id lookup; live reload via `QuestDatabaseAsset.Changed` | `definitions-state` |
| `concepts/rules-and-events.md` — Rules and events | Pure static rules (`GameFactory`, `PartyRules`, `ShopRules`, `QuestRules`, `StoryRules`, `WorldRules`, `BattleRules`); deterministic `QuestRandom`; rule outcomes and events (`MoveResult`, `InteractResult`, `EffectOutcome`, `BattleEvent`, `LevelUp`) | `rules-events` |

## 4. Quest Studio

| Page | Sections and coverage | Figure |
|---|---|---|
| `studio/index.md` — Quest Studio overview | `Tools/Pixel Quest RPG Maker/Quest Studio` (`QuestStudioWindow`); topbar (`QuestDatabaseAsset` picker, `Validate`, `+ New Enemy`, `+ New Skill`, `▶ Battle Test`, `▶ Play Test`, status badge); 4 sidebar groups (`PARTY & COMBAT`, `WORLD`, `ADVENTURE`, `SYSTEM`); search (`ToolbarSearchField`), `+ New`, `Remove`, `Ping`, `Duplicate`, Undo/Redo, `PROBLEMS` panel | `studio-overview` |
| `studio/heroes.md` — Heroes | `Heroes` tab (`HeroAsset`, `HeroDef`); `Def.Id`, `Def.Name`, `Def.JobId`, `Def.ClassName`, `Def.BaseStats`, `Def.Growth` (`StatBlock`: `MaxHp`, `MaxMp`, `Atk`, `Def`, `Mag`, `Spd`), `Def.Skills` (`SkillLearn`: `SkillId`, `Level`), `Def.StartWeapon`, `Def.StartArmor`, `Def.StartAccessory`, `Sprite`, `SpriteFacesLeft`; `Burst Move` (`BurstSkillId`) | `studio-heroes` |
| `studio/jobs.md` — Jobs | `Jobs` tab (`JobDef` inline in `QuestDatabaseAsset.Jobs`); `Id`, `Name`, `Description`, `StatBonus` (`StatBlock`), `Skills` (`SkillLearn`), `EquipTags`; matching `HeroDef.JobId` and `ItemDef.EquipTag`; job equipment rules | `studio-jobs` |
| `studio/enemies.md` — Enemies | `Enemies` tab (`EnemyAsset`, `EnemyDef`); `Battle Look` pose strip (`Idle`, `Breath`, `Advance`, `Attack`, `Cast`, `Hurt`, `<id>_battle.png`), `▶ Battle Test`, `Id`, `Name`, `IsBoss`, `Stats`, `Exp`, `Gold`, `SkillIds`, `SkillChancePercent`, `Drops` (`DropDef`: `ItemId`, `ChancePercent`), `Immune` (`StatusKind`), `Sprite`, `SpriteFacesLeft`, `BattleScale`, `Used In`; `Elements and Evasion` (`Elements`, `Evade`, `EscapePercent`), `Battle Script` (`Actions`), `Boss Phases` (`Phases`) | `studio-enemies` |
| `studio/skills.md` — Skills | `Skills` tab (`SkillAsset`, `SkillDef`); `Battle Effect` preview (`VfxKey`, `BattleVfx.DefaultFor`, `Assets/PixelQuest/Art/Vfx/*.png`); `Id`, `Name`, `Description`, `Kind` (`SkillKind`: `Physical`, `Magic`, `Heal`, `Support`, `Revive`), `Target` (`TargetKind`), `MpCost`, `Power`, `Statuses` (`StatusApply`), `Cures` (`StatusKind`), `Icon`, `Used By`; `Element`, `Charge` | `studio-skills` |
| `studio/items.md` — Items | `Items` tab (`ItemAsset`, `ItemDef`); `Icon`, `Kind` (`ItemKind`: `Consumable`, `Weapon`, `Armor`, `Accessory`, `Key`), `Id`, `Name`, `Description`, `Price`, `SellPrice`; equipment (`Bonus`, `EquipTag`); consumable (`HealHp`, `HealMp`, `RevivePercent`, `Power`, `Target`, `UsableInField`, `Cures`); `Found At`; `Special Effects` (`Element`, `Resists`, `Immune`, `RegenPercent`, `OnHit`, `CritBonus`, `EvadeBonus`, `FleeBonus`); `EscapeBattle`, `ReturnHome`, `WardSteps` | `studio-items` |
| `studio/maps.md` — Maps | `Maps` tab (`MapEntry`, `MapDef`); `Id`, `Name`, `Kind` (`MapKind`: `Town`, `Field`, `Dungeon`), `Look` (`MapLook`), `Music`, `Width` × `Height` (`Resize`), `StepsMin`, `StepsMax`, `EncountersOnGrassOnly`, `Encounters`; map tools (`Paint`, `Rect`, `Pick`, `Select`, `Place`), layers (`Npcs`, `Warps`, `Chests`, `Events`), `Zoom`, palette, placement inspector, `Play Test Here`; `Gate`, `Trap`, `Gimmicks` layer, `Return and Travel`, `Wander`, `OnEnter` | `studio-maps` |
| `studio/npcs.md` — NPCs | `NPCs` tab (`NpcEntry`, `NpcDef`); `Id`, `Name`, `Sprite` (`Field sprite`), `Placed on`; `What they say` rule list (`NpcDialogueRule`: `DialogueId`, `Conditions`, rule priority order); `Dialogue portrait` | `studio-npcs` |
| `studio/dialogues.md` — Dialogues | `Dialogues` tab (`DialogueDef`, `DialogueNode`, `DialogueChoice`); `Id`, `Used by`; page cards (`Speaker`, `Text`, `Next`, `Choices` with `Shown when` and `On pick`, `When shown` effects); live `Preview` outline (`StudioContentUtility.DialogueOutline`); event cue commands | `studio-dialogues` |
| `studio/shops.md` — Shops | `Shops` tab (`ShopDef`); `Id`, `Name`, `Goods` (`ItemIds` list, price lookup, reorder buttons); opening via `DialogueEffect` with `EffectKind.OpenShop` | `studio-shops` |
| `studio/encounters.md` — Encounters | `Encounters` tab (`EncounterDef`); `Lineup` stage preview (`BattleLayout.EnemyFeet`), `▶ Battle Test`, `Id`, `Name`, `EnemyIds` (1-4 foes), `CanFlee` (locked when boss present), `WinFlag`, `Backdrop`, `Used In` | `studio-encounters` |
| `studio/quests.md` — Quests | `Quests` tab (`QuestDef`); `Id`, `Name`, `Description`, `Goal` (`QuestGoal`: `DefeatEnemies`, `CollectItems`, `TalkTo`), `TargetId`, `Count`, `RewardGold`, `RewardExp`, `RewardItemId`, `TakeItemsOnTurnIn`; `Quest Chain` (`RequiresQuestId`) | `studio-quests` |
| `studio/rules.md` — Rules | `Rules` tab (`RulesDef` on `QuestDatabaseAsset.Rules`); `Starting Setup` (`StartGold`, `StartParty`, `StartItems`, `StartMap`, `StartX`, `StartY`), `Progression` (`MaxPartySize`, `MaxLevel`, `ExpBase`, `ExpStep`, `MaxItemStack`), `Battle Tuning` (`FleeChancePercent`, `CritChancePercent`, `DefendDamagePercent`, `DamageVariancePercent`), `EndFlag`; `ExpCurve`; `Battle Depth` (`DefendMpPercent`, `PreemptivePercent`, `AmbushPercent`, `BurstPerAction`, `BurstPerHurt`) | `studio-rules` |

## 5. World building

| Page | Sections and coverage | Figure |
|---|---|---|
| `world/maps-and-looks.md` — Map layout and looks | `MapDef.Rows` cell legend (`.` ground, `,` path, `"` tall grass, `#` wall/tree, `~` water, `a`..`z` prop including `c` chest, `h` house, `s` stall); `MapKind` vs `MapLook` (`Village`, `Dungeon`, `Forest`, `Desert`, `Ice`, `Ruins`); `StudioMapUtility.ResizeMap`; `WorldRules.CellAt` | `world-map-looks` |
| `world/warps-and-doors.md` — Warps and locked doors | `WarpDef` (`X`, `Y`, `ToMap`, `ToX`, `ToY`, `ToFacing`); conditional warps (`Conditions`, `LockedDialogueId`); town respawn tracking (`GameState.RespawnMap`, `RespawnX`, `RespawnY`); walkable destination checks | `world-warps` |
| `world/chests-and-events.md` — Chests and events | `ChestDef` (`X`, `Y`, `ItemId`, `Count`, `Gold`, `"chest:<mapId>:<x>,<y>"` flag); `MapEventDef` (`Id`, `X`, `Y`, `OnTouch`, `Once`, `Conditions`, `DialogueId`, `"event:<mapId>:<Id>"` flag); `NpcPlacement` (`ShowFlag`, `HideFlag`); `WorldRules.Step` and `WorldRules.Interact` | `world-chests-events` |
| `world/gimmicks-and-travel.md` — Gimmicks and travel | `GateDef` (`GateKind`: `Switch`, `Key`, `Secret`), levers (`u`), `TrapDef` (`DamagePercent`, `Hidden`, `EncounterId`), mimic chests (`ChestDef.EncounterId`), camp fires (`v`, `OpenSave`), waystones (`y`, `FastTravel`, `MapDef.TravelPoint`, `WorldRules.RegionLayout`), return point (`MapDef.ReturnMap`, `ItemDef.ReturnHome`) | `world-gimmicks-travel` |
| `world/encounter-tables.md` — Encounter tables | `MapDef.Encounters` (`EncounterEntry`: `EncounterId`, `Weight`), `StepsMin`, `StepsMax`, `EncountersOnGrassOnly`; `WorldRules.DrawSteps` and step countdown; `SampleContent.RegionEncounters` (`forest`, `mine`, `desert`, `snow`, `ruins`) | `world-encounters` |

## 6. Story and quests

| Page | Sections and coverage | Figure |
|---|---|---|
| `story/dialogues.md` — Dialogue pages | `DialogueDef` and `DialogueNode` graph (`Id`, `Speaker`, `"player"`, `Text`, `Next`, `Choices`); `StoryRules.DialogueFor` and `DialogueSession`; `DialogueChoice` branching | `story-dialogue-flow` |
| `story/conditions-and-effects.md` — Conditions and effects | `ConditionKind` (9 kinds including the number variable checks); `EffectKind` (26 kinds including event cues, `OpenSave`, `FastTravel`, and number variables); `EffectOutcome` | `story-conditions-effects` |
| `story/quests.md` — Quest types | `QuestDef` and `QuestProgress`; `QuestGoal` (`DefeatEnemies`, `CollectItems`, `TalkTo`); `QuestStatus` (`NotStarted`, `Active`, `ReadyToTurnIn`, `Completed`); `QuestRules` (`Accept`, `OnEnemiesDefeated`, `OnTalkedTo`, `StatusOf`, `CanTurnIn`, `TurnIn`); `TakeItemsOnTurnIn` | `story-quests` |
| `story/flags-and-ending.md` — Story flags and ending | `GameState.Flags` (ordinal sorted list); chest, event, and `WinFlag` flags; `RulesDef.EndFlag` and `StoryRules.IsGameCleared`; `EndingView` and post-victory warp | `story-flags-ending` |

## 7. Battle

| Page | Sections and coverage | Figure |
|---|---|---|
| `battle/turn-order.md` — Turn order | Round-based party battle (`BattleRules.Start`, `BattleRules.ResolveRound`); `CommandKind` (`Attack`, `Skill`, `Item`, `Defend`, `Flee`, `Burst`); turn order strip; preemptive strikes and ambushes; burst gauge; auto battle; speed ordering (`StatBlock.Spd` with `QuestRandom`); `BattleOutcome` (`Ongoing`, `Victory`, `Defeat`, `Fled`) and wipe respawn (`RespawnMap`) | `battle-turn-order` |
| `battle/skills-and-statuses.md` — Skills and status effects | `SkillKind` (`Physical`, `Magic`, `Heal`, `Support`, `Revive`); `TargetKind` (`OneEnemy`, `AllEnemies`, `OneAlly`, `AllAllies`, `Self`); `StatusKind` (`Poison`, `Sleep`, `Silence`, `Weaken`, `Fortify`, `Regen`, `Blind`, `Stun`, `Haste`, `Slow`); `StatusApply` (`ChancePercent`, `Rounds`), `EnemyDef.Immune`, refresh rule, end-of-battle clear | `battle-statuses` |
| `battle/elements-and-scripts.md` — Elements and foe scripts | `Element` and `ElementRate` (weak, resist, null, absorb), seen weak points (`BattleRules.RateFlag`), evasion and `Blind`, `EnemyActionRule` (`AiCondition`, `AiTarget`), `EnemyPhase`, `SkillDef.Charge`, `EnemyDef.EscapePercent` | `battle-elements-scripts` |
| `battle/bosses-and-fixed-battles.md` — Bosses and fixed battles | `EnemyDef.IsBoss` (large display, `BattleView.BossIntro`, flee lock); `EncounterDef.WinFlag` and `CanFlee`; NPC boss setup (`HideFlag` + `StartBattle`); `BattleRules.DefaultAI` and `IBattleAI` | `battle-boss` |
| `battle/balance-tool.md` — Balance tool | `tools/Balance` `.NET 8` CLI (`dotnet run -c Release --project tools/Balance -- <command> [flags]`); commands (`encounters`, `route`, `curve`, `replay`, `ladder`); flags (`--games`, `--seed`, `--out`, `--party`, `--inn-before-boss`, `--encounter`, `--level`); `PartyPolicy`; `ladder` verdicts and `tools/Balance/out/` reports | `battle-balance-tool` |

## 8. Playtesting

| Page | Sections and coverage | Figure |
|---|---|---|
| `playtesting/play-test.md` — Play Test | `▶ Play Test` (`PlayTestLauncher.LaunchFull`) and `▶ Battle Test` (`LaunchBattleEnemy`, `LaunchBattleEncounter`); `PlayTestRequest` (`PlayTestMode`: `Full`, `Battle`, `Here`), `EditorPrefs` keys, `SaveService.PlayTestSlot` (`playtest.json`), scene restore on exit, live `QuestDatabaseAsset.Changed` reload | `playtest-full` |
| `playtesting/play-test-here.md` — Play Test Here | Right-click walkable cell on `Maps` tab (`PlayTestHere`); `PlayTestSetup` (`StoryPoints`, `PartyLevel`, `FullParty`, `BestGear`, `NoEncounters`, `Flags`, `Items`, `CompletedQuests`, `ActiveQuests`); `PlayTestLauncher.LaunchHere` | `playtest-here` |
| `playtesting/validate.md` — Validate | Studio `Validate` button and `PROBLEMS` panel; `DatabaseValidator.Validate(GameDatabase)` and `QuestDatabaseAsset.Validate()`; `ProblemSeverity` (`Error`, `Warning`); `SelectProblemTarget` navigation; Play Test error gate | `playtest-validate` |

## 9. Saves and options

| Page | Sections and coverage | Figure |
|---|---|---|
| `saves/save-slots.md` — Save slots | 3 player slots (`slot1`, `slot2`, `slot3`), `auto`, and `playtest` under `Application.persistentDataPath/PixelQuest/*.json`; `SaveService` and `SaveCodec` (`Format = "pixelquest-save"`, `Version = 1`, `SaveSummary`, `LoadError`); `SaveFile.WriteAtomic`; `GameInvariants.Check`; `F5` / `F9` quick save and load | `saves-slots` |
| `saves/options.md` — Options and controls | Title and field `Options` menus (`QuestDirector.Menus.cs`, `QuestDirector.Title.cs`); `GameSettings` (`persistentDataPath/PixelQuest/settings.json`); 9 entries (`Music Volume`, `Sound Volume`, `Text Speed`, `Battle Speed`, `Always Run`, `Screen Shake`, `Fullscreen`, `Controls`, `Reset Defaults`); `QuestInput` (`InputDeviceKind.Keyboard`, `Gamepad`, `RebindableKeys`, swap rebind, fixed key guard) | `saves-options` |

## 10. Art and audio

| Page | Sections and coverage | Figure |
|---|---|---|
| `art-audio/replacing-sprites.md` — Replacing sprites | `ArtImportRules` (`Assets/PixelQuest/Art/`, `FilterMode.Point`, `32` PPU, `Uncompressed`, `SpriteMeshType.FullRect`, `BottomCenter` for `Units/` and `Props/`); walk sheets (`Art/Field/<id>_walk.png`, 4x5); battle sheets (`Art/Battle/<id>_battle.png`, 7 poses); `Art/Units/*.png`; `Art/Vfx/*.png`; `Tools/Pixel Quest RPG Maker/Rebuild Art Set` | `art-sprites` |
| `art-audio/tilesets-per-look.md` — Tilesets per look | `QuestArtSet` and `QuestArtSet.LookArt` for 6 `MapLook` themes (`Village`, `Dungeon`, `Forest`, `Desert`, `Ice`, `Ruins`); outdoor and indoor fields (`Ground`, `PathBlob`, `PavingBlob`, `BrushBlob`, `WaterFrames`, `CliffBlob`, `Floor`, `WallBlob`, `WaterBlobFrames`, `OverlayBlob`, `OverlayLetter`); 47-tile blob sheets and 16-tile building sheets; `Props` mappings; `QuestSceneBuilder.BuildArtSet` | `art-tilesets` |
| `art-audio/music-and-sounds.md` — Music and sounds | `QuestAudio` (`MusicVolume`, `SoundVolume`, `QuestAudio.Sfx`, `QuestAudio.Jingle`, `MusicOverride`, 40 ms cooldown); `Assets/PixelQuest/Audio/Bgm/` (13 tracks) and `Audio/Sfx/` (40 clips); `MapEntry.Music` vs `(from look)`; CC0 1.0 (SubspaceAudio, Kaino Audio Library) (`Assets/PixelQuest/Audio/SOURCES.md`, `Assets/PixelQuest/Third-Party Notices.txt`) | `art-audio` |

## 11. Reference

| Page | Sections and coverage | Figure |
|---|---|---|
| `reference/menus.md` — Menu reference | Unity menus under `Tools/Pixel Quest RPG Maker/` (`Quest Studio`, `Rebuild Sample Content`, `Rebuild Art Set`, `Rebuild Scene`) and CreateAssetMenu entries (`Pixel Quest RPG Maker/Quest Database`, `Hero`, `Enemy`, `Skill`, `Item`, `Art Set`); runtime title, field, shop, and battle menus | `ref-menus` |
| `reference/effects-and-conditions.md` — Effect and condition reference | Tables for `ConditionKind` (9), `EffectKind` (26), `StatusKind` (10), `Element` (6), `AiCondition`, `AiTarget`, `GateKind`, `Emote`, `SkillKind` (5), `ItemKind` (5), `TargetKind` (5), `QuestGoal` (3), `Stat` (6) with fields (`Arg`, `Amount`, `Status`, `X`, `Y`, `Facing`) | `ref-effects` |
| `reference/faq.md` — FAQ | Single-player scope and turn-based design; Code vs Data separation; sample vs project-owned assets; CC0 audio rules; headless verification (`tools/CoreTests`, `tools/Balance`) | `ref-faq` |
| `reference/troubleshooting.md` — Troubleshooting | `DatabaseValidator` and `QuestDatabaseAsset.Validate()` errors; missing `Quest.unity` or `QuestArtSet`; unwalkable warp/start cells; save `LoadError` cases (`Corrupt`, `WrongFormat`, `NewerVersion`, `MissingContent`); sprite import checks | `ref-troubleshooting` |
| `reference/changelog.md` — Changelog | Release notes (`1.0.0`: 4-hero party, 4 jobs, 10 statuses, elements, foe scripts, 7 maps, dungeon gimmicks, 6 bosses, 17 quests, Quest Studio 12 tabs, Play Test / Play Test Here, 3 save slots plus auto, options & controls, CC0 audio) | `ref-changelog` |

## Delivery checks

- Strict MkDocs build (`mkdocs build --strict`) with zero warnings and valid local links.
- Content checks (`scripts/check_content.py`) verifying zero forbidden phrases, zero leaked local paths, zero broken links/anchors, complete page coverage from `outline.md`, and asset checks against `screenshots-needed.md`.
- All menu paths, field names, and API symbols match `Assets/PixelQuest/**` and `tools/Balance/**`.
