# Troubleshooting

Diagnose common setup, validation, warp, sprite import, and save-loading issues using exact error messages from Quest Studio, `DatabaseValidator`, and `SaveCodec`.

## Prerequisites

- `Tools/Pixel Quest RPG Maker/Quest Studio` open with the `PROBLEMS` panel visible.

## Entry point and diagnostic table

**Validation entry:** `Validate` button in Quest Studio (`DatabaseValidator.Validate` + `QuestDatabaseAsset.Validate`)

| Symptom / Message | Cause | Fix |
|---|---|---|
| Play Test blocked dialog (`database has N error(s)`) | `PlayTestLauncher` blocked launch due to `ProblemSeverity.Error` entries | Open the `PROBLEMS` panel, click each red row (`SelectProblemTarget`), and fix empty/duplicate/dangling IDs or missing sprites |
| `The Quest scene is missing: Assets/PixelQuest/Scenes/Quest.unity` | Scene file removed or not yet generated | Run `Tools/Pixel Quest RPG Maker/Rebuild Scene` |
| `The cell (x, y) on '<map>' is not walkable` | `Rules.StartX/Y`, `WarpDef.ToX/Y`, or `EffectKind.Warp` lands on `#`, `~`, or a prop letter | Move destination coordinates onto a `.`, `,`, or `"` cell |
| `Map '<id>' is a warp target of another map.` | Trying to delete a map referenced by another map's `WarpDef` | Remove incoming warps on the referencing maps first |
| Play Test Here blocked dialog (`target map or cell is blocked or invalid`) | Right-clicked cell is `Wall`, `Water`, `Prop`, or occupied by a visible NPC | Right-click an open `.`, `,`, or `"` cell without an active NPC |
| `Load failed: ...` (`Corrupt`, `WrongFormat`, `NewerVersion`, `MissingContent`) | Save JSON malformed, wrong format string, newer version, or references a removed hero/item/map/quest ID | Restore missing IDs in `QuestDatabaseAsset` or start a fresh game on that slot |
| `It has no power here.` when using a `Return Stone` | The current map has no `Return map`, or its `Arrive at` cell is not walkable | Set `Return and Travel` on the `Maps` tab; the item is not used up |
| `The gate is shut fast. Something must raise it.` | A switch door whose `Opens on flag` is not set yet | Give the lever's confirm event a dialogue with `SetFlag` for that flag |
| A waystone shows `(No other town yet)` | No other `Town` map with `Travel point` has been visited | Turn on `Travel point` on the town and arrive there once through a warp |
| An arrival event runs on every visit | `On arriving on the map` with no condition and `Once` off (`Validate` warns) | Turn on `Once` or add a condition |
| Blurry sprites or wrong pivot | Texture outside `Assets/PixelQuest/Art/` or modified importer | Move into `Assets/PixelQuest/Art/` or click `Apply Pixel Import (32 PPU, Point, Bottom-Center)` in Studio |

## Workflow

1. Click `Validate` in Quest Studio and resolve every `Error` row before investigating runtime behavior.
2. Confirm `Assets/PixelQuest/Art/QuestArtSet.asset` and `Assets/PixelQuest/Scenes/Quest.unity` are up to date via `Tools/Pixel Quest RPG Maker/Rebuild Art Set` and `Rebuild Scene`.
3. Check the Unity Console for zero errors and verify `QuestDirector` references `QuestDatabase.asset`.

## Figure

![Sample validation error in PROBLEMS panel paired with the fix in Quest Studio.](../../assets/ref-troubleshooting.png)

Sample validation error in `PROBLEMS` panel paired with the fix in Quest Studio.

## Check your result

Confirm `PROBLEMS  (0)` displays `No problems` and `▶ Play Test` launches `Quest.unity` cleanly.

## Related pages

- [Validate](../playtesting/validate.md)
- [Save slots](../saves/save-slots.md)
- [Replacing sprites](../art-audio/replacing-sprites.md)
