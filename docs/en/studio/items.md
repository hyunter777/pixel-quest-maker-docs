# Items

Author consumables, battle items, weapons, armor, accessories, and key items on the `Items` tab of Quest Studio; the detail form adapts automatically to show `Equipment` and `Special Effects` or `Use` fields based on `Kind`.

## Prerequisites

- `QuestDatabaseAsset` open in `Tools/Pixel Quest RPG Maker/Quest Studio`.
- Optional `JobDef.EquipTags` if restricting equipment to specific jobs.

## Entry point and reference fields

**Studio path:** `Tools/Pixel Quest RPG Maker/Quest Studio` -> `PARTY & COMBAT` -> `Items`  
**Asset menu:** `Assets > Create > Pixel Quest RPG Maker > Item` (`ItemAsset`, stored in `Assets/PixelQuest/Content/Items/`)

| Card / Field | Type | Purpose |
|---|---|---|
| `Icon` | `Sprite` | Optional menu icon shown in inventories, shops, and drop lists |
| `Kind` | `ItemKind` | `Consumable`, `Weapon`, `Armor`, `Accessory`, or `Key` |
| `Id`, `Name`, `Description` | `string` | Unique snake_case ID, display name, and menu description |
| `Price`, `Sell` (`SellPrice`) | `int` | Shop buy price (`0` = not for sale) and sell gold (`0` = no sale) |
| `Equipment` (`HP`, `MP`, `ATK`, `DEF`, `MAG`, `SPD`, `Equip Tag`) | `StatBlock`, `string` | Shown for `Weapon`, `Armor`, `Accessory`; `Equip Tag` matches `JobDef.EquipTags` (`(anyone)` if empty) and the card lists who can wear it |
| `Special Effects` | See the table below | Shown for `Weapon`, `Armor`, `Accessory`: element, resistances, immunities, regen, and bonuses |
| `Use` (`Heal HP`, `Heal MP`, `Revive %`, `Damage`, `Target`, `Usable In Field`, `Element`, `Escape Battle`, `Return Home`, `Ward Steps`, `Cures`) | `int`, `TargetKind`, `bool`, `Element`, `List<StatusKind>` | Shown for `Consumable`; see the table below |
| `Found At` | Read-only summary | Lists shops selling this item, chest locations `(x,y)`, and enemy drop rates |

| `Use` field | Behavior |
|---|---|
| `Heal HP`, `Heal MP` | HP / MP restored (capped at max) |
| `Revive %` (`RevivePercent`) | Revives a knocked-out ally with this percent of max HP; a revive item only targets knocked-out allies |
| `Damage` (`Power`) | Flat damage when thrown at enemies (`OneEnemy` / `AllEnemies`); it never misses and never deals a critical hit |
| `Element` | The element of a thrown item's damage (a bomb); weak foes take more |
| `Escape Battle` (`EscapeBattle`) | Ends any battle the party is allowed to flee, without a roll (a smoke ball); in a battle that allows no fleeing the item is kept |
| `Return Home` (`ReturnHome`) | Used in the field: moves the party to the map's return point (see [Gimmicks and travel](../world/gimmicks-and-travel.md#return-point-and-the-return-stone)) |
| `Ward Steps` (`WardSteps`) | Used in the field: no random battles for this many steps (`0` = not a ward) |
| `Cures` | Statuses removed from the target |
| `Custom action` (`CustomKey`, `CustomValue`, `CustomAmount`) | Your own code, run after the effects above (see [Custom skills, damage and menu rows](../extending/skills-damage-menu.md)) |

| `Special Effects` field | `ItemDef` member | Behavior |
|---|---|---|
| `Attack Element` (weapons) | `Element` | Plain attacks with this weapon deal this element |
| `Regen %` | `RegenPercent` (`0`..`50`) | Percent of max HP restored at the end of every round |
| `Crit +%` | `CritBonus` | Added to the critical hit chance |
| `Evade +%` | `EvadeBonus` | Chance to dodge plain attacks and physical skills |
| `Flee +%` | `FleeBonus` | Added to the party's flee chance |
| Element resistances (`+ Resistance`) | `Resists` (`ElementRate`) | Damage taken from an element in percent: `50` halves it, `0` blocks it, below `0` heals; several worn pieces multiply |
| `Immune to` | `Immune` | Statuses that never land on the wearer |
| `On hit (plain attacks)` (weapons) | `OnHit` (`StatusApply`) | Statuses tried on the target of each plain attack that lands |

## Sample battle items and accessories

| Item | Effect |
|---|---|
| `fire_bomb`, `frost_bomb`, `thunder_bomb` | 60 `Fire` / `Ice` / `Thunder` damage to one foe (40 G) |
| `smoke_ball` | Sure escape from a battle that allows fleeing (30 G) |
| `return_stone` | Out of a dungeon or field to its town (60 G) |
| `quiet_incense` | Encounter ward, 100 steps (60 G) |
| `lucky_charm`, `silver_ring`, `silver_brooch` | Stat accessories |
| `ember_charm`, `frost_charm`, `storm_charm` | Take half `Fire` / `Ice` / `Thunder` damage |
| `clarity_amulet` | Immune to `Sleep` and `Silence` |
| `vital_bangle` | Regen 5% of max HP each round |
| `hawk_eye` | Crit +10% |
| `feather_anklet` | Evade +10%, Flee +20% |
| `tyrant_heart` | Immune to `Poison`, Regen 5%, Crit +15% (the superboss's prize) |

## Workflow

1. Open `Items` and click `+ New` (or select an existing `ItemAsset`).
2. Select `Kind` (`Consumable`, `Weapon`, `Armor`, `Accessory`, or `Key`).
3. Set `Id`, `Name`, `Description`, `Price`, and `Sell`.
4. For equipment, enter stat bonuses, select an `Equip Tag`, and fill `Special Effects`; the card displays which jobs wear it.
5. For consumables, set `Heal HP`, `Heal MP`, `Revive %`, `Damage`, `Target`, `Usable In Field`, `Element`, `Escape Battle`, `Return Home`, `Ward Steps`, and `Cures` toggles.

## Encounter wards

A ward item stops random battles for `Ward Steps` steps; bosses, events, and chest battles still fight. A new ward replaces the running one only when it lasts longer; otherwise it is not used up. When it ends, the toast `The ward has worn off.` appears. Wards work only from the field `Items` menu, not in battle. Sample: `Quiet Incense` (60 G, 100 steps), sold in both shops.

## Figure

![Quest Studio Items tab showing Equipment stat bonus, Equip Tag, and Found At.](../../assets/studio-items.png)

Quest Studio `Items` tab showing `Equipment` stat bonus, `Equip Tag`, and `Found At`.

## Check your result

Verify `Found At` lists the expected shops, chests, or drops, and run `Validate` to ensure items sold in a shop have `Price > 0` (items with `Price = 0` in a shop produce a `Warning`).

## Related pages

- [Jobs](jobs.md)
- [Shops](shops.md)
- [Chests and events](../world/chests-and-events.md)
