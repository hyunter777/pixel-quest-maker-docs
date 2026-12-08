# Definitions and state

Pixel Quest RPG Maker divides runtime data into read-only `GameDatabase` definitions and a single serializable `GameState` object that references definitions solely by string ID.

## Prerequisites

- Overview of [Architecture](architecture.md).

## Entry point and core data types

**Database builder:** `QuestDatabaseAsset.BuildDatabase()`  
**Factory entry:** `GameFactory.NewGame(GameDatabase db, uint seed)`

| Type | Ownership | Key Members |
|---|---|---|
| `QuestDatabaseAsset` | Unity `ScriptableObject` | `Rules`, `Heroes`, `Enemies`, `Skills`, `Items`, `Encounters`, `Quests`, `Jobs`, `Dialogues`, `Npcs`, `Shops`, `Maps`, `Changed` event |
| `GameDatabase` | Runtime read-only lookup | `Hero(id)`, `Enemy(id)`, `Skill(id)`, `Item(id)`, `Encounter(id)`, `Quest(id)`, `Dialogue(id)`, `Npc(id)`, `Shop(id)`, `Map(id)`, `Job(id)` (`Ordinal` comparison) |
| `DefCopy` | Deep-copy helper | Clones every definition (`Rules`, `Hero`, `Enemy`, `Skill`, `Item`, `Encounter`, `Quest`, `Job`, `Dialogue`, `Npc`, `Shop`, `Map`) so runtime never mutates assets |
| `GameState` | Saveable run state | `Party`, `Inventory`, `Gold`, `MapId`, `X`, `Y`, `Facing`, `StepsToEncounter`, `RespawnMap`, `RespawnX`, `RespawnY`, `Quests`, `Flags`, `Variables` (number variables), `WardSteps` (encounter ward), `RngState`, `BattlesWon`, `StepsTaken`, `PlayTimeSeconds` |
| `HeroState` | Per-hero dynamic state | `HeroId`, `Level`, `Exp`, `Hp`, `Mp`, `Weapon`, `Armor`, `Accessory` |
| `Inventory` | Stack list without slots | `Stacks` (`ItemStack` list capped by `RulesDef.MaxItemStack`), `Count`, `Add`, `Remove` |

## Workflow

1. Separate static assets (`HeroAsset`, `EnemyAsset`, `SkillAsset`, `ItemAsset`) and inline lists inside `QuestDatabaseAsset`.
2. Call `QuestDatabaseAsset.BuildDatabase()` to copy every non-null entry into a fresh `GameDatabase`.
3. Call `GameFactory.NewGame(db, seed)` to create a clean `GameState` initialized with `Rules.StartGold`, `Rules.StartParty`, `Rules.StartItems`, `Rules.StartMap`, `Rules.StartX`, `Rules.StartY`, and `RespawnMap`.
4. During Play Mode edits in Quest Studio, `QuestDatabaseAsset.NotifyChanged()` triggers `QuestDirector` to rebuild `GameDatabase` while preserving the active `GameState`.

## Figure

![Diagram showing QuestDatabaseAsset.BuildDatabase() feeding GameDatabase alongside GameState.](../../assets/definitions-state.png)

Diagram showing `QuestDatabaseAsset.BuildDatabase()` feeding `GameDatabase` alongside `GameState`.

## Check your result

Verify with `GameInvariants.Check(db, state)` (called automatically by `QuestDirector` and verified by `DataTests` / `PlayTestTests` in `Assets/PixelQuest/Tests/EditMode/`) that every ID stored inside `GameState` resolves in `GameDatabase` and all HP/MP/stack counts lie within valid bounds.

## Related pages

- [Architecture](architecture.md)
- [Rules and events](rules-and-events.md)
- [Save slots](../saves/save-slots.md)
