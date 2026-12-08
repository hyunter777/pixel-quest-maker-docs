# Map layout and looks

Define walkable terrain, obstacles, props, visual themes, and dimensions on each `MapEntry` using `MapDef.Rows`, `MapKind`, and `MapLook`.

## Prerequisites

- A `QuestDatabaseAsset` open on the `Maps` tab in `Tools/Pixel Quest RPG Maker/Quest Studio`.

## Entry point and cell legend

**Studio path:** `Tools/Pixel Quest RPG Maker/Quest Studio` -> `WORLD` -> `Maps`  
**Core types:** `MapDef`, `MapKind`, `CellKind`, `WorldRules.CellAt` (`MapEntry.Look` uses `MapLook` in `PixelQuest.Data`)

| Character | `CellKind` | Walkable | Visual / Rule Meaning |
|---|---|---|---|
| `.` | `Ground` | Yes | Base ground or floor tile |
| `,` | `Path` | Yes | Path tile (or carpet overlay in `Ruins`) |
| `"` | `Grass` | Yes | Tall grass (or snow drift overlay in `Ice`; triggers encounters when `EncountersOnGrassOnly = true`) |
| `#` | `Wall` | No | Wall, cliff, or tree obstacle |
| `~` | `Water` | No | Animated water cell |
| `a`..`z` | `Prop` | No | Blocked prop (`'c'` chest, `'h'` house, `'s'` market stall, `'u'` lever, `'v'` camp fire, `'y'` waystone, or look-specific props in `QuestArtSet.LookArt`) |

| Property | Values | Purpose |
|---|---|---|
| `MapDef.Kind` (`MapKind`) | `Town`, `Field`, `Dungeon` | Rule classification (entering `Town` updates `GameState.RespawnMap` / `RespawnX` / `RespawnY`) |
| `MapEntry.Look` (`MapLook`) | `Village`, `Dungeon`, `Forest`, `Desert`, `Ice`, `Ruins` | Presentation tile set, prop set, backdrop, and default music fallback |
| `MapDef.Rows` | `List<string>` | Top-to-bottom rows (`y = 0` is top, `x = 0` is left) of equal width |
| `StudioMapUtility.ResizeMap` | `4..96` cells | Resizes rows (padding with `.`) and prunes out-of-bounds placements |

## Workflow

1. Select a map on the `Maps` tab and set `Kind` (`Town`, `Field`, or `Dungeon`) and `Look` (`Village`, `Dungeon`, `Forest`, `Desert`, `Ice`, or `Ruins`).
2. Adjust `Size (cells)` and click `Resize` if expanding or trimming the map.
3. Choose `Paint` or `Rect` with the palette swatches (`.`, `,`, `"`, `#`, `~`, `h`, `s`, `u`, `v`, `y`) or enter a lowercase `Prop letter` (`a`..`z` except `c`).
4. Ensure every entrance, warp arrival cell, and path between objectives stays walkable (`.`, `,`, or `"`).

## Figure

![Side-by-side in-game views of Village, Forest, Desert, Ice, Dungeon, and Ruins looks.](../../assets/world-map-looks.png)

Side-by-side in-game views of `Village`, `Forest`, `Desert`, `Ice`, `Dungeon`, and `Ruins` looks.

## Check your result

Run `Validate` to verify all rows in `MapDef.Rows` have the same character length and use `Right-click > Play Test Here` to walk across the map in Play Mode.

## Related pages

- [Maps](../studio/maps.md)
- [Warps and locked doors](warps-and-doors.md)
- [Tilesets per look](../art-audio/tilesets-per-look.md)
