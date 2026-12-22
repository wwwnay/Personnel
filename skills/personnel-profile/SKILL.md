---
name: personnel-profile
description: "Personal AI profile (个人 AI 档案): load the user's stable work habits, authorization boundaries, communication style, tools and curated skills from the Personnel repo. Use at the start of a new session, when the user says 按我的习惯 / 我的档案, or before deciding whether an action needs confirmation."
---

# Personnel Profile

This skill is the discovery hook for the user's personal AI dossier. The files are the
source of truth; do not treat a summary of this skill as a substitute for reading them.

## Load

1. Read `~/Personnel/AGENTS.md` (the user-global entry installed by `bin/install.sh`).
   If that path is missing, look for the Personnel repo the user named; do not guess.
2. For any non-trivial task, read:
   - `~/Personnel/core/boundaries.md` — what is allowed without asking
   - `~/Personnel/core/working-style.md` — how the user wants work done
   - `~/Personnel/core/communication.md` — how to reply
3. Read `~/Personnel/skills/manifest.json` when choosing a skill for the task.
   If a listed skill applies, load its `SKILL.md` before acting.

## Apply

- Treat the dossier as the user's standing preferences. Direct instructions in the
  current conversation and system / platform rules take precedence.
- Do not recite the profile back to the user; quietly apply it and get to work.
- If the task needs an action listed as "confirm first" in `boundaries.md`, stop and
  ask with the options and your recommendation. If this session disables approval
  prompts, do only the safe part and hand over the commands to confirm manually.
- If you learn a stable new preference or boundary, offer to write it back to the
  dossier (see `prompts/handoff.md`); never store secrets or session transcripts.

