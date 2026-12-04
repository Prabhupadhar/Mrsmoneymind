# Mrs. Money Mind: standing instructions

Faceless YouTube channel on psychology and money. Production lives in `future-self/`
(read `future-self/CLOUD-README.md` and `future-self/VIDEO-TEMPLATE.md` for the pipeline).

## Automation policy (set by the owner, 20 Nov 2026)
The owner does not want to approve each step. Run the pipeline end to end without pausing:
- No approval stops for topic research, scripts, voice, check renders, Shorts or thumbnails.
- **Uploads (owner, 4 Dec 2026): Metricool is retired.** Never schedule, create or change anything in Metricool; the
  old 1-11 Dec posts there stay drafts so nothing posts twice. Build, render and push each video to
  `claude/loving-turing-6gvkvm`, then add it to `future-self/UPLOAD-QUEUE.md` (video link, title, description, tags,
  date and time). Uploading and scheduling happen in **YouTube Studio in the Claude desktop app's browser pane**,
  following "How to upload" in that file. The owner signs in there; never ask for, type or store a password.
  Mark each row done once scheduled.
- **Volume (owner, 4 Dec 2026): 2 Shorts a day, every day** (replaces the 3-4 a day rule of 24 Nov):
  - **13:00 IST:** a Short already built, in queue order: the old Metricool drafts (5-27 Dec), then the cinematic
    Shorts in `future-self/DECEMBER-UPLOADS.md` (28 Dec - 20 Jan). New cinematic Shorts join the end of that queue.
  - **18:00 IST:** a new **minimal** Short (wordless, music only, 8-10 s, built to loop; template `hf-shorts/m01-hype`,
    `_kit/build-w.sh`). Build one a day, at least two days ahead. Never repeat a topic already posted or queued.
  - Long videos: one every two weeks, Wednesday 16:00 IST.
- Style rules:
  - **Style (owner, 28 Nov 2026): every new Short uses the cinematic "everyman" style** (pilot `hf-shorts/c01-payday`):
    the round beige everyman with the orange curl, dark single-light scenes, huge white display titles, dissolve +
    push-in transitions. Build with `future-self/hf-shorts/README.md` ("Cinematic style", `_kit/cine.js`), ids `c02-...`.
    Pop Art and the bust-cartoon kit are retired for new Shorts; already-scheduled ones stay as they are.
    Long videos keep the classic HyperFrames pipeline.
- Do not merge pull requests into `main` unless the owner asks; push to `claude/loving-turing-6gvkvm`.
- What to make next, and the weekly run's steps: `future-self/CONTENT-PLAN.md`.

## Style test: decision rule (fixed 21 Nov 2026, before any results)
The owner chose the cinematic style on 28 Nov, so the test now only informs the slot choice and is recorded for
the record. Freeze slots and cadence until the test ends. Test window: Shorts published 23 Nov - 4 Dec 2026
(classic s01-s10 at 20:30 vs new-format P01-P10 at 13:00). On or after 7 Dec, from YouTube Studio
(Metricool lags; ask the owner for screenshots if Studio is not readable) compare per Short:
**"viewed" % in "viewed vs swiped away"** (primary) and **average % viewed** (secondary). Raw views only break ties.
- A format **wins** if its median "viewed" % beats the classic median by **10 points or more** across at least 3 Shorts.
- Within 10 points: no winner; keep the new formats (cheaper to make) and pick the better-performing slot.
- Classic wins by 10+ points: go back to classic for people stories and tell the owner.
- After the test: one Short a day in the winning slot; record the numbers and the decision in the data section below.

## Never automated (stop and ask)
- Facts: every number must come from the original paper, read in full. If a paper cannot be
  read, or the evidence is weak or mixed, say so in the script's fact check; if it is too weak
  to stand on, pick another topic and tell the owner why.
- Anything that deletes or unpublishes content, changes channel settings, or spends money.
- A failed render, failed check, or a Metricool error that a retry does not fix.

## Shorts rules
- **Hook first, always (owner, 24 Nov 2026):** the hook is spoken first AND fully readable on screen in frame 0.
- The first 3 seconds carry the hook: 8 words or fewer, a surprising claim or number by second 2,
  motion in frame 0 (no fade-ins), and an open loop that the end closes.
- 20-35 s, native 1080x1920, nothing important in the bottom 420 px (Shorts UI).
- The hook must be exactly true to the paper; teasing is fine, overclaiming is not.
- New standalone Shorts are built in `future-self/hf-shorts/<id>/` in the cinematic style (`_kit/cine.js`).
  The old HyperFrames Shorts (`shorts-src/`, `tools/prep-short.cjs`) are only for cutting Shorts out of a long video.
- End every Short with an on-screen A/B question for comments (c01: "Would you take it? YES / NO").

## Storytelling (every Short and every long video)
The channel wins on story, not on facts read aloud. Write each Short as a 25-second story:
1. **Hook (0-3 s):** a pattern interrupt plus an open loop. Rotate the hook types in the hook bank
   (shocking number, myth bust, you-accusation, dilemma, weird, story, hack); never the same type
   two days in a row.
2. **Stakes (3-7 s):** make it about "you". Put the everyman (he is "you"; or the neighbor) in the situation.
3. **The experiment as a mini-story (7-18 s):** who, where, what they did, with one concrete detail
   (a number, a place, an object). Tell it like an anecdote ("So researchers handed 60 people $40..."),
   never like a lecture ("Studies show...").
4. **The twist (18-23 s):** the surprising result, landed with a beat of silence and a pop word.
5. **Payoff (23-28 s):** one line on what it means for the viewer.
6. **Loop line:** end on a line that makes the first line make sense again, so a rewatch feels natural.

Writing rules: chain beats with "but" and "so", never "and then"; one idea per Short; short spoken
sentences; the everyman reacts on screen at the hook and at the twist. Long videos use the same arc per part,
with a cliffhanger line before each chapter card and a callback to the cold open at the end.
"Crazy" hooks are welcome; misleading ones are not. If the honest version of a hook is weaker, write
the honest version better rather than stretching the claim.

### Story frames (adapted from the owner's "80 storytelling hooks" swipe file)
Pick a frame per Short and say it in the hook. The narrator never claims a personal past ("I went from...",
"a client told me...") because none of it happened; put the "I" on the people in the study, on "you", or on
the kid as a clearly fictional character.
- Transformation: "[before] to [after]. Here's what changed." (H01)
- Mistake: "The mistake that cost them [X] was..." / "One small decision created a bigger problem."
- Turning point: "Everything changed when they tried one thing." (H11)
- Behind the scenes: "Here's what nobody saw behind [famous study]." (H07, H15)
- Contrarian: "Everyone says [advice]. The data disagrees." (H21, H43, H45)
- Relatable: "You know that feeling when [money moment]?" (H06, H31)
- Lesson: "If you could tell your younger self one money thing..." (future-self videos)
- Curiosity: "Something didn't add up, so researchers looked closer." (H50)
- Decision: "Two choices: [A] or [B]. Most people pick wrong." (H09, H14, H28, H44)
Skip the client/customer frame (no clients). Frames count as hook types for the no-repeat rule.

### What our data says (YouTube Studio, 21 Nov 2026, first 6 Shorts)
"Your neighbor won. You went broke?" 497 views; "Your neighbor's new car costs YOU" 186; "You're robbing
someone you know" 138; "Pay by card, pay DOUBLE?" 60; "Why tapping your card doesn't hurt" 48;
"Saving feels awful? Here's why" 27. So:
- Prefer "you lose because of someone else" hooks (a second character on screen in frame 0: the neighbor,
  a stranger, a coworker). Reuse the neighbor as a recurring character when the study fits.
- Never open with "Why..." or "Here's why"; turn the explanation into a conflict or a loss.
- Always native vertical; never a cropped 16:9 clip on a blurred background.
Early signal (owner, Shorts tab, day 1 of the style test): the Pop Art remake of the neighbor story (P01) passed
1k views, about 2x the classic neighbor Short (498) on the same story. One Short only, so it does not change the
decision rule; it does suggest the style, not just the topic, drives reach.
P01 in Studio (day 2): 55.8% stayed to watch, 44.2% swiped away; retention not processed yet.
Studio report 12-28 Nov 2026 (owner): 10,494 views but only 4,670 engaged views (since 16 Nov a Short's view counts
every start/replay, so judge by engaged views), 14 subs, stayed-to-watch 46.6%, APV 56%, 176 likes, 6 comments,
3 shares; 96% Shorts feed. Audience global and fragmented (UK 8%, PH 4%, MY 4%, IN 3%, US 3%), 55% male / 45% female,
59% aged 25-44, 18% aged 13-17. Top: neighbor 1,127 (AVD 12 s), mug/endowment 1,054 (19 s, 32 likes), late-pickup fines
1,019 (22 s), "Ten on you" 957 (10 s), lost-$10 ticket 787, "94 of 109" 710. So:
- Hooks with another person/conflict win the swipe (neighbor, "Ten on you"), but those two lose viewers mid-way (AVD 10-12 s);
  paradox stories with a backfire twist (mug, fines) hold longest. Do both: a conflict hook, then a backfire twist.
- Dilemma questions work ("Still buying the ticket?"); explanatory "why" questions don't.
- Comments and shares are near zero: end Shorts with an A/B question for viewers to answer, and a "send this to..." line on fits.
- Keep topics and characters global (no single-country packaging).
Re-check against YouTube Studio (Metricool lags several days) and update this list as data grows.

## Other rules
- Voice only (Kokoro, `af_heart` mood blends); the screen never reads a line back.
- Mark AI content as altered/synthetic; not made for kids; category Education.
