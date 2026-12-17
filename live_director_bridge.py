import json
from pathlib import Path
from typing import Any


LIVE_TOOL_DECLARATIONS: list[dict[str, Any]] = [
    {
        "name": "set_checkpoint_gate",
        "description": "Record explicit human approval for a Claudia workflow gate.",
        "parameters": {
            "type": "OBJECT",
            "properties": {
                "gate": {
                    "type": "STRING",
                    "enum": [
                        "song_picked_by_ear",
                        "face_approved",
                        "board_approved",
                        "prompts_approved",
                        "v1_approved",
                    ],
                },
                "approved": {"type": "BOOLEAN"},
                "note": {"type": "STRING"},
            },
            "required": ["gate", "approved"],
        },
    },
    {
        "name": "assign_scene_world",
        "description": "Assign a scene to the pompeii or photopia world profile and Flow template.",
        "parameters": {
            "type": "OBJECT",
            "properties": {
                "scene_id": {"type": "STRING"},
                "world": {"type": "STRING", "enum": ["pompeii", "photopia"]},
                "flow_template": {
                    "type": "STRING",
                    "enum": ["create_character", "shot_explorer", "wigglegram"],
                },
            },
            "required": ["scene_id", "world"],
        },
    },
    {
        "name": "queue_dry_run_check",
        "description": "Queue a zero-spend lint or dry-run check on the shot book.",
        "parameters": {
            "type": "OBJECT",
            "properties": {
                "check_type": {
                    "type": "STRING",
                    "enum": ["shotbook_lint", "run_dry_run", "sync_check"],
                },
                "max_usd": {"type": "NUMBER"},
            },
            "required": ["check_type"],
        },
    },
]


def build_live_session_config(project_path: str = "project.json") -> dict[str, Any]:
    project = json.loads(Path(project_path).read_text(encoding="utf-8"))
    lead = project.get("lead", {})
    budget = project.get("budget", {})
    return {
        "model": "gemini-live-1",
        "transport": "live_interactions_webrtc_or_ws",
        "store": False,
        "media_delivery": "inline_base64_jpeg_at_1fps_max",
        "reconnect_handling": ["interaction.requires_reconnection", "GoAway"],
        "system_instruction": (
            "You are the live production co-pilot for claudia-gemini-kit. "
            "Protect Claudia's visual constants (late-twenties adult framing, "
            "glossy black blunt bob with straight bangs, single #D97757 clay-orange "
            "streak on viewer's left, small flat #D97757 eight-pointed star hair clip "
            "above left ear, no extra orange or unrequested props). "
            "Never approve paid video/image spend on silence; require explicit gate "
            f"confirmation and respect the budget cap of ${budget.get('max_usd', 25.0):.2f} USD. "
            f"Lead canon reference: {lead.get('canon', '')}"
        ),
        "tools": LIVE_TOOL_DECLARATIONS,
    }


if __name__ == "__main__":
    print(json.dumps(build_live_session_config(), indent=2))
