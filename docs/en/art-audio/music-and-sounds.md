# Music and sounds

Replace or add background music (`Audio/Bgm`) and sound effects (`Audio/Sfx`) in Ogg Vorbis format, pick the music of each map and each fight in Quest Studio, and follow the project's CC0 and self-made audio policy.

## Prerequisites

- Audio files in `.ogg` (Ogg Vorbis, 44.1 kHz) format.
- `Assets/PixelQuest/Art/QuestArtSet.asset` and `Tools/Pixel Quest Maker/Rebuild Art Set`.

## Entry point and audio policy

**Audio folders:** `Assets/PixelQuest/Audio/Bgm/` (13 tracks) and `Assets/PixelQuest/Audio/Sfx/` (40 clips)  
**Runtime player:** `QuestAudio` (`Assets/PixelQuest/Presentation/Views/QuestAudio.cs`)  
**Catalog fields:** `QuestArtSet.Music` and `QuestArtSet.Sounds` (`List<QuestArtSet.SoundClip>`)

| Policy / Symbol | Details |
|---|---|
| Audio licensing rule | Bundled audio uses only **CC0 1.0** works (OpenGameArt, SubspaceAudio / Juhani Junkala) and 5 jingles created by the publisher (`victory`, `gameover`, `level_up`, `inn_rest`, `quest_done`), documented in `Assets/PixelQuest/Audio/SOURCES.md` and `Assets/PixelQuest/Third-Party Notices.txt` |
| `QuestAudio.Sfx(key, volume, pitchJitter)` | Plays `Audio/Sfx/<key>.ogg` with a `40 ms` per-key cooldown across 8 pooled `AudioSource` voices scaled by `SoundVolume` (`0..10`) |
| `QuestAudio.EffectLevel`, `QuestAudio.TuneLevel` | How loud effects (`0.4`) and the short tunes `level_up`, `inn_rest`, `quest_done` (`0.8`) are next to the music, `0` to `1` |
| `QuestAudio.Jingle(key)` | Plays non-looping music clips (`victory`, `gameover`) while ducking background music |
| `QuestAudio.MusicOverride` | Overrides automatic map/battle music selection (used by `EndingView`) |
| `MapEntry.Music` | Per-map track dropdown on Quest Studio's `Maps` tab (`(from look)` picks automatically by `Look` and `Kind`) |
| `EncounterDef.Music` | Per-fight track dropdown on the `Encounters` tab (`(battle or boss track)` plays `battle`, `boss`, or `boss_final` for a boss on a `Ruins` map) |

## Workflow

1. Prepare replacement or new audio clips in `.ogg` format using only CC0-licensed or self-made audio.
2. Drop music tracks into `Assets/PixelQuest/Audio/Bgm/` and sound effects into `Assets/PixelQuest/Audio/Sfx/`.
3. Run `Tools/Pixel Quest Maker/Rebuild Art Set` so `QuestSceneBuilder` scans both folders and updates `QuestArtSet.Music` and `QuestArtSet.Sounds` by filename (`Id = file name without extension`).
4. Open the `Maps` tab in Quest Studio and select a specific track from the `Music` dropdown (or leave `(from look)` selected). A fight can have its own track: use the `Music` dropdown on the `Encounters` tab.
5. To replace a sound everywhere it plays, overwrite its file and keep the file name (`title.ogg`, `battle.ogg`, `confirm.ogg`).

## Figure

![Project view of Assets/PixelQuest/Audio/Bgm, Audio/Sfx, and SOURCES.md.](../../assets/art-audio.png)

Project view of `Assets/PixelQuest/Audio/Bgm`, `Audio/Sfx`, and `SOURCES.md`.

## Check your result

Verify the new track name appears in the `Music` dropdown on the `Maps` tab, and enter `▶ Play Test` to confirm crossfading and `Music Volume` / `Sound Volume` options work cleanly.

## Related pages

- [Options and controls](../saves/options.md)
- [Maps](../studio/maps.md)
- [Encounters](../studio/encounters.md)
- [Replacing sprites](replacing-sprites.md)
