# Claudia-Gemini-Kit Master Index

Static GitHub Pages and repository knowledge base for **Claudia (#D97757)**, **Gemini Live (`gemini-live-1`)**, **Nano Banana 3**, **Google Flow**, **PhotoPea**, **Pompeii & Photopia** worlds, and **SLOPCORE / `claudia-kit`** workflows.

## Archive Extraction Layout
This ZIP archive is structured with all files at the **archive root** so extracting directly into a repository places `.nojekyll`, `INDEX.md`, `llms.txt`, `llms-full.txt`, `project.json`, `book.json`, `flow_bridge.py`, `live_director_bridge.py`, `md_loader.py`, `md/`, `sets/`, `modifiers/`, and `llm-txt/` straight at the repository root without an extra wrapper folder.

## Primary LLM & Discovery Files
- `llms.txt` — Standard concise LLM index linking to Markdown docs and full corpus.
- `llms-full.txt` — Consolidated full-text Markdown corpus across canon, cues, sets, modifiers, and workflow rules.
- `llm-txt/LLM.txt` — Detailed plain-text and structured LLM reference guide.
- `llm-txt/LLM-Full.txt` — Comprehensive plain-text reference containing full set works, cue playbooks, and pipeline rules.
- `llm-txt/d97757-canon-and-modifiers.txt` — Detailed plain-text specification of Claudia's `#D97757` visual constants, streak/clip rules, and prompt guardrails.
- `llm-txt/pompeii-photopia-sets-and-cues.txt` — Detailed plain-text reference for Pompeii and Photopia environments, cues, and modifiers.

## Configuration & Python Modules
- `project.json` — Project configuration with `worlds` (`pompeii`, `photopia`), `flow`, `models`, `live_api`, `budget`, and `gates`.
- `book.json` — Starter shot book with `sung`, `silent`, and `noface` shots mapped to Pompeii and Photopia.
- `flow_bridge.py` — Builds world-aware still prompts and Google Flow job plans from `project.json`.
- `live_director_bridge.py` — Configures `gemini-live-1` (`store: false`, inline frame delivery, reconnection awareness) and logs checkpoint/world/dry-run tool actions.
- `md_loader.py` — Loads `.md` set works, modifiers, and decisions into a structured context bundle.

## Markdown Rulebooks & Scene Files
- `md/claudia-canon-d97757.md` — Claudia constants, `#D97757` bang streak and star clip rules, and reference sheet URLs.
- `md/flow-nanobanana-cues.md` — Two-stage Nano Banana 3 still/edit and Google Flow motion/angle workflow cues.
- `md/pompeii-photopia-sets.md` — Pompeii and Photopia visual direction, motion notes, and `#D97757` contrast rules.
- `md/gemini-live-workflow.md` — Gemini Live orchestration, six human checkpoints, spend gates, and SLOPCORE / `claudia-kit` alignment.
- `sets/pompeii.md` — Detailed set specification for Pompeii (basalt ruins, colonnades, volcanic ash motes, golden-amber lighting).
- `sets/photopia.md` — Detailed set specification for Photopia (luminous light spaces, glass/prism refractions, layered depth planes).
- `modifiers/canon-and-style.md` — Standing modifiers for identity, `#D97757` color isolation, movement vs. posture, and spend gates.
- `modifiers/nano-banana-prompt-reminder.md` — Reminder and sectioned prompt template using the deployed GitHub Pages site (`https://digiguy.github.io/claudia-gemini-kit/`) vocabulary across Canon, Set Words, and Modifiers.
