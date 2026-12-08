# Tilesets per look

Customize tile sets, 47-tile auto-tile blob sheets, 16-tile building sheets, overlays, and lettered props in `QuestArtSet` for each of the six `MapLook` themes.

## Prerequisites

- Understanding of [Map layout and looks](../world/maps-and-looks.md).
- PNG tile and prop sheets under `Assets/PixelQuest/Art/Tiles/` and `Assets/PixelQuest/Art/Props/`.

## Entry point and LookArt layout

**Asset:** `Assets/PixelQuest/Art/QuestArtSet.asset` (`QuestArtSet`, `QuestArtSet.LookArt`)  
**Rebuild menu:** `Tools/Pixel Quest RPG Maker/Rebuild Art Set` (`QuestSceneBuilder.BuildArtSet`)

| Look (`MapLook`) | Mode | Primary Sheets & Overlays |
|---|---|---|
| `Village` | Outdoor (top-level `QuestArtSet` fields) | `Grass` (`grass_base`, `grass_v1`..`v4`), `PathBlob`, `PavingBlob`, `TallGrassBlob`, `WaterFrames`, `Tree`, `TreePine`, `HouseWalls`, `HouseRoofs`, `VillageProps` |
| `Dungeon` | Indoor (top-level `QuestArtSet` fields) | `DungeonFloor`, `DungeonWallBlob`, `DungeonProps` |
| `Forest` | Outdoor (`LookArt`) | Reuses village outdoor tiles with `walls_timber`, `roofs_thatch`, and `Forest` props (`log`, `mushroom`, `tent`) |
| `Desert` | Outdoor (`LookArt`) | `Tiles/Desert/` (`grass_*`, `blob47`, `paving47`, `tallgrass47`, `water_anim`, `cliff47`), `walls_adobe`, `roofs_flat`, `Desert` props (`palm`, `cactus`, `jar`) |
| `Ice` | Indoor (`LookArt`) | `Tiles/Ice/` (`dfloor`, `dwall47`, `dwater47_anim`, `snow47` overlay on `"`), `Ice` props (`crystal`, `pillar`, `rock`, `tent`) |
| `Ruins` | Indoor (`LookArt`) | `Tiles/Ruins/` (`dfloor`, `dwall47`, `dwater47_anim`, `carpet47` overlay on `,`), `Ruins` props (`pillar`, `broken_pillar`, `statue`, `altar`, `sealed_door`, `throne`) |

## Workflow

1. Place replacement 32 px blob sheets (`8x6` grids of 47 reduced-mask tiles), 16-tile building sheets (`N=1 E=2 S=4 W=8`), and prop PNGs inside `Assets/PixelQuest/Art/Tiles/<Look>/` or `Assets/PixelQuest/Art/Props/<Look>/`.
2. Run `Tools/Pixel Quest RPG Maker/Rebuild Art Set` to populate `QuestArtSet.asset` (`BuildLooks` in `QuestSceneBuilder.cs`).
3. To map additional prop letters (`a`..`z`), inspect `QuestArtSet.LookArt.Props` (`Letters`, `Sprite`, `Shadow`, `Variants`) or update `QuestSceneBuilder.BuildLooks`.
4. Run `Tools/Pixel Quest RPG Maker/Rebuild Scene` if creating a fresh `Quest.unity` scene wired to `QuestArtSet.asset`.

## Figure

![Inspector view of QuestArtSet showing LookArt fields and 47-tile blob sheet.](../../assets/art-tilesets.png)

Inspector view of `QuestArtSet` showing `LookArt` fields and 47-tile blob sheet.

## Check your result

Assign each `MapLook` on the `Maps` tab in Quest Studio and verify the map renders cleanly with connected paths, walls, and props in `▶ Play Test`.

## Related pages

- [Map layout and looks](../world/maps-and-looks.md)
- [Replacing sprites](replacing-sprites.md)
- [Installation](../getting-started/installation.md)
