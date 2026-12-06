# HARNESS — how Soccer 365 improves itself (owner 6 Dec 2026)
Method borrowed from **Harness²** (Google Research, github.com/google-research/harness2, Apache-2.0, paper arXiv 2610.14224):
keep the model fixed, improve the *system around it*, by trying several versions of the same job, comparing them, keeping the best and saving the lesson.

## Our 8 harness components (what may be edited)
| Harness² component | Ours |
|---|---|
| System prompt | `.claude/skills/soccer365-episode/SKILL.md`, `HANDOFF.md` |
| Guardrails | `post_gate.py`, `script_gate.py`, `qa.py`, `voicecheck.py`, `novelty.py` |
| Memory | `CHECKLIST.md` (owner corrections), **`LESSONS.md`** (probe evidence) |
| Tool guidance | `SOUND_BIBLE.md`, `SOCIAL_COPY.md`, `sfx/el/INDEX.md` |
| Subagents | none by default (owner: no spawning unless asked) |
| Skills | `soccer365-episode` |
| Scripts | `render_par.sh`, `snap.js`, `probe.py`, `add_cover.sh`, `cast/cut_body.py` |
| Plugins | the SendUserFile post_gate hook |

## Task level: Propose → Probe → Compose (every episode from Ep59)
1. **Propose**: for the 3 beats that decide retention (**hook**, **peak** gag, **ending**), write ≥3 genuinely different variants each in `spec.json` → `probes`.
   Different = another gag, angle or timing, not a recolour.
2. **Probe**: build all variants in `scene.html` behind `?v=beat:ID` (default = adopted), then `python3 toon2/probe.py epNN` → `epNN/qa/probe_<beat>.jpg`, one row per variant.
   Look at the rows and score each 1–10 on the rubric: **funny, surprise, clear** (a stranger gets it with the sound off), **share** (would you send it to a friend).
3. **Compose**: adopt the best scorer per beat (`adopted` + `why`). If two variants each win on different items, merge them into a new variant and probe it once more.
4. `script_gate.py` blocks the episode if probes are missing, under-scored, or the adopted variant is not the best.

## Harnessing level: lessons that carry forward
After every episode add `## EpNN` to `LESSONS.md`, Harness² format:
- **cue**: when does this apply
- **lesson**: what to do
- **evidence**: what the probe or the render showed (not an opinion)
- **confidence**: high / medium / low
Before writing the next episode's probes, read LESSONS.md and use the cues. A lesson that the owner's feedback or real stats (Metricool/vidIQ) contradict is struck through, not deleted.

## Harness² itself
Installed for reference at `/home/user/google-research/harness2` (a session-local clone, gone with the container). Its offline demo runs (`harness2-demo --k 2`: 2 tasks, 28 executions, lessons written).
Real runs need Google Cloud Vertex AI model access (paid) and are built for its own benchmarks (JobBench, LAB, WorkBuddy), not video. Not wired into the pipeline unless the owner pays for Vertex.
