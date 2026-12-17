import json
from pathlib import Path
from typing import Any


def load_markdown_bundle(base_dir: str = ".") -> dict[str, str]:
    root = Path(base_dir)
    candidates = {
        "index": root / "INDEX.md",
        "canon_modifiers": root / "md" / "claudia-canon-d97757.md",
        "cues": root / "md" / "flow-nanobanana-cues.md",
        "sets_overview": root / "md" / "pompeii-photopia-sets.md",
        "live_workflow": root / "md" / "gemini-live-workflow.md",
        "set_pompeii": root / "sets" / "pompeii.md",
        "set_photopia": root / "sets" / "photopia.md",
        "standing_modifiers": root / "modifiers" / "canon-and-style.md",
    }
    bundle: dict[str, str] = {}
    for key, path in candidates.items():
        if path.exists():
            bundle[key] = path.read_text(encoding="utf-8").strip()
    return bundle


def attach_md_to_project(
    project_path: str = "project.json",
    base_dir: str = ".",
    out_path: str = "build/live_context_bundle.json",
) -> dict[str, Any]:
    project = json.loads(Path(project_path).read_text(encoding="utf-8"))
    md_bundle = load_markdown_bundle(base_dir)
    context_payload = {
        "project": project.get("name", "claudia-gemini-kit"),
        "loaded_md_keys": list(md_bundle.keys()),
        "markdown_sources": md_bundle,
        "enforced_gates": project.get("gates", {}),
        "budget": project.get("budget", {}),
    }
    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(context_payload, indent=2), encoding="utf-8")
    return context_payload


if __name__ == "__main__":
    print(json.dumps(attach_md_to_project(), indent=2))
