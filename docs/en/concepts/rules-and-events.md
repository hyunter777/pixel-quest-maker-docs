# Rules and events

Every gameplay change in `PixelQuest.Core` executes through pure static rule methods that use `QuestRandom` for deterministic randomness and emit structured outcome or event lists for presentation views.

## Prerequisites

- Overview of [Definitions and state](definitions-and-state.md).

## Entry point and rule classes

**Core namespaces:** `PixelQuest.Core` (`Rules.cs`, `Battle.cs`, `QuestRandom.cs`)

| Class | Primary Methods | Outcome / Event Type |
|---|---|---|
| `GameFactory` | `NewGame(db, seed)` | Returns initialized `GameState` |
| `PartyRules` | `ExpToNext`, `BaseStatsOf`, `StatsOf`, `SkillsOf`, `GainExp`, `Equip`, `CanEquip`, `Unequip`, `UseItemInField`, `FieldSkillsOf`, `UseSkillInField`, `HealAll`, `ClampVitals` | `EquipResult`, `List<LevelUp>` |
| `ShopRules` | `Buy(db, s, shopId, itemId, count)`, `Sell(db, s, itemId, count)` | `ShopResult` |
| `QuestRules` | `Accept`, `IsUnlocked`, `OnEnemyDefeated`, `Refresh`, `OnTalkedTo`, `TurnIn` | `QuestReward` |
| `StoryRules` | `Check`, `CheckAll`, `IsGameCleared`, `ApplyAll`, `SetFlag`, `DialogueFor` | `EffectOutcome`, `DialogueSession` |
| `WorldRules` | `CellAt`, `IsWalkable`, `Step`, `NpcAhead`, `Interact`, `EnterEvent`, `NpcPresent`, `WanderNpc`, `Teleport`, `WarpArrive`, `TravelDestinations`, `Travel`, `RegionLayout`, `UseReturnItem` | `MoveResult` (`MoveOutcome`: `Moved`, `Blocked`, `Turned`, `Warped`, `Encounter`, `Event`, `Trap`), `InteractResult` (`InteractKind`: `Nothing`, `Npc`, `Chest`, `ChestEmpty`, `Event`, `Mimic`, `GateOpened`, `GateLocked`) |
| `BattleRules` | `Start`, `CanUse`, `PredictOrder`, `ResolveRound`, `Finish` | `BattleState`, `List<BattleEvent>`, `BattleRewards` |
| `DatabaseValidator` | `Validate(GameDatabase db)` | `List<Problem>` (`ProblemSeverity.Error`, `Warning`) |

## Workflow

1. Pass `(db, state, ...)` into the appropriate rule method; when a rule fails (such as `EquipResult.NotAllowed` or `ShopResult.NotEnoughGold`), the rule leaves `GameState` unchanged.
2. Read the returned outcome (`MoveResult.Outcome`, `InteractResult.Kind`, `EffectOutcome.OpenShopId`, `EffectOutcome.StartEncounterId`, `EffectOutcome.Cues`, or `List<BattleEvent>`) in `QuestDirector`.
3. Pass `QuestRandom` state back into `GameState.RngState` (handled automatically by `WorldRules.Step` and `BattleRules.Finish`) so saved games resume the exact RNG sequence.
4. Play visual and audio feedback in `Views/` strictly from the emitted events without duplicating rule math inside UI scripts.

## Figure

![Diagram of pure rule call returning MoveResult, EffectOutcome, and BattleEvent.](../../assets/rules-events.png)

Diagram of pure rule call returning `MoveResult`, `EffectOutcome`, and `BattleEvent`.

## Check your result

Run the 65 EditMode tests under `Assets/PixelQuest/Tests/EditMode/` in `Window > General > Test Runner` to verify rule determinism, invariant checks, save serialization, and Studio operations.

## Related pages

- [Architecture](architecture.md)
- [Definitions and state](definitions-and-state.md)
- [Turn order](../battle/turn-order.md)
- [Validate](../playtesting/validate.md)
