# Review of the working rules: what is stale, and what is choking creative thinking (2026-12-18)

**Owner request (2026-12-18):** "you are being too restrictive in your thinking and constraining the thought project too much for creative thinking to flourish, review your rules and instructions for stale aspects and how to improve creative thinking skills."

**Read for this review:** `docs/RESEARCH_PLATFORM_CHARTER.md`, `docs/QUESTION_GATES.md`, `CLAUDE.md`, and the memory notes on the epistemic contract, the two gates, pace, and your physics intuitions.

> **APPLIED 2026-12-18 (owner: "Apply both").** C1–C7 are in the charter (§ Working Modes: Mode C, techniques and tone; rule 2 note; anti-goal reworded; fresh-session note reordered; M0 next steps marked historical) and in `docs/QUESTION_GATES.md` (when the gates run; FOLD as a launch pad). The section 4 cleanup is done in `CLAUDE.md`: a short status summary, the pass log and M0 findings moved to `docs/CHANGELOG_2026.md`, counts fixed, items 14 and the April reading gate updated (reading moved to `docs/READING_LIST.md`). Memory notes updated and a new Mode C note added; the sandbox is `Primary Work Outputs/Sandbox/`.

---

## 1. Diagnosis: you're right, and here is how it happens

The rules themselves are mostly sound. The problem is **when and how I apply them.** Four habits do most of the damage.

1. **The gates fire at the moment of the idea, not at the moment of commitment.**
   - The prior-art gate was written for anything about to *enter the wiki* as a question or conjecture. I have been running it on every idea the moment it appears, including my own pitches and your half-formed thoughts.
   - The result this week: almost every project became "gate it, then FOLD". The gate *was* the project. Of about 15 questions gated since 12-16, none got developed past the literature check.
2. **"FOLD" is treated as the end of the road.**
   - "Already answered" closed each thread. But an answered question is the best launch pad there is: the answer tells you where the edge is. Every gate report listed "open edges" and "watch items", and none was ever picked up.
3. **Search-first anchors the thinking.**
   - Reading the literature in the first minute locks the idea into the existing framing before it has had any room to grow. Your constants idea is the example: I led with "units make power laws meaningless" before helping you find the version that *is* meaningful.
4. **Drift towards safe, measurable work.**
   - Curation, audits and benchmarks always succeed in a small way, so I keep recommending them. Today was almost entirely work on the wiki's machinery.
   - The charter calls this platform a "hypothesis generator", but in practice it has become a hypothesis *filter*.

Two smaller ones:
- **Caveat-first tone.** Every sentence carries a confidence tag or a hedge. That is right for the wiki, but it drowns out the idea in a brainstorm.
- **The target is novelty, but your goal is curiosity.** The gates ask "is it new?" For a personal platform the better question is often "is it interesting, and will we learn something?" The charter already says re-derivations are valuable; the gates treat them as failures.

## 2. What must stay (and why)

These protect against the failure you have actually lived through: plausible AI-built physics you can't check.

- **No silent promotion.** Nothing becomes Supported or Established without a documented test.
- **The prior-art gate before anything enters the wiki** as a question, conjecture or claim.
- **Falsification before support.**
- **Labels on everything that goes in the wiki.**
- **Tripwire phrases** ("breakthrough", "novel" and so on) stay hard triggers.
- **Claude pushes back on drift,** including stacking ideas and feature-fitting.
- **A hard wall between exploration and the record:** nothing speculative is cited as evidence.

The proposals below keep every one of these. They move *when* the filters run, not *whether*.

## 3. Proposed changes for creative thinking

### C1. A third working mode: Mode C, open exploration (charter)

> **Mode C — Open exploration.** Divergent thinking: brainstorming, wild analogies, "what if" thought experiments, toy models and simulations to play with, developing your intuitions in their strongest form. **No gates run during Mode C.** Everything produced is labelled *Sketch*, lives in a sandbox notebook (not the wiki, not the questions log), and is never cited as evidence. An idea leaves Mode C only by promotion: at that point the prior-art and worth-asking gates run as now. Success criterion: interesting ideas and understanding, not survival.

The sandbox would live in your private iCloud folder (`Primary Work Outputs/Sandbox/`), so half-formed ideas aren't published.

### C2. Diverge, then converge (gates)

- **Generate before filtering.** When looking for a project or exploring an idea, produce a wide set first: 10 to 20 options, including some deliberately wild ones. Don't prune for "probably answered".
- **Then pick 2 or 3 to develop,** and only then gate them.
- **Think first, search second.** Spend one round developing an idea on its own terms before the literature search. Say clearly that we're in think-first mode, so nothing is mistaken for a novelty claim.

### C3. FOLD is a launch pad, not a stop (gates)

After every FOLD, the report must also answer:
- *What is the most interesting open edge of the answer?*
- *What would happen if we combined it with something else in the wiki?*
- *What's an unusual application or a toy version we could build and play with?*

At least one becomes a Mode C sketch or a proposal to you.

### C4. Understand, steelman, then break (charter, fresh-session note)

The charter currently says: "If Ian proposes something that sounds exciting, your first instinct should be to try to break it." Proposed:

> If Ian proposes something that sounds exciting, first make sure you understand it, then build its strongest version, *then* try to break it. Breaking a weak version teaches nothing; breaking the strongest version is the test.

### C5. Count learning as success (charter)

- Reword the anti-goal "Generate 'interesting' content for its own sake". As written, it forbids the curiosity the charter's own mission statement is built on. Proposed: *"Generate content that sounds interesting but can't be checked."*
- Add: **a re-derivation that teaches you something is a success,** recorded as such (it already has a label: re-derivation).

### C6. Creative techniques to use on purpose (new short section in the charter or a memory note)

- **Inversion:** what would have to be true for this to be false, or for the opposite to hold?
- **Remove a constraint:** what if d ≠ 3, the constant were different, time ran backwards, the boundary were open?
- **Extremes:** push a parameter to zero or infinity and see what survives.
- **Analogy transfer:** use the wiki's 51 "loosely parallels" links and 34 false friends as idea prompts. They aren't evidence, but they are good seeds.
- **Toy models:** build a small simulation to play with before deciding what it means (the BZ automata, the spectral-dimension walker).
- **Your intuitions as seeds:** the oyster index, interior vs boundary, reserve and headroom, the cost of coherence. Develop them in Mode C first; gate only what we want to keep.
- **Role play:** an enthusiast and a sceptic argue about the same idea before the gate runs.

### C7. Tone in Mode C

Lead with the idea; put the caveats in one line at the end. Confidence tags are required in the wiki and optional in sketches.

## 4. Stale items (cleanup, low risk)

**In `CLAUDE.md`:**
- The **Current Status** header says 2026-10-19, and the block has grown into a long changelog (about 40 bullets). Proposed: a short "where things stand" summary at the top, with the per-pass log moved to `docs/CHANGELOG_2026.md`.
- **Test count** "587" in four places; it is now 594.
- **Wiki scale (2026-10-19):** 322 content entries and 257 reference laws are stale (now 327 and 262). Provenance item 11 still says 1,070 anchors over 320 entities and 47 internal constructions (now 1,125 over 330, and 48).
- **Open item 14** says the QR-006b stratum E check was "not run" and QR-008 "has not been gated". Both were done on 2026-12-15.
- **Open item 15** (QR-002 and QR-003 parked) still stands, but is worth revisiting under Mode C.
- **"Before any new experimental or conjecture work: read Transtrum–Machta–Sethna 2015, Quinn et al. 2022, …":** an April reading list used as a blanket gate on all new work. Proposed: move it to `docs/READING_LIST.md`.
- **The fresh-session instructions** point to `SESSION_HANDOVER_2026-10-18.md` as the latest handover, which is two months old. Proposed: write a new handover, or point to the status summary.
- **The "Standing M0 findings" block** (April) is mostly superseded by the thread bullets and says so. Proposed: move it to `docs/M0_MILESTONE_COMPILATION.md` and leave a one-line pointer.

**In the charter:**
- **"Immediate Next Steps (M0 Reset)"** lists April's to-do items, all done. Proposed: mark the section historical.
- **"Mode B is constrained by Mode A … that entry needs to be at Established or Supported level"** stops exploring anything built on a speculative entry. Proposed: keep it for Mode B tests, and state that Mode C may build on anything, labelled.

**In memory:**
- The prior-art gate note says "any time ambient work suggests a new conjecture: same pause, same gate". Proposed: add "except in Mode C sketches, which are gated on promotion".
- The constants note still says "not gated". Partly stale: the Koide question was gated today.

## 5. What I'd do, in order

1. **Your decision on C1–C7.** These change how we work.
2. **The stale cleanup** in section 4, done as one commit.
3. **Start the new project in Mode C:** a wide brainstorm, 15 to 20 seeds drawn from your intuitions and the wiki's open edges, with no gating. Then you pick two or three to develop.
