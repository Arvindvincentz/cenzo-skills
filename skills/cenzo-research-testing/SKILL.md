---
name: cenzo-research-testing
description: Evaluating design with evidence — Nielsen's 10 heuristics, usability test protocol and scripts, sample sizes, task metrics (success, time, error, SUS), analytics event design, funnel analysis, A/B testing rules and statistical traps, and how to turn findings into prioritised fixes. Use for audits, reviews, test plans, or deciding what to measure.
version: 1.0
applies_to: ["web", "mobile app", "desktop", "design review"]
pairs_with: ["cenzo-visual-hierarchy", "cenzo-accessibility", "cenzo-flows-onboarding", "cenzo-persuasion-ethics"]
---

# Research & Testing

Opinions are cheap; **the cheapest evidence is a 5-person test and an instrumented funnel.** The point of research is not to validate your design but to find where your model of the user is wrong.

---

## 1. Heuristic Evaluation (Nielsen's 10)

| # | Heuristic | Typical failure |
|---|---|---|
| 1 | Visibility of system status | no loading/“saved” feedback; silent state change |
| 2 | Match to the real world | internal jargon, DB field names, wrong units |
| 3 | User control & freedom | no undo, no cancel, no back, hijacked back |
| 4 | Consistency & standards | same action, two labels; platform idioms ignored |
| 5 | Error prevention | destructive without confirm; free-text where a select belongs |
| 6 | Recognition over recall | must remember a code, a previous value, a filter |
| 7 | Flexibility & efficiency | no keyboard path, no bulk action, no saved view |
| 8 | Aesthetic & minimalist design | competing focal elements, decorative noise |
| 9 | Help recover from errors | "Invalid input", stack traces, data lost |
| 10 | Help & documentation | no contextual help; help is a separate site |

Run each screen through all ten; record: heuristic, evidence (screenshot), severity (1 cosmetic – 4 catastrophic).

**Severity scale:** 4 blocks task completion, 3 major friction with workaround, 2 minor friction, 1 cosmetic.

---

## 2. Usability Test Protocol

- **5 users per round** finds ~85% of usability problems in a single homogeneous group. Run 2–3 rounds rather than one big one.
- **Speak-aloud, task-based.** Never ask "do you like it"; ask them to *do* something.
- **Write tasks as goals, not instructions:** "You want to add a teammate to your project. Show me how you'd do that." Not "Click Settings then Members".
- **Do not help.** Silence is data. If they're stuck >2 minutes, note it and move on.
- **Recruit for the real segment** (role, frequency, device), not friends.
- **Moderated 30–45 min, 5–8 tasks**, recorded with timestamps. Unmoderated tools work for volume, not for *why*.

**Test script skeleton**

```
1. Warm-up (2 min) — role, last time they did this task
2. Context questions (3 min) — current tools, workarounds
3. Tasks (25 min) — 5–8, each: goal, success criterion, follow-up "what were you thinking?"
4. Debrief (5 min) — "what was hardest? what did you expect that didn't happen?"
```

**Capture per task:** success (unaided / aided / failed), time on task, error count, path taken, quotes, moment of confusion (timestamp).

---

## 3. Metrics

| Layer | Metrics |
|---|---|
| **Task** | success rate, time on task, error rate, clicks/steps, SUS (68 = average), SEQ (single ease question 1–7) |
| **Behaviour** | funnel step conversion, drop-off per step, feature adoption, repeat usage, search usage, rage clicks, dead clicks |
| **Retention** | D1/D7/D30, session-2 return, activation rate, churn reason |
| **Quality** | support tickets / 1k sessions, refunds, NPS/CSAT delta, accessibility defects |
| **Performance** | LCP, INP, CLS, crash-free sessions |

Rules:

- **One primary metric + one guardrail** per surface. More than that and nobody can act.
- Metrics without a **kill criterion** are decoration: "if guardrail regresses past X, the pattern ships off".
- Never report a metric whose event could be misfiring. Validate the event first (see §4).

---

## 4. Analytics Event Design

- **Name:** `object_action` (`project_created`, `checkout_started`). Past tense for things that happened.
- **Properties (always):** surface/view id, tier, user bucket, experiment variant, platform, locale.
- **Never** log PII, secrets, raw input values, or full URLs with query strings.
- Instrument the **three moments** of every loop: open, resolve, abandon.
- Track **intent → attempt → success → failure**, not just clicks. A click is not an outcome.
- Funnel = ordered steps with the same session/user key; verify with a known-good path before trusting the drop-off.
- **Definition docs**: one line per event saying exactly what it means, so two teams don't disagree in month three.

---

## 5. A/B Testing

- **Hypothesis first:** "If we X, then metric Y moves because Z." No hypothesis, no test.
- **One primary metric**, decided in advance; guardrails declared. Peeking at results and stopping when it looks good inflates false positives massively.
- **Sample size** from a power calculation (α=0.05, power=0.8, MDE). Small effects need large n; do the maths before launch, not after.
- **Run full weeks** (2+) to absorb day-of-week effects; don't stop on day 3.
- **Novelty and primacy effects** distort early results — expect them for changes to habitual surfaces.
- **Segment after, don't hunt:** slicing until something is significant is p-hacking.
- **Practical significance ≠ statistical:** a 0.3% lift that annoys 5% of users is a loss.
- Prefer **sequential/switchback** designs for anything with network effects or shared inventory.
- If you can't test safely (money, legal, tiny traffic), use a **holdout** or staged rollout with a documented rollback trigger.

---

## 6. Other Methods (cheap → expensive)

| Method | n | Answers | Cost |
|---|---|---|---|
| Heuristic review | 2 reviewers | obvious violations | hours |
| 5-second test | 20–50 unmoderated | first impression, hierarchy | low |
| First-click test | 20–50 | is the primary discoverable | low |
| Tree test / card sort | 20–50 | IA and labels | low |
| Moderated usability | 5–8 | why it fails | medium |
| Diary study | 8–15 over weeks | real context, habits | high |
| Analytics/funnel review | — | where it fails at scale | low |
| A/B test | power-dependent | which variant wins | medium |

Use **two methods that disagree** — the disagreement is where the real insight lives.

---

## 7. From Findings to Fixes

1. **Cluster** findings by root cause, not by screen.
2. **Severity × frequency** matrix: fix catastrophic-rare immediately, ignore cosmetic-rare.
3. **Fix the model, not the symptom.** Three people missing the same CTA is a hierarchy problem, not a copy problem.
4. **Write the fix as a testable change** with its metric and its kill criterion.
5. **Re-test the same tasks** after the fix; a fix that isn't re-tested is a hypothesis.
6. Keep a **decision log**: what you changed, what you expected, what happened.

---

## 8. Worked Audits

Two reviews of the same 12-point set, one per direction of failure. The point of the pair: **the dial decides whether a surface needs more pressure or less.** 17a is under-constrained (L2 done badly), 17b is over-built (L2 mechanics on an L1 product).

### 8a — Mobile media feed, L2 (fails 8 of 12)

**Before:** 68% black scrim, 12px close at 3.1:1 contrast top-right, full-bleed autoplay, infinite scroll, paywall mid-article, no skeleton, streak in a 9px corner chip, saturated "Go Premium" pill at max salience, no metrics, no kill criteria.

| Check | Result |
|---|---|
| 1 Pop-out | Fail — autoplay video and premium pill both maxed |
| 2 Grouping | Fail — paywall grouped with body copy |
| 3 Figure-ground | Pass — scrim adequate |
| 4 Friction | Fail — close 12px at 3.1:1 |
| 5 Loop singularity | Fail — streak, video, CTA all compete |
| 6 Open loop | Pass — series truncation works |
| 7 Exit cost legibility | Fail — streak invisible at the exit |
| 8 Friction budget | Pass — two traps |
| 9 Metrics | Fail — none |
| 10 Backfire | Fail — none |
| 11 Accessibility | Fail — autoplay has no reduced-motion path |
| 12 Compliance | Pass |

**After:** poster + play under reduced-motion; CTA demoted to outline until first reward; paywall breaks out of the body group onto its own surface; close 44px at 4.6:1 with an accessible name; streak chip moved beside the close so exit cost is visible where the decision happens; skeleton on append.

**Primary:** session-2 return. **Guardrail:** search usage. **Kill:** wall bounce >70% → preview more.

### 8b — Desktop project tool, L1 (over-built)

**Before:** streak counter, confetti on save, dock bounce on every sync, 4-step onboarding wizard, notification per event, 11px close.

| Check | Result |
|---|---|
| 1 Pop-out | Fail — confetti and dock bounce on routine actions |
| 2 Grouping | Pass |
| 3 Figure-ground | Pass |
| 4 Friction | Fail — 11px close |
| 5 Loop singularity | Fail — two loops on a utility |
| 6 Open loop | Pass — unsaved-changes indicator |
| 7 Exit cost legibility | Pass — "1 unsaved change" in the close tooltip |
| 8 Friction budget | Pass — zero traps |
| 9–12 | Pass |

**After:** confetti only on first-ever save; dock bounce only on mention, not sync; onboarding cut to one screen with a skipped step recoverable later; close 44px; streak removed entirely.

**Primary:** task success rate. **Guardrail:** support tickets per 1k sessions.

**Lesson:** 17a needs more pressure, 17b needs less. The dial is the first decision, not a formality.

---

## 9. Research Audit

1. Ten heuristics applied, with severity and evidence?
2. Test tasks written as goals; no leading instructions; 5+ participants of the real segment?
3. Success/aided/failed capture, not just quotes?
4. One primary metric + one guardrail per surface; kill criteria written?
5. Events named and documented; intent→success instrumented, PII excluded?
6. Funnel verified against a known-good path before drawing conclusions?
7. A/B: hypothesis, pre-registered metric, power-based n, full weeks, no peeking?
8. Findings clustered by cause; fixes have metrics and are re-tested?
9. At least one method probes *why*, not only *what*?
10. Decision log kept so the team stops re-litigating?
