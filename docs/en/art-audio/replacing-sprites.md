# Replacing sprites

Replace hero, NPC, enemy, portrait, gimmick, and VFX sprites under `Assets/PixelQuest/Art/` while matching `ArtImportRules` settings and sprite sheet frame layouts.

## Prerequisites

- Image assets exported as PNGs.
- Access to `Tools/Pixel Quest RPG Maker/Rebuild Art Set` and `Tools/Pixel Quest RPG Maker/Quest Studio`.

## Entry point and sprite sheet layout

**Import postprocessor:** `ArtImportRules` (`Assets/PixelQuest/Editor/ArtImportRules.cs`)  
**Rebuild menu:** `Tools/Pixel Quest RPG Maker/Rebuild Art Set`

| Folder / File Pattern | Import Rules (`ArtImportRules`) | Sheet / Frame Layout |
|---|---|---|
| `Assets/PixelQuest/Art/Field/<id>_walk.png` | `FilterMode.Point`, `Uncompressed`, `32` PPU, `Single`, `Center` pivot, `isReadable` false | 4 directions × 5 walking frames (`QuestArtSet.FieldActors`) |
| `Assets/PixelQuest/Art/Battle/<id>_battle.png` | `FilterMode.Point`, `Uncompressed`, `32` PPU, `Single`, `Center` pivot, `isReadable` false | 7 horizontal poses: `Idle`, `Breath`, `Advance`, `Attack`, `Cast`, `Hurt`, `Down` (`QuestArtSet.BattleActors`) |
| `Assets/PixelQuest/Art/Units/*.png` | `FilterMode.Point`, `Uncompressed`, `32` PPU, `Single`, `BottomCenter` pivot, `isReadable` true | Single portrait / list sprite assigned on `HeroAsset`, `EnemyAsset`, or `NpcEntry` |
| `Assets/PixelQuest/Art/Props/<Look>/*.png` | `FilterMode.Point`, `Uncompressed`, `32` PPU, `Single`, `BottomCenter` pivot, `isReadable` false | Prop sprites and optional `_shadow.png` variants |
| `Assets/PixelQuest/Art/Ui/Portraits/` (`hero_<id>.png`, `npc_<id>.png`) | `FilterMode.Point`, `Uncompressed`, `32` PPU | Hero menu busts (`HeroAsset.Portrait`, 28 x 28 fits the menu frame) and NPC dialogue faces (`Dialogue portrait`, up to 62 x 62); `Rebuild Sample Content` assigns them to the sample heroes and NPCs |
| `Assets/PixelQuest/Art/Props/Common/` | Same as `Props/` | Gimmick and camp sprites read by `Rebuild Art Set`: `lever_off.png`, `lever_on.png`, `waystone.png`, `campfire_lit.png`, `gate_closed.png`, `gate_open.png`, `keydoor_closed.png`, `keydoor_open.png`, plus `_shadow.png` variants |
| `Assets/PixelQuest/Art/Vfx/<key>.png` | `FilterMode.Point`, `Uncompressed`, `32` PPU, `Single`, `maxTextureSize` `8192` | Horizontal square-cell strip (`frame * height` per frame; `proj_<key>.png` for projectiles) |

## Workflow

1. Export replacement PNGs matching the target `<id>_walk.png`, `<id>_battle.png`, or `<id>.png` naming convention under `Assets/PixelQuest/Art/`.
2. Let `ArtImportRules` apply `FilterMode.Point`, `Uncompressed`, and `32` PPU automatically (or click `Apply Pixel Import (32 PPU, Point, Bottom-Center)` on a `HeroAsset` in Quest Studio).
3. Run `Tools/Pixel Quest RPG Maker/Rebuild Art Set` so `QuestArtSet` picks up all `_walk.png`, `_battle.png`, and `Vfx/*.png` strips.
4. Open `Heroes`, `Enemies`, `Skills`, or `NPCs` in Quest Studio to confirm the `Battle Look` pose strip, `Battle Effect` strip, or portrait updates cleanly.

## Figure

![Sprite sheet layout diagram showing 4x5 walk sheet (_walk.png) and 7-pose battle sheet (_battle.png).](../../assets/art-sprites.png)

Sprite sheet layout diagram showing 4x5 walk sheet (`_walk.png`) and 7-pose battle sheet (`_battle.png`).

## Check your result

Select your enemy or hero in Quest Studio and launch `▶ Battle Test` or `▶ Play Test` to confirm field movement and all 7 battle poses animate without clipping or compression blur.

## Related pages

- [Tilesets per look](tilesets-per-look.md)
- [Enemies](../studio/enemies.md)
- [Skills](../studio/skills.md)
