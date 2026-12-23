---
title: Producer Flow Notes — Terminology, Stems & Bridge Glossary
kit: GeminiClaudiaKit
root: .GeminIChat/GeminiClaudiaKit
official_canon: false
country: Canada
Tags: [producer-notes, terminology, stems, gemini-claudia-kit, canada-only, workflow-infographic]
---

# Producer Flow Notes: Terminology, Stems & Bridge Glossary

Part of the **GeminiClaudiaKit** workflow of apps under `.GeminIChat/GeminiClaudiaKit`, this document provides the shared reference for handoffs across **#GoogleFlow**, **Google Flow Music / Lyria**, **ProducerAI**, **Nano Banana 3**, **Pomelli**, **NotebookLM**, and **Google Colab** (`flowAppBridge.ipynb`). All entries keep `official_canon: false` for derivative assets and strictly honor the **Canada-only** location guardrail (zero provinces, regions, cities, coordinates, or addresses).

## Workflow Infographic: Apps, File Transfers & Turn Steps

```text
+-----------------------+       INDEX.md & specs       +-----------------------+
| Google Drive          |----------------------------->| NotebookLM            |
| (.GeminIChat/INDEX.md)|<-----------------------------| (Act/Ch Treatments)   |
+-----------------------+   grounded notes & markers   +-----------------------+
            |                                                      |
            |  Turn 1: Lock kit specs, palette & markers          |
            v                                                      v
+-----------------------+       plates & cutouts       +-----------------------+
| Pomelli               |----------------------------->| Nano Banana 3         |
| (#141416/#18181B,     |<-----------------------------| (cel_noir_30pack,     |
|  #E04836, #D97757)    |   layered/8K Ingredients     |  turnarounds)         |
+-----------------------+                              +-----------------------+
            |                                                      |
            |  Turn 2: Spot & assemble 6-min / 3-act / 6-ch cut    |
            v                                                      v
+-----------------------+     rough cut / timecodes      +-----------------------+
| #GoogleFlow           |----------------------------->| Flow Music / Lyria    |
| (flow.google.com)     |<-----------------------------| & ProducerAI          |
+-----------------------+   Bus1..Bus4 stems & beds      +-----------------------+
            |                                                      |
            |  Turn 3: Manual export/drop into staging inbox     |
            v                                                      v
+-----------------------+    bridge_manifest.json        +-----------------------+
| Google Colab          |----------------------------->| NLE / Google Neon     |
| (flowAppBridge.ipynb) |   SHA-256 & ledger rows      | (Conform & Master)    |
+-----------------------+                              +-----------------------+
```

### Turn-by-Turn Transfer Steps
1. **Turn 1 — Ground & Lock (`Drive` ↔ `NotebookLM` / `Pomelli` ↔ `Nano Banana 3`):** Pull `.GeminIChat/INDEX.md` and `GC_trait.md`, enforce the charcoal/crimson/amber palette lock, and export layered character plates/Ingredients.
2. **Turn 2 — Spot & Score (`#GoogleFlow` ↔ `Flow Music / Lyria` & `ProducerAI`):** Pass timecoded chapter markers and rough animatic cues to Lyria/Flow Music/ProducerAI; export instrumental beds and stems (`Bus1_Bed`–`Bus4_Tail`).
3. **Turn 3 — Stage & Hash (Manual Exports → Google Colab):** Drop browser exports into the staging folder; `flowAppBridge.ipynb` validates schemas, computes `SHA-256` hashes, and writes `bridge_manifest.json`.
4. **Turn 4 — Conform & Stamp (Colab Manifest → NLE / Google Neon → `Provenance_Ledger`):** Mix buses, duck `[SNARK_FLAG]` (`VERIFIED: false`) VO pockets, record SynthID notes, and append `official_canon: false` rows to `Release_Ledger.md`.

## 1. Canon, Provenance & Guardrail Terms
* **Canon Base vs. Gallery:** The 11-film external baseline (`claudia.gallery`) stays strictly separated from independent/derivative work staged under `.GeminIChat/GeminiClaudiaKit/Gallery/`.
* **Orbit / Outside-Orbit (`H1`–`H3`):** Provenance tiers used in `Provenance_Ledger/Release_Ledger.md` to separate independent forks/derivatives from third-party Slopcore channels without piggybacking `"Official"` or `"SlopCore"` labels.
* **`official_canon: false`:** Mandatory metadata flag on every Flow, Lyria, ProducerAI, and Colab-bridged asset produced in this kit.
* **`[SNARK_FLAG]` / `VERIFIED: false`:** Tag for unverified archive/snark lines rendered as post-landing Gen X VO stingers rather than asserted facts.
* **Palette Lock:** Visual guardrail enforcing `#141416` / `#18181B` charcoal, `#E04836` crimson, and `#D97757` amber via **Pomelli** to block green/jailbreak drift.

## 2. Surfaces & Bridge Mechanics
* **#GoogleFlow (`flow.google.com`):** Visual/video assembly, Ingredients, and Scenebuilder tier; treated as a manual/handoff surface in this session.
* **Lyria & Flow Music (`flowmusic.app`):** Google's music-generation model family and consumer app; **ProducerAI** sits alongside it as a Labs workspace rather than a live plug-in panel inside Flow's UI controls.
* **CDP / `stdio` MCP (`chrome-devtools-mcp`, `flow-music-mcp`):** Local browser-automation bridges (Chrome DevTools Protocol + Model Context Protocol) that run on a client machine—not inside this hosted chat.
* **Colab Staging Bridge (`flowAppBridge.ipynb`):** Drive-mounted Python utility for unpacking exports, hashing files (`SHA-256`), validating schemas, and writing `bridge_manifest.json`—not a live session hijacker.
* **Sidecar Import Prompt:** Paste-ready manifest pointing to `.GeminIChat/INDEX.md`, kit docs, timecodes, and bus rules when moving assets between surfaces.

## 3. Stem Buses & Jingle-House Round-Trip
| Bus / Term | Role in Cut | Handoff / Mix Rule |
| :--- | :--- | :--- |
| **Bus 1 — Bed (`Bus1_Bed`)** | Instrumental groove, synths, sub-bass, room tone | Generate rights-safe instrumentals first/sidecar; keep free of unauthorized vocals. |
| **Bus 2 — Hits & Foley (`Bus2_HitsFoley`)** | Brass stingers, footsteps, vault/impact cues | Spot against `#GoogleFlow` timecodes and landing frames. |
| **Bus 3 — VO & Snark (`Bus3_VOSnark`)** | Narration and `[SNARK_FLAG]` landing lines | Isolate dry; duck `Bus1_Bed` on impact so stingers stay legible. |
| **Bus 4 — Ident & Tail (`Bus4_Tail`)** | Chapter stings, ledger slates, clean end tails | Preserve decay/tail for NLE or downstream **Google Neon** conform. |
| **Spotting Pass vs. Conform** | Temp video/timecode lock vs. final stem mix | Use Flow-first spotting only for cue alignment; conform stems before final bounce. |
| **Stem Manifest / Hash Lock** | Sidecar record of filenames, sizes, and `SHA-256` | Prevents silent drift during manual browser downloads and re-imports. |

## 4. Quick Naming & File Hygiene
* **Bus-prefixed exports:** `C01_Bus1_Bed_180s_v01.wav`, `C01_Bus3_VOSnark_dry_v01.wav`.
* **Country-only tag:** `country: Canada` (never attach street, city, regional, or coordinate tags).
* **Watermark hygiene:** Note **SynthID** / provenance handling in `Release_Ledger.md` on every bounce.
