# Heroes

Author playable party members on the `Heroes` tab of Quest Studio, configuring their job, burst move, level-1 base stats, per-level growth, learned skills, starting equipment, and sprite orientation.

## Prerequisites

- `QuestDatabaseAsset` open in `Tools/Pixel Quest RPG Maker/Quest Studio`.
- Optional `JobDef` entries on the `Jobs` tab and `SkillAsset`/`ItemAsset` definitions.

## Entry point and reference fields

**Studio path:** `Tools/Pixel Quest RPG Maker/Quest Studio` -> `PARTY & COMBAT` -> `Heroes`  
**Asset menu:** `Assets > Create > Pixel Quest RPG Maker > Hero` (`HeroAsset`, stored in `Assets/PixelQuest/Content/Heroes/`)

| Field | Type | Purpose |
|---|---|---|
| `Sprite Preview` | Card + `Apply Pixel Import (32 PPU, Point, Bottom-Center)` | Previews `Sprite` and re-applies `32` PPU Point bottom-center import |
| `Identity` -> `Id` | `HeroDef.Id` | Unique snake_case hero identifier referenced by `RulesDef.StartParty` and `EffectKind.AddHero` |
| `Identity` -> `Name` | `HeroDef.Name` | Display name shown in menus and battle |
| `Identity` -> `Class Name` | `HeroDef.ClassName` | Fallback class text shown in menus when `JobId` is empty |
| `Identity` -> `Sprite` | `HeroAsset.Sprite` | Field/battle portrait sprite (`Art/Units/`), alongside `Art/Field/<id>_walk.png` and `Art/Battle/<id>_battle.png` |
| `Identity` -> `Sprite Faces Left` | `HeroAsset.SpriteFacesLeft` | On when the sprite art faces left so views flip it appropriately |
| `Identity` -> `Portrait` | `HeroAsset.Portrait` | Optional head-and-shoulders picture (with a thumbnail) for the status and equip windows and the dialogue box (28 x 28 fits the menu frame); when empty, the menus cut the head out of `Sprite` |
| `Job` | `HeroDef.JobId` picker | Assigns a `JobDef` (empty = no job: own skills only, wears any item); the card shows `Can equip:` with the job's `EquipTags` and the job's skills by level |
| `Stats` -> `At level 1` | `HeroDef.BaseStats` | Level-1 stats (`HP`, `MP`, `ATK`, `DEF`, `MAG`, `SPD`) without equipment |
| `Stats` -> `Gained every level` | `HeroDef.Growth` | Added once per level above Level 1. Below the two rows, a preview shows the stats at level 1, the middle level and `MaxLevel`, with the job's `StatBonus` and before equipment; it updates as you type |
| `Starting Equipment` | `HeroDef.StartWeapon`, `StartArmor`, `StartAccessory` | Item pickers equipped at new game start or `AddHero` join; each lists only items of that kind the hero's job can wear |
| `Extra Skills` | `HeroDef.Skills` (`List<SkillLearn>`) | Rows of `Lv` and skill, with `+ Skill` and `✕`; merged with the job's skills in `PartyRules.SkillsOf` (the sample heroes learn every skill through their job) |
| `Burst Move` (`Burst Skill`) | `HeroDef.BurstSkillId` picker | The skill used when the hero's burst gauge is full; `(no burst)` = none. It costs no MP and works while `Silence`d (see [Turn order](../battle/turn-order.md#burst-gauge)) |

## Workflow

1. Open `Heroes` in Quest Studio and click `+ New` (or select an existing hero such as `knight`, `mage`, `ranger`, or `cleric`).
2. Assign a `Job` from the dropdown; the card immediately displays which `EquipTags` the selected job wears.
3. Pick a `Burst Skill` in `Burst Move` (sample: `valiant_blade`, `arcane_nova`, `hundred_arrows`, `dawn_grace`).
4. Tune `At level 1` and `Gained every level` in `Stats`, and read the level preview under them.
5. Pick `Weapon`, `Armor`, and `Accessory` in `Starting Equipment`, and add any hero-only skills in `Extra Skills`.
6. Assign `Sprite` and `Portrait` in `Identity`, turn on `Sprite Faces Left` if needed, and click `Validate` to verify starting equipment slots and skill IDs.

## Figure

![Quest Studio Heroes tab with Knight selected, Job picker, and Stats.](../../assets/studio-heroes.png)

Quest Studio `Heroes` tab with Knight selected, `Job` picker, and `Stats`.

## Check your result

Verify `Validate` reports zero errors for `Hero <id>` (specifically valid `JobId`, valid `SkillId` entries, a known burst skill, matching `ItemKind` for start slots, and a non-null `Sprite`).

## Related pages

- [Jobs](jobs.md)
- [Skills](skills.md)
- [Items](items.md)
- [Rules](rules.md)
