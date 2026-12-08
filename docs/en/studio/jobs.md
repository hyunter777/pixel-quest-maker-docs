# Jobs

Configure character jobs on the `Jobs` tab of Quest Studio to grant one-time stat bonuses, job-specific learned skills, and equipment tag restrictions shared across heroes.

## Prerequisites

- `QuestDatabaseAsset` open in `Tools/Pixel Quest RPG Maker/Quest Studio`.
- Skills and equipment items created if assigning `Skills` or `EquipTags`.

## Entry point and reference fields

**Studio path:** `Tools/Pixel Quest RPG Maker/Quest Studio` -> `PARTY & COMBAT` -> `Jobs`  
**Storage:** Inline `List<JobDef>` inside `QuestDatabaseAsset.Jobs`

| Field | Type | Purpose |
|---|---|---|
| `Identity` -> `Id` | `JobDef.Id` | Unique job ID selected by `HeroDef.JobId` (for example `job_knight`, `job_mage`) |
| `Identity` -> `Name` | `JobDef.Name` | Display name shown in menus and the Studio `Items` summary |
| `Identity` -> `Description` | `JobDef.Description` | Descriptive text for the job |
| `Stat Bonus` | `JobDef.StatBonus` | Added once to hero stats in `PartyRules.BaseStatsOf` (not multiplied per level); negative values lower the stat |
| `Can Equip` | `JobDef.EquipTags` | One switch per tag in use (with how many items carry it); `New Tag` + `Add` adds a tag no item uses yet. With no tag on, the job wears only untagged pieces. Tags match `ItemDef.EquipTag` (for example `sword`, `shield`, `heavy`, `staff`, `robe`) |
| `Skills` | `JobDef.Skills` (`List<SkillLearn>`) | Rows of `Lv` and skill learned by every hero with this job, with `+ Skill` and `✕` (each sample job has 8, at levels 1, 3, 5, 8, 11, 14, 17, and 20) |
| `Heroes` | Read-only summary | The heroes that have this job |

## Equipment rules

A hero with a job wears only items whose `EquipTag` is empty or listed in the job's `EquipTags` (`PartyRules.CanEquip`). A hero with no job wears anything. The rule applies in the field `Equip` screen and in the shop's compare panel, which shows which party members can wear a piece. The sample jobs:

| Job | `EquipTags` | Skills (level) |
|---|---|---|
| `job_knight` | `sword`, `shield`, `heavy` | `power_strike` (1), `shield_bash` (3), `cleave` (5), `guard_stance` (8), `thunder_edge` (11), `stunning_blow` (14), `rally` (17), `radiant_sweep` (20) |
| `job_mage` | `staff`, `robe` | `fire_bolt` (1), `mend` (3), `frost_burst` (5), `sleep_dust` (8), `thunderclap` (11), `slowfall` (14), `fireball` (17), `starfall` (20) |
| `job_ranger` | `bow`, `dagger`, `light` | `arrow_rain` (1), `poison_arrow` (3), `hushing_shot` (5), `hunters_mark` (8), `blinding_shot` (11), `quickstep` (14), `flame_arrow` (17), `storm_volley` (20) |
| `job_cleric` | `mace`, `robe`, `light` | `healing_light` (1), `cleanse` (3), `revive` (5), `blessing` (8), `holy_smite` (11), `sanctuary` (14), `mass_heal` (17), `judgement` (20) |

## Workflow

1. Open `Jobs` in Quest Studio and click `+ New` (or `Duplicate` in the header of an existing job).
2. Set `Id` and `Name`.
3. Fill `Stat Bonus` with the flat bonus values for this job.
4. Add rows under `Skills` with `+ Skill`, then pick the skill and its unlock `Lv`.
5. Turn on the tags in `Can Equip` that match the `EquipTag` values on your `Weapon`, `Armor`, and `Accessory` items; items with an empty `EquipTag` remain wearable by every job.

## Figure

![Quest Studio Jobs tab showing Stat Bonus, Can Equip, and Skills.](../../assets/studio-jobs.png)

Quest Studio `Jobs` tab showing `Stat Bonus`, `Can Equip`, and `Skills`.

## Check your result

Select a hero on the `Heroes` tab and assign your job; confirm the `Can equip:` summary lists the expected tags and `Validate` passes with no unknown `SkillId` errors.

## Related pages

- [Heroes](heroes.md)
- [Items](items.md)
- [Skills](skills.md)
