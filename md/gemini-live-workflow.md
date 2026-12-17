# Gemini Live & Kit Workflow

## Orchestration & Checkpoints
- **Gemini Live (`gemini-live-1`):** Supports real-time voice and inline frame critique plus structured tool calls (`set_checkpoint_gate`, `assign_scene_world`, `queue_dry_run_check`), with `store: false` and reconnection handling (`interaction.requires_reconnection` / `GoAway`).
- **Human Checkpoints:** Silence never approves paid generation; require explicit human sign-off on song selection by ear, face/canon approval, storyboard/board review, spend/prompt approval, and v1 review.
- **Deterministic Kit & Repo State:** Pair creative planning with `claudia-kit` timing/sync/cut steps, spend caps (`budget.frozen` / `max_usd`), and GitHub repository version control.
