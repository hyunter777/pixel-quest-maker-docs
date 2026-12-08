# Requirements

Pixel Quest RPG Maker targets Unity `6000.0.47f1` using the Universal Render Pipeline (URP 2D), the Unity Input System, and Unity Test Framework.

## Prerequisites

- Unity Hub and Unity Editor `6000.0.47f1`.

## Entry point and package manifest

**Manifest path:** `Packages/manifest.json`  
**Editor version file:** `ProjectSettings/ProjectVersion.txt`

| Requirement | Exact Value / Package | Purpose |
|---|---|---|
| Unity Editor | `6000.0.47f1` | Target and verified editor version |
| URP | `com.unity.render-pipelines.universal` `17.0.4` | 2D lighting (`Light2D`) and `UniversalAdditionalCameraData` |
| 2D Feature | `com.unity.feature.2d` `2.0.1` | 2D sprite and tilemap rendering support |
| Input System | `com.unity.inputsystem` `1.11.2` or later (the `Universal 2D` template's version; developed on `1.14.0`) | Code-defined `InputActionMap` and keyboard/gamepad rebinding in `QuestInput` |
| Test Framework | `com.unity.test-framework` `1.5.1` | EditMode and PlayMode verification under `Assets/PixelQuest/Tests/` |
| UI Package | `com.unity.ugui` `2.0.0` | Runtime canvas views and UI layout |

## Workflow

1. Confirm `ProjectSettings/ProjectVersion.txt` specifies `6000.0.47f1`.
2. Open `Window > Package Manager` in Unity and verify `Universal RP`, `2D`, `Input System`, and `Test Framework` match `Packages/manifest.json`.
3. Confirm the active scene uses a 2D URP renderer (`Global Light 2D` and `UniversalAdditionalCameraData`), which `Tools/Pixel Quest RPG Maker/Rebuild Scene` creates automatically.
4. Open `Window > General > Test Runner` (`EditMode`) to verify the 65 EditMode tests in `Assets/PixelQuest/Tests/EditMode/`.

## Figure

![Unity Package Manager showing URP 2D, Input System, and Test Framework.](../../assets/project-requirements.png)

Unity Package Manager showing URP 2D, Input System, and Test Framework.

## Check your result

Verify that the Unity Console reports zero missing assembly or package errors after opening the project, and that `Tools/Pixel Quest RPG Maker/Quest Studio` appears in the top menu bar.

## Related pages

- [Feature overview](features.md)
- [Installation](../getting-started/installation.md)
- [Balancing battles](../battle/balance-tool.md)
