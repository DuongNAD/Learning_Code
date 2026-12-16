---
name: learn-from-zero
description: Turn any subject the learner names into a full study track in this hub, from zero to advanced, using the existing tools (Sirius, Polaris, Aurora, Orion, Mira, Vega). Use when the learner says "học X từ số 0", "tạo lộ trình X", "tôi muốn học X", "learn X from zero", or pastes a roadmap/post and asks to study it. Works for any subject, technical or not.
---

# Learn a subject from zero

One entry point for the whole learning ecosystem. Follow the steps in order; each step names the tool that does the work. Polaris ships the tool-level version of this playbook as `polaris_guide { topic: "start" }` and the MCP prompt `new_course`; this file adds the hub's own rules (board, WIP, budget, file locations). Never build a parallel system: if a step is missing a tool, say so and do it by hand in the same files.

Learner-facing text is Vietnamese with correct diacritics, no emoji. Agent-facing files stay in English. Never write solution code for the learner's exercises (tutoring ladder in `AGENTS.md`). Hub root: `02_Learning_Knowledge` (`/Volumes/KINGSTON/02_Learning_Knowledge` on macOS, `D:/02_Learning_Knowledge` on Windows). Pass `hub` / `subject_dir` as absolute paths for the current OS.

## 1. Check the calendar and the board
1. `sirius_deadlines { hub }`. Warn about overdue items and anything under 72 hours before planning new study.
2. Count `### N.` sections under `## Active Projects` in `ACTIVE_LEARNING.md`. The WIP limit is 5, and the learner's real budget lives in `Roadmaps/MASTER_ROADMAP.md` section 0.
3. If the board is full or the budget cannot take another subject, do not activate silently. Offer, in one question: park a stalled subject, attach the topic as a module of an existing subject (as `Machine_Learning/10_Inference_Systems` did), or start after a named date.

## 2. Short interview
Ask at most four questions in one round, only those the request does not answer:
- the goal and why (job, exam, project, curiosity), and what "done" looks like;
- current level (never heard of it / used it / can build with it);
- real hours per week and any deadline;
- tools or hardware available, if the subject needs them.
Read `polaris_profile { hub }` for methods, slots and the review engine instead of asking.

## 3. Folder and brief
1. Look for existing material first with `ssd_search` or `smart-drive search "<topic>"` (never a recursive scan). Local course files become `course` sources.
2. Choose `subject_dir`: a new `<Subject>/` in the hub, or `<Existing>/<NN_Topic>/` when attaching to a subject.
3. `polaris_start { subject_dir, brief }`. Every outcome needs a measurable `check`. Set `roadmapPath` to `ROADMAP.md` only if the folder has no learner-written ROADMAP.md; otherwise `polaris/ROADMAP.polaris.md`.

## 4. Sources and facts
1. Register local files first, then search: `polaris_research { subject_dir, queries }`. Show the shortlist with reasons and wait for approval unless the learner said to go ahead (Polaris review gate).
2. `polaris_source_add`, then `polaris_capture { full: true }`. If a PDF capture stays at abstract size, cite `Abstract` or a section you can read, or use the local file; never cite a page you did not see.
3. Read the captures and add facts with `polaris_fact_add`. Each fact needs a real locator (`lines 4-7`, `Sec. 3.1`, `[p. 4]`, `02:13`). Claims with real quantities need `crossCheck` or the `unverified` label; prefer rewording without the number when the number is not the point.

## 5. Roadmap
1. Design modules from zero to the learner's goal: each module 3-6 hours, `depends` forming a DAG, total hours matching `hoursPerWeek` x weeks.
2. Per module: `why`, 2+ `outputs` tagged `[O1]`, `core` bullets citing fact IDs, 1+ misconception (`wrong`, `why`, `fix`), `materials` whose minutes fit the hours, `practice.warmup/core/challenge` each with `task`, `minutes`, `dod`, 4+ `selfCheck` with `level` in `remember | explain | predict | apply` (at least one `predict` when code is involved), and `checkpoint`.
3. Avoid absolute words ("luôn", "100%", "tuyệt đối"); the overclaim gate rejects them.
4. `polaris_roadmap_save`, then `polaris_check` until it reports 0 errors. A schema error saves nothing, so fix and resend. The renderer prefixes the title with "Lộ trình"; do not repeat it in `title`.

## 6. Calendar and tasks
1. Only if the profile slots match the learner's real week (`polaris_profile`), run `polaris_schedule { subject_dir, hub, days }` and `polaris_tasks_sync { subject_dir }`. If slots are wrong, ask for the real days and minutes and update the profile first. Polaris caps each week at the brief's `hoursPerWeek`; pass `days` (for example `["Wed", "Sat"]`, the days given to this subject in `Roadmaps/MASTER_ROADMAP.md` section 0) so it does not take slots that belong to other subjects. Never shrink the profile slots to force a schedule.
2. Add the subject to `ACTIVE_LEARNING.md` `## Active Projects` with the exact keys `- Directory:`, `- Tasks:`, `- Roadmap:`, `- Milestone:`, `- Checkpoint:`, `- Next Action:`, `- Deadline:`, `- Priority:` (parsed by `pick_today.py`), and mirror it in `INDEX.md` section 4. An attached module updates its parent's `Milestone` instead.

## 7. Study material per lesson (when the learner starts a module)
- Slides: `polaris_export_course`, then Aurora (`aurora_create_course`, one `aurora_create_deck` per lesson, `aurora_audit`, `aurora_screenshot`).
- Practice with real tests: `orion_new_lab` from the module's practice tiers (TODO skeletons only), then the learner runs predict -> `orion_run`.
- Algorithms and code to watch: `mira_record` -> `mira_build` on the real file.
- Non-technical subjects use the same pipeline; practice tiers become written or hands-on exercises with a checkable DoD, and Orion/Mira are skipped.

## 8. Memory and the daily loop
- After a lesson: `polaris_lesson_done` (self-check questions go to the Vega inbox), then `vega_sync` and `vega_session` for review.
- Each study day: `sirius_today`, `sirius_start` / `sirius_stop`. Sunday: `sirius_week { write: true }` and update `ACTIVE_LEARNING.md` (tick done items, refresh `Next Action`).
- Mistakes: `polaris_errorlog_add` so they reach Vega.

## 9. Finish
- After file changes, re-index the folder: `ssd_update_index { directory: subject_dir }`.
- Tell the learner in Vietnamese: where the ROADMAP.md is, the first session (date, minutes, first concrete action), and what was not done. Do not commit unless asked.
