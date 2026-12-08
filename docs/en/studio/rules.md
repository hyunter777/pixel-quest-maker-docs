# Rules

Configure global new-game defaults, party and level progression limits, the experience curve, battle tuning percentages, battle depth settings, and the game-ending flag on the `Rules` tab of Quest Studio.

## Prerequisites

- `QuestDatabaseAsset` open in `Tools/Pixel Quest RPG Maker/Quest Studio`.
- At least one hero in `Heroes`, one walkable `MapEntry` in `Maps`, and valid starting items.

## Entry point and reference fields

**Studio path:** `Tools/Pixel Quest RPG Maker/Quest Studio` -> `SYSTEM` -> `Rules`  
**Storage:** `QuestDatabaseAsset.Rules` (`RulesDef`)

| Card | Fields | Defaults & Purpose |
|---|---|---|
| `Starting Setup` | `Start Gold`, `Start Map`, `Start X`, `Start Y`, `Start Party` rows (`+ Hero`), `Start Items` rows (`+ Item`) | Initial gold (`100` default / `120` sample); the start map picked by name and its cell; heroes picked by name in party order, up to `MaxPartySize` (sample: Rowan, Orin); items picked by name with a count |
| `Progression` | `MaxPartySize`, `MaxLevel`, `ExpBase`, `ExpStep`, `ExpCurve`, `MaxItemStack` | Party cap (`4`), level cap (`20`), EXP from level `L` to `L+1` = `ExpBase + ExpStep * (L - 1) + ExpCurve * (L - 1)^2` (defaults `20` / `15` / `0`; sample `20` / `10` / `3`), stack cap (`99`) |
| `Battle Tuning` | `FleeChancePercent`, `CritChancePercent`, `DefendDamagePercent`, `DamageVariancePercent` | Flee (`60%`), crit (`5%`), defend mitigation (`50%` damage taken), random spread (`10%` -> `90%..110%`) |
| `Battle Depth` | `DefendMpPercent`, `PreemptivePercent`, `AmbushPercent`, `BurstPerAction`, `BurstPerHurt` | MP a defending hero recovers (percent of max MP, at least 1); chance a random battle opens with a preemptive strike or an ambush; burst gauge gained per action and per hurt (all default `0` = off; sample `10`, `8`, `6`, `8`, `60`) |
| Ending card | `End flag` | Story flag checked by `StoryRules.IsGameCleared(db, state)` (for example `game_cleared`); stored as `Rules.EndFlag`. Empty: the game has no ending |
| `Custom Code` | `Damage formula` (`DamageKey`), `Menu entries` (`MenuEntries`) | Your own damage formula and rows in the field menu; both empty in the standard game (see [Custom skills, damage and menu rows](../extending/skills-damage-menu.md)) |

## Workflow

1. Open `Rules` in Quest Studio (the list pane hides automatically to show the full-width `Game Rules` cards).
2. In `Starting Setup`, set `Start Gold`, add heroes with `+ Hero` and items with `+ Item`, and pick `Start Map`. Set the start cell with `Start X` / `Start Y`, or right-click a walkable cell on the `Maps` page and choose `Set Start Here`.
3. Adjust `Progression` (`MaxPartySize`, `MaxLevel`, `ExpBase`, `ExpStep`, `ExpCurve`, `MaxItemStack`) and verify combat pacing with `▶ Play Test` and `Play Test Here`.
4. Tune `Battle Tuning` percentages (`FleeChancePercent`, `CritChancePercent`, `DefendDamagePercent`, `DamageVariancePercent`) and the `Battle Depth` card (see [Turn order](../battle/turn-order.md)), and type the ending flag into the `Ending` card's `End flag` field.

## Figure

![Quest Studio Rules tab showing Starting Setup, Progression, and Battle Tuning cards.](../../assets/studio-rules.png)

Quest Studio `Rules` tab showing `Starting Setup`, `Progression`, and `Battle Tuning` cards.

## Check your result

Run `Validate` to verify `StartParty` is non-empty and within `MaxPartySize`, all `StartParty` and `StartItems` IDs exist, and `(StartX, StartY)` on `StartMap` is walkable.

## Related pages

- [Definitions and state](../concepts/definitions-and-state.md)
- [Story flags and ending](../story/flags-and-ending.md)
- [Turn order](../battle/turn-order.md)
- [Balancing battles](../battle/balance-tool.md)
