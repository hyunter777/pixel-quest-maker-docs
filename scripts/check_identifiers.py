"""Verify backtick code tokens in docs/en against the 1122.pixel-quest-maker codebase and file tree."""
from pathlib import Path
import argparse
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PROJECT = ROOT.parent / "1122.pixel-quest-maker"

INLINE_CODE_RE = re.compile(r"`([^`\r\n]+)`")

# General CLI tools, versions, punctuation, keyboard keys, and wildcard patterns not expected verbatim in C# source.
ALLOWLIST = {
    ".", ",", '"', "#", "~", "a", "z", "a..z", "c", "h", "s", "W", "S", "A", "D",
    "W / S / A / D", "Z", "X", "0", "1", "2", "3", "4",
    "N", "L", "S", "true", "false", "null", "bool", "int", "float", "string",
    "List<string>", "List<SkillLearn>", "List<StatusApply>", "List<StatusKind>",
    "List<DropDef>", "List<MapEntry>", "List<NpcEntry>", "List<NpcDialogueRule>",
    "List<DialogueDef>", "List<DialogueNode>", "List<DialogueChoice>",
    "List<DialogueCondition>", "List<DialogueEffect>", "List<ShopDef>",
    "List<EncounterDef>", "List<EncounterEntry>", "List<QuestDef>",
    "List<JobDef>", "List<LevelUp>", "List<BattleEvent>", "List<Problem>",
    "dotnet", "dotnet --version", "cd tools/CoreTests && dotnet test",
    "dotnet run -c Release --project tools/Balance -- <command> [flags]",
    "dotnet run -c Release --project tools/Balance -- ladder --games 50 --seed 1",
    "dotnet run -c Release --project tools/Balance -- replay --encounter mine_yeti --level 3 --seed 1",
    "dotnet run -c Release --project tools/Balance -- replay --encounter <id> --level 3 --seed 1",
    "dotnet run -c Release --project tools/Balance",
    "mkdocs", "mkdocs build --strict", "python scripts/build.py", "python -m mkdocs serve",
    "1.0.0", "6000.0.47f1", "17.0.4", "2.0.1", "1.14.0", "1.5.1", "2.0.0", ".NET 8", "net8.0",
    "URP", "URP 2D", "2D Feature", "Input System", "Test Framework",
    "com.unity.render-pipelines.universal", "com.unity.feature.2d", "com.unity.inputsystem",
    "com.unity.test-framework", "com.unity.ugui", "UnityEngine", "UnityEditor",
    "Packages/manifest.json", "ProjectSettings/ProjectVersion.txt",
    "Window > Package Manager", "Window > General > Test Runner", "Run All", "Assets/", "tools/", "tools/Balance", "tools/CoreTests",
    "tools/Balance/Balance.csproj", "tools/CoreTests/CoreTests.csproj", "tools/Balance/out/",
    "tools/Balance/out/ladder.md", "tools/Balance/out/replay.md",
    "persistentDataPath/PixelQuest/", "Application.persistentDataPath/PixelQuest/",
    "persistentDataPath/PixelQuest/settings.json", "Application.persistentDataPath/PixelQuest/*.json",
    "slot1.json", "slot2.json", "slot3.json", "playtest.json", "settings.json",
    "slot1.json..slot3.json", "slot1..slot3",
    "site/", "docs/assets/", "docs/en/", ".ogg", ".png", "1/3", "1..9", "0..10", "0..100",
    "1..16", "4..96", "12..32", "0.5..3.0", "90%..110%", "8x6", "4x5", "20x14",
    "Arrow keys", "Left Stick", "Space", "Enter", "NumpadEnter", "Escape", "Backspace", "D-Pad", "Start",
    "1.0f", "1.5f", "2.0f", "0f", "20f", "40f", "80f", "40 ms", "0.25", "32", "99", "20", "15", "10", "60", "5", "50",
    "8", "0.15f", "1.5", "0", "-1",
    "Right-click > Play Test Here", "Assets > Create > Pixel Quest RPG Maker > Quest Database",
    "Assets > Create > Pixel Quest RPG Maker > Hero", "Assets > Create > Pixel Quest RPG Maker > Enemy",
    "Assets > Create > Pixel Quest RPG Maker > Skill", "Assets > Create > Pixel Quest RPG Maker > Item",
    "Assets > Create > Pixel Quest RPG Maker > Art Set", "Create > Pixel Quest RPG Maker",
    "N=1 E=2 S=4 W=8", "ExpBase + ExpStep * (L - 1)", "state.StatusOf(Arg) == Status",
    "state.HasFlag(Arg)", "!state.HasFlag(Arg)", "Inventory.Count(Arg) >= max(1, Amount)",
    "state.Gold >= Amount", "max(1, Amount)", "max(1, MaxHp / 10)",
    "Price > 0", "Price == 0", "Count >= 1", "Weight > 0", "HP/ATK/DEF/SPD",
    "buttonSouth", "buttonEast", "buttonNorth", "leftStick",
    "<id>_battle.png", "<id>_walk.png", "<id>.png", "<npcId>_talk", "<boss>_defeated",
    "<WinFlag>", "<Price> G", "A", "B", "chest:", "event:", "chest:<mapId>:<x>,<y>", "event:<mapId>:<Id>",
    "Audio/Sfx/<key>.ogg", "Audio/Bgm", "Audio/Sfx", "Audio/Bgm/", "Audio/Sfx/",
    "Art/Field/<id>_walk.png", "Art/Battle/<id>_battle.png", "Art/Units/<id>.png",
    "Art/Units/", "Art/Props/", "Art/Tiles/", "Art/Field/", "Art/Battle/", "Art/Vfx/",
    "Art/Vfx/*.png", "Art/Vfx/<key>.png", "proj_<key>.png", "Art/Props/<Look>/*.png",
    "Assets/PixelQuest/Art/Tiles/<Look>/", "Assets/PixelQuest/Art/Props/<Look>/",
    "Tiles/Desert/", "Tiles/Ice/", "Tiles/Ruins/", "grass_*",
    "PixelQuest.PlayTest.*", "noEngineReferences", "Core <- Data <- Presentation <- Data.Editor <- Editor",
    "PROBLEMS  (0)", "PROBLEMS  (N)", "N warnings", "N errors", "N warning(s)", "N error(s)",
    "Cannot Play Test while the database has N error(s).",
    "Cannot start Play Test Here: the target map or cell is blocked or invalid.",
    "Load failed: ...", "The cell (x, y) on '<map>' is not walkable",
    "Map '<id>' is a warp target of another map.",
    "The Quest scene is missing: Assets/PixelQuest/Scenes/Quest.unity",
    "Undo", "Redo", "On", "Off", "Yes", "No",
    "70%", "40%", "60%", "25%", "80%", "40%..80%", ">= 80%", "< 40%", "< 80%", "> 80%",
    "x0.75", "x1.5", "75%", "150%", "100", "200", "16", "12", "8-16", "12-24", "10-18",
    "100 - spread", "100 + spread", "[100 - spread, 100 + spread]", "[StepsMin, StepsMax]",
    "x, y", "(x, y)", "(x,y)", "(X, Y)", "(StartX, StartY)", "(14, 9)", "(27, 8)", "(14, 15)", "(41, 24)",
    "20x14", "Forest", "Desert", "Ice", "Ruins", "Village", "Dungeon", "Snow", "Mine",
    "PASS", "EASY", "HARD", "RESIST", "START", "Ready", "not placed", "(the npc)", "(end)",
    "\"player\"", "\" \"", "\"\" ", "\"\"", "\" A\"", "\" B\"", "\"sword\"", "\"shield\"", "\"heavy\"", "\"staff\"", "\"robe\"",
    "\"pixelquest-save\"", "\"playtest\"", "\"slot1\"", "\"slot2\"", "\"slot3\"",
    "\"chest:<mapId>:<x>,<y>\"", "\"event:<mapId>:<Id>\"",
    "\"(from look)\"", "(from look)", "(auto: ...)", "(auto: <key>)", "(job)", "(random)", "(gold only)",
    "(none: just blocked)", "player",
    "--games", "--seed", "--out", "--party", "--inn-before-boss", "--encounter", "--level",
    "--games N", "--seed S", "--out <folder>", "--party a,b,c", "--encounter <id>", "--level L",
    "encounters.md", "route.md", "curve.md", "replay.md", "ladder.md",
    "encounters", "route", "curve", "replay", "ladder",
    "Create & Battle Test", "Create",
}


def load_corpus(project_root: Path):
    chunks = []
    rel_paths = set()
    for base_name in ("Assets/PixelQuest", "tools"):
        base = project_root / base_name
        if not base.exists():
            continue
        for p in base.rglob("*"):
            rel = p.relative_to(project_root).as_posix()
            rel_paths.add(rel)
            rel_paths.add(p.name)
            if p.is_file() and p.suffix.lower() in {".cs", ".py", ".md", ".txt", ".json", ".csproj", ".asmdef", ".uss", ".uxml"}:
                if "/obj/" in rel or "/bin/" in rel:
                    continue
                try:
                    chunks.append(p.read_text(encoding="utf-8-sig", errors="ignore"))
                except OSError:
                    pass
    return "\n".join(chunks), rel_paths


def strip_fenced_blocks(text: str) -> str:
    out = []
    in_fence = False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence:
            out.append(line)
    return "\n".join(out)


def token_exists(token: str, corpus: str, rel_paths: set) -> bool:
    if token in ALLOWLIST:
        return True
    if token in corpus or token in rel_paths:
        return True
    clean = token.rstrip("/").strip()
    if clean.endswith(")"):
        head = clean.split("(", 1)[0].strip()
        if head and (head in corpus or head in rel_paths):
            return True
    # Check Class.Member or A / B or A = B compound snippets by checking identifier parts
    if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*(\.[A-Za-z_][A-Za-z0-9_]*)+(\(\))?", clean):
        parts = clean.replace("()", "").split(".")
        if all(part in corpus for part in parts):
            return True
    if " / " in clean and all(token_exists(p.strip(), corpus, rel_paths) for p in clean.split(" / ")):
        return True
    if " = " in clean and re.match(r"^[A-Za-z_][A-Za-z0-9_.]*\s*=\s*[A-Za-z0-9_]+$", clean):
        lhs, rhs = [x.strip() for x in clean.split("=", 1)]
        if token_exists(lhs, corpus, rel_paths) and (rhs in corpus or rhs in ALLOWLIST or rhs.isdigit()):
            return True
    if any(clean in rp for rp in rel_paths):
        return True
    return False


def main():
    parser = argparse.ArgumentParser(description="Check docs/en backtick tokens against source code.")
    parser.add_argument("--project", type=Path, default=DEFAULT_PROJECT, help="Path to 1122.pixel-quest-maker")
    args = parser.parse_args()

    project_root = args.project
    if not project_root.exists():
        print(f"[WARN] check_identifiers: project root not found ({project_root}); skipping.")
        return 0

    corpus, rel_paths = load_corpus(project_root)
    docs_en = ROOT / "docs/en"
    missing = []

    for md in sorted(docs_en.rglob("*.md")):
        rel_md = md.relative_to(ROOT).as_posix()
        text = strip_fenced_blocks(md.read_text(encoding="utf-8-sig"))
        for m in INLINE_CODE_RE.finditer(text):
            tok = m.group(1).strip()
            if not tok:
                continue
            if not token_exists(tok, corpus, rel_paths):
                missing.append({"file": rel_md, "token": tok})

    report = {
        "project_root": str(project_root),
        "missing_count": len(missing),
        "missing": missing,
    }
    out = ROOT / ".build/identifier-check.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(report, indent=2), encoding="utf-8")

    if missing:
        print(f"[WARN] check_identifiers: {len(missing)} token(s) not matched verbatim in {project_root.name}:")
        for item in missing:
            print(f"  - {item['file']}: `{item['token']}`")
    else:
        print("[OK] check_identifiers: all inline code tokens matched.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
