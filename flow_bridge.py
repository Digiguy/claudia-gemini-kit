import json
from pathlib import Path
from typing import Any


def build_world_plan(
    project_path: str = "project.json",
    out_path: str = "build/flow_world_plan.json",
) -> dict[str, Any]:
    project = json.loads(Path(project_path).read_text(encoding="utf-8"))
    worlds = project.get("worlds", {})
    scenes = project.get("scenes", [])
    lead = project.get("lead", {})
    sheet_url = project.get("look", {}).get(
        "sheet", "https://claudia.gallery/kit/claudia-face-sheet.png"
    )

    planned_scenes = []
    for scene in scenes:
        world_id = scene.get("world", "pompeii")
        world_cfg = worlds.get(world_id, {})
        template = scene.get("flow_template") or world_cfg.get(
            "flow_template", "shot_explorer"
        )
        still_prompt = (
            f"A cinematic 35mm film still, {scene.get('framing', 'medium shot')}, "
            f"16:9 widescreen framing: {lead.get('canon', '')}, with no headset microphone "
            f"and no extra orange accents. Scene: {scene.get('action', '')} "
            f"Environment: {world_cfg.get('atmosphere', '')}. "
            f"Picture fills the whole frame edge to edge. "
            f"No text, no letters, no logos, no borders."
        )
        planned_scenes.append(
            {
                "scene_id": scene["id"],
                "world": world_id,
                "world_label": world_cfg.get("label", world_id),
                "title": scene.get("title", scene["id"]),
                "time_span": [scene.get("t0", 0.0), scene.get("t1", 0.0)],
                "lines": scene.get("lines", []),
                "stills_model": world_cfg.get("stills_model", "nano-banana-3"),
                "video_model": world_cfg.get("video_model", "seedance-2.5"),
                "reference_sheet": sheet_url,
                "still_prompt": still_prompt,
                "flow_job": {
                    "template": template,
                    "camera_rule": world_cfg.get("camera_default", "steady camera"),
                    "palette": world_cfg.get("palette", ["#D97757"]),
                },
            }
        )

    output = {
        "project": project.get("name", "claudia-gemini-kit"),
        "audio_engine": project.get("audio_source", {}).get("engine", "lyria"),
        "budget_cap_usd": project.get("budget", {}).get("max_usd", 25.0),
        "frozen": project.get("budget", {}).get("frozen", False),
        "scenes": planned_scenes,
    }

    out_file = Path(out_path)
    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(json.dumps(output, indent=2), encoding="utf-8")
    return output


if __name__ == "__main__":
    print(json.dumps(build_world_plan(), indent=2))
