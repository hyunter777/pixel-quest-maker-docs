# Skills

Author physical, magic, heal, support, and revive skills on the `Skills` tab of Quest Studio and preview their impact strips directly in the `Battle Effect` card.

## Prerequisites

- `QuestDatabaseAsset` open in `Tools/Pixel Quest RPG Maker/Quest Studio`.
- VFX strip textures under `Assets/PixelQuest/Art/Vfx/*.png`.

## Entry point and reference fields

**Studio path:** `Tools/Pixel Quest RPG Maker/Quest Studio` -> `PARTY & COMBAT` -> `Skills`  
**Asset menu:** `Assets > Create > Pixel Quest RPG Maker > Skill` (`SkillAsset`, stored in `Assets/PixelQuest/Content/Skills/`)  
**Wizard:** `+ New Skill` in the Studio topbar (`NewSkillWizard`)

| Field | Type | Purpose |
|---|---|---|
| `Battle Effect` (`Effect` dropdown, `Replay`) | `SkillDef.VfxKey` | Loops the VFX strip (`BattleVfx.Keys`); `(auto: <key>)` uses `BattleVfx.DefaultFor`: the sample skill table by ID, then the skill's element (a `Thunder` skill strikes with lightning), then a support skill's first status, then `Kind` |
| `Identity` -> `Icon` | `SkillAsset.Icon` | Optional menu icon, with a thumbnail |
| `Identity` -> `Id` | `SkillDef.Id` | Unique snake_case skill ID |
| `Identity` -> `Name` | `SkillDef.Name` | Display name in battle and status menus |
| `Identity` -> `Description` | `SkillDef.Description` | Skill description text |
| `Use` -> `Kind` | `SkillDef.Kind` | `Physical` (`Atk` vs half the target's `Def`), `Magic` (`Mag` vs a quarter of the target's `Def`), `Heal` (`Mag`), `Support` (status only), `Revive` |
| `Use` -> `Target` | `SkillDef.Target` | `OneEnemy`, `AllEnemies`, `OneAlly`, `AllAllies`, `Self` |
| `Use` -> `MP Cost` | `SkillDef.MpCost` | MP deducted on cast |
| `Use` -> `Power %` | `SkillDef.Power` | Percent multiplier (`100` = plain attack scale; for `Revive`, max HP % with `0` -> `25%`) |
| `Use` -> statuses (`+ Status`) | `SkillDef.Statuses` | One row per status: kind, chance `%` (`0`..`100`), `rounds` (`1`..`9`) |
| `Use` -> `Element` | `SkillDef.Element` | `Physical` (`None` in code), `Fire`, `Ice`, `Thunder`, `Light`, or `Dark`; a `Physical`-kind skill left at `Physical` takes the weapon's element |
| `Use` -> `Charge` | `SkillDef.Charge` | A big move: a foe spends one turn gathering power and uses it on its next turn; heroes use it at once |
| `Use` -> `Cures` | `SkillDef.Cures` | One switch per status; the ones on are removed from each target |
| `Use` -> `Custom action` | `SkillDef.CustomKey`, `CustomValue`, `CustomAmount` | Your own code, run after the effects above (see [Custom skills, damage and menu rows](../extending/skills-damage-menu.md)) |
| `Used By` | Read-only summary | Lists every hero, job (`(job)`), and enemy that knows this skill |

## Workflow

1. Open `Skills` and click `+ New` (which launches `NewSkillWizard`) or select an existing `SkillAsset`.
2. Pick an impact strip in `Battle Effect` or leave `(auto: ...)` selected, and click `Replay` to verify timing.
3. Set `Kind`, `Target`, `MP Cost`, and `Power %` in the `Use` card.
4. Set `Element` and `Charge`, and add `Statuses` (to inflict `Poison`, `Sleep`, `Silence`, `Weaken`, `Fortify`, `Regen`, `Blind`, `Stun`, `Haste`, or `Slow`) or `Cures` as needed.
5. Check `Used By` and assign the skill on a `Hero`, `Job`, or `Enemy` entry, as a hero's `Burst Skill`, or in an enemy's `Battle Script`.

`Heal` and `Revive` skills that target `OneAlly`, `AllAllies`, or `Self` also work outside battle from the field `Skills` menu (see [Menu reference](../reference/menus.md#field-skills)).

## Figure

![Quest Studio Skills tab showing the looping Battle Effect strip preview and Statuses.](../../assets/studio-skills.png)

Quest Studio `Skills` tab showing the looping `Battle Effect` strip preview and `Statuses`.

## Check your result

Run `Validate` to confirm `MpCost` does not exceed every user's `MaxMp` (which triggers a `Warning`) and verify the effect in `▶ Battle Test`.

## Related pages

- [Skills and status effects](../battle/skills-and-statuses.md)
- [Heroes](heroes.md)
- [Jobs](jobs.md)
- [Enemies](enemies.md)
