# Play Test Here

Start Play Mode on any walkable cell of any map with preset story flags, party level, full party toggle, best gear toggle, encounter suppression, and non-destructive memory saves.

## Prerequisites

- `QuestDatabaseAsset` open on the `Maps` tab in `Tools/Pixel Quest RPG Maker/Quest Studio`.
- Zero `ProblemSeverity.Error` validation issues in the database.

## Entry point and setup options

**Studio path:** `Tools/Pixel Quest RPG Maker/Quest Studio` -> `WORLD` -> `Maps` -> right-click any walkable cell -> `Play Test Here`  
**Code API:** `PlayTestSetup`, `PlayTestSetup.StoryPoints`, `PlayTestLauncher.LaunchHere`

| Field / Preset | Type | Effect |
|---|---|---|
| `Story point` | `PlayTestSetup.StoryPoints` | Selects preset flags, completed quests, items, and base level: `Start` (Lv 0/1), `After Old Mine` (Lv 4), `After Thornback Troll` (Lv 6), `After Dune Wyrm` (Lv 9), `After Frost Warden` (Lv 10), `Before Hollow King` (Lv 13) |
| `Party level (0 = story)` | `int` (`0`..`99`) | Overrides the preset level when `> 0` via `PartyRules.GainExp` and `HealAll` |
| `Full party` | `bool` | Joins all remaining heroes in `db.Heroes` up to `Rules.MaxPartySize` |
| `Best gear` | `bool` | Equips each hero with the highest-`Price` wearable `Weapon` and `Armor` (`PartyRules.CanEquip`) |
| `No random battles` | `bool` | Suppresses random encounters (`StepsToEncounter = int.MaxValue` and cleared map encounter pools) |
| Memory save | Internal (`playTestMemorySave`) | In-game `Save` menu and `QuestDirector.SaveNow()` / `LoadNow()` store JSON in memory without touching disk save slots |

## Workflow

1. Open `Maps` in Quest Studio and select the target map.
2. Adjust `Story point`, `Party level (0 = story)`, `Full party`, `Best gear`, and `No random battles` in the `Play Test Here` card on the right (visible when no placement is selected).
3. Right-click any walkable cell (`.`, `,`, or `"`) free of visible NPCs and choose `Play Test Here`.
4. Test the area, boss fight, or dialogue immediately; exit Play Mode to restore your previous scene.

## Figure

![Quest Studio Maps right-click context menu and Play Test Here preset card.](../../assets/playtest-here.png)

Quest Studio `Maps` right-click context menu and `Play Test Here` preset card.

## Check your result

Confirm that right-clicking a blocked cell (`Wall`, `Water`, `Prop`, or visible NPC cell) displays an informative dialog rather than entering Play Mode on an invalid position.

## Related pages

- [Play Test](play-test.md)
- [Maps](../studio/maps.md)
- [Validate](validate.md)
