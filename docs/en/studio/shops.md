# Shops

Author merchant inventories on the `Shops` tab of Quest Studio, preview item icons and buy prices, and connect shops to NPC dialogues with `EffectKind.OpenShop`.

## Prerequisites

- `QuestDatabaseAsset` open in `Tools/Pixel Quest RPG Maker/Quest Studio`.
- Items created on the `Items` tab with `Price > 0`.

## Entry point and reference fields

**Studio path:** `Tools/Pixel Quest RPG Maker/Quest Studio` -> `WORLD` -> `Shops`  
**Storage:** Inline `List<ShopDef>` inside `QuestDatabaseAsset.Shops`

| Card / Field | Type | Purpose |
|---|---|---|
| `Shop` (`Id`, `Name`) | `string` | Unique shop ID (referenced by `EffectKind.OpenShop`) and display header name |
| `Goods` (`ItemIds`) | `List<string>` | Ordered list of `ItemDef.Id` entries sold in this shop, displaying item icon and `<Price> G` |
| Row buttons | `▲`, `▼`, `✕`, `+ Item` | Reorders goods (`StudioContentUtility.MoveShopItem`), removes entries, or appends items |

In-game, the panel beside the shop list compares gear on the `Buy` tab with what each party member wears and shows who can wear it under the job equipment rules (see [Jobs](jobs.md#equipment-rules)).

## Workflow

1. Open `Shops` and click `+ New` (or select `smithy` or `bazaar`).
2. Set `Id` and `Name`.
3. Click `+ Item` under `Goods`, choose each `ItemDef.Id` from the dropdown, and use `▲` / `▼` to order the shop list as it appears in-game.
4. On the `Dialogues` tab, add an `EffectKind.OpenShop` effect with `Arg` set to your shop's `Id` on a dialogue choice or page.

## Buying and selling quantities

In-game, buying a non-equipment item, or selling a stack of more than one, opens `Buy how many?` / `Sell how many?` with the price total:

| Input | Change |
|---|---|
| `Left` / `Right` | -1 / +1 |
| `Down` / `Up` | -10 / +10 |
| Past the limit | Wraps around |

## Figure

![Quest Studio Shops tab showing Goods list with item icons and gold prices.](../../assets/studio-shops.png)

Quest Studio `Shops` tab showing `Goods` list with item icons and gold prices.

## Check your result

Run `Validate` to ensure every item in `Goods` exists and has `Price > 0` (`Price == 0` produces a `Warning`), then talk to the merchant in `▶ Play Test` to confirm `Buy` and `Sell` work.

## Related pages

- [Items](items.md)
- [Dialogues](dialogues.md)
- [NPCs](npcs.md)
