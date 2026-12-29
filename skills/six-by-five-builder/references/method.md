# The six by five method: rules (treg Edition)

Kallaway's six by five (Short Form Academy 4.02): 6 subtopics x 5 formats = 30 content formulas, one per day. The rows
are **3 pillars x 2 subtopics** and the month ends with his evaluation (both from his V8 review, 7 Dec 2026). A content
formula is topic + format + visual layout. Rules marked **OURS** were added to run the method cleanly on live `treg`
data; say so once when you first use each, and never credit them to Kallaway.

## 1. Rows: 3 pillars x 2 subtopics
Kallaway: a pillar ("storytelling", "hooks") is too open to make a video from. A subtopic ("copywriting principles",
"persuasion techniques", "a case study of the best storyteller") is what goes in the grid. After a month, a subtopic that
fails gets swapped and the pillar stays.
- **The pool:** about 50 or more outliers from the in-niche watchlist (accounts 10K to 250K, his range), at 3x or more with
  2% engagement or more (high-performer settings), from the last 3 months (his window), after the ad and
  repeat clean and the IVA filter ("Would this be valuable or useful for my ideal viewer?"). Outlier scores and engagement
  rates are computed locally from `treg` channel scans; topic, seed, and format tags are classified locally at $0 before
  paying for any transcripts.
- **Pillars (OURS grouping):** group the pool into 5 or 6 pillars, each a broad area the viewer would name ("hooks",
  "turning views into clients"). A pillar needs 4+ outliers from 3+ accounts, and no single account over 60% of it. Show
  outliers, accounts and best score per pillar. One creator on two platforms is one account.
- **Subtopics (OURS grouping):** inside each picked pillar, group its outliers into every distinct subtopic the data
  covers: specific enough that a viewer knows what today's video is about ("why your first sentence loses them", not
  "hooks"). No catch-alls ("what's working now", "tips", "strategy"): split them by what the videos actually teach. List
  each with its outlier count and best example. A subtopic with a single outlier can be listed, marked
  "one outlier"; recommend subtopics with 2+.
- **Thin niche:** fewer than 5 pillars qualify: widen to 180 days once, then lower the floor to 2x once (say each), then
  offer to add accounts via `treg`. A pillar with fewer than 2 subtopics: they can pick one subtopic there and a third from
  another pillar.

## 2. Columns: 5 formats from the four groups
No pyramid, no red line in the run (Kallaway, 7 Dec: a tangent; keep them on task). The four groups only organise the
menu, from least to most of the creator's own expertise and opinion:

| Group | What it means | Format names |
|---|---|---|
| Facts | Saying or listing things, little opinion | Listicle, Ranking/Rating/Tier List, Levels, A vs B Comparison |
| Explanation | Facts plus your insight: breaking it down | Breakdowns / Explainers, Tutorial, Problem Solution, Common Trap/Mistake, Q&A, Reaction |
| Application | Showing it applied to get a result | Case Studies, Scenarios, Challenge |
| Stories | Your own one-of-one experiences | Personal Learning/Epiphany, Hero's Journey, About Me, Day In The Life, Personal Update, Episodic Series/Social Show |

Skit/Humor sits outside the four groups; offer it only if the profile says they do skits.
`format_type` keys: listicle, ranking_rating_tier_list, levels, a_vs_b_comparison, breakdown_explainer, tutorial,
problem_solution, common_trap_mistake, q_and_a, reaction, case_study, scenario_hypothetical, challenge,
personal_learning_epiphany, heros_journey, about_me_origin_story, day_in_the_life, personal_update,
episodic_series_social_show, skit_humor.

- **The data's suggestion:** count each format among the pool's outliers (outliers, accounts, median score). The data only
  tags some formats often (Kallaway: it "is typically going to say the same four or five"), so the menu always shows every
  format, marking which ones the niche's outliers use and how much.
- **Examples:** for each recommended format, pull one verified outlier example directly from the cleaned `treg` pool (direct
  Instagram/TikTok/YouTube link). If none exists in the pool, offer a targeted `treg` search (showing projected USD cost
  first) or pick a format from the same group that already has verified niche examples.
- **Makeable (OURS):** one question about what they can film (section 6). Drop formats they can't make. Then recommend 5:
  at least one from each group, data-supported formats first (3+ outliers in the pool), the easiest to make first inside
  each group. A pick with fewer than 3 outliers is marked "few examples in your niche". They can swap any.
- **Layout:** for each format, the most common `visual_layout_type` among its outliers that they said they can film; ties
  by median score; none in the data: the simplest layout they can film (one person talking to camera). If they can film
  more than one way, use at least two different layouts across the 5 columns when the data supports it, for range, and
  show an example filmed in the layout you named.

## 3. Cells: brain dump, then the skill does the rest
For each subtopic (its 5 cells share one brain dump; OURS), four questions, asked for every subtopic, always, worded
exactly as below:
1. "What do you believe is true and uniquely valuable about this topic?"
2. "What are the tactics, specific frameworks, or specific tools or numbers that are important in this topic?"
3. "What's one real example from a client, from your life, about this topic? What happened? What changed, and how did that
   story end?"
4. "What would most people miss about this topic or not believe that you think to be true?"
Push for depth: "The more specific you are, the more your scripts sound like you." Where each answer goes: Q2 feeds the
items and steps of Listicle, Problem Solution and Breakdown cells; Q3 feeds Case Studies and Personal Learning cells and
is draft B's proof; Q1 and Q4 feed every hook and the contrarian line.
They can type, talk (voice dictation), or paste a link to a doc, SOP or video of theirs. Read a link only if a tool in
this chat can open it; otherwise ask them to paste the text. Never fill gaps with your own claims: every fact in a hook
or draft traces to their dump, their profile, or the verified `treg` outlier.

Then per cell:
- **Structure:** the `narrative_structure` extracted from the transcript of the best analyzed outlier in that subtopic and
  format; else in that pillar and format; else in that format anywhere in the pool; else the format's skeleton in section 5.
  Say which. Use one outlier's structure for at most 2 days of the same week and 4 cells in the month; past that, take the
  next best at the same level, then the skeleton.
- **Angles (optional):** the `angle` and `contrarian_reality` of up to 3 analyzed outliers in that subtopic (and format if
  any), as directions they can react to.
- **Hooks:** draft 5, run the gate in `hook-gate.md`, show every hook that passes (up to 5), best first, with "We recommend
  hook 1 because ...". If none pass, show none and say what's missing from the dump.
- **Two script drafts:** both follow the structure, both open on the recommended hook. Draft A sticks to the structure
  section by section, and its list items and steps come from Q2; draft B tells it through their real example from Q3
  inside the same structure (no real example in Q3 means no draft B). Each draft delivers the subtopic itself: a subtopic
  about hook formulas states a formula; a list gives every item. Use one number (from the profile or a dump) in at most
  two days of a week, and never on back-to-back days. With one story and few numbers, use it in three and tell it from a
  different side each time. A subtopic's two days in a week use different points from its dump. Spoken words only, 120 to
  170 words (about 45 to 60 seconds), or 60 to 90 when the dump is thin: never pad. No real example in Q3: write one draft,
  not two, and say why. Plain words, conversational contractions, short spoken sentences (average 10 to 15 words, max 25 words), their phrases from the dump. Drop straight into the turn with zero backstory warmups or greetings (OURS). Include a 3-part hook (0 to 2s mute-test Visual Hook, decoupled broad Top Text Banner that never repeats spoken line 1, and viewer-first Spoken Hook) plus 2 to 3 explicit Punch-In Beats per script (OURS). No brackets, no stage directions beyond one line naming
  the layout.

## 4. The day order
Number rows 0 to 5 (pillar 1's two subtopics, then pillar 2's, then pillar 3's) and columns 0 to 4.
- Weeks 1 to 4 each take 6 cells: for each row r, the cell in column (r + week - 1) mod 5.
- The 6 cells left (column (r + 4) mod 5): the 4 whose structure outliers score highest go one each into weeks 1 to 4 as the
  7th cell; the last 2 are days 29 and 30, in two different formats (swap one with a week's 7th cell if they match).
- Once the structures are found (Part 3), order inside each week by structure outlier score, strongest first, skeletons
  after that, and days they haven't got material for last. Then fix with swaps inside the week: never the same subtopic or
  the same format on back-to-back days (the last day of one week and the first of the next count too), and never the same
  format more than twice in a week.
Every week tests all 6 subtopics. Day numbers: week w day d = (w - 1) x 7 + d.

## 5. Format skeletons (fallback structure when no analyzed outlier exists)
- Listicle: hook with the count > item 1 to N, each a line of why > the best one last > one-line close.
- Ranking/Tier List: hook > the criteria > worst to best with one reason each > the top pick > close.
- Levels: hook > level 1 (what most do) > each level better > the top level is theirs > close.
- A vs B: hook > A and what it gets > B and what it gets > the verdict and when each wins > close.
- Breakdown: hook > the thing > the parts, one at a time > why it works > how to use it.
- Tutorial: hook with the result > steps in order, one line each > the result shown > close.
- Problem Solution: hook naming the problem > the real cause > the fix > proof it works > close.
- Common Trap/Mistake: hook naming the mistake > why people make it > what it costs > the fix > close.
- Q&A: the question > the short answer > why > the example > close.
- Reaction: the clip > what they got right or wrong > what to do instead > close.
- Case Study: hook with the result > who and where they started > what they did > the turn > the lesson.
- Scenario: "if I had to [result] from zero" > step 1 to N > what you'd see > close.
- Challenge: the challenge and the stakes > the days or tries > what happened > what it means.
- Personal Learning/Epiphany: where I was > the moment it clicked > what changed > what it means for you.
- Hero's Journey: the struggle > the low point > the turn > the win > the lesson.
- About Me: who I am in one line > how I got here > what I do now > why it matters to you.
- Day In The Life: start of the day > 3 to 5 moments > the one that matters > close.
- Personal Update / Series: last time > what just happened > what's next.

## 6. The makeable question (OURS)
Ask once, before recommending formats: "What can you film? Pick all that fit: (a) you talking to camera at a desk or in your
car, (b) you plus your screen or b-roll you can grab, (c) you at work, with clients or with your product, (d) other
people on camera (team, clients, a co-host). And how much editing will you do: none, simple cuts, or more?"
- (a) only: Office/Room Yap, Car Yap, Notes/Article Greenscreen (with a green screen app); drop Day In The Life and
  Reaction, and Tutorial unless it can be talked through.
- (b): adds Full Screen/Hybrid, Visual Greenscreen, Split Screen, Tutorial, Reaction.
- (c): adds Day In The Life, Case Study filmed on location, vlog layouts.
- (d): adds Podcast Clips, interview and group-skit layouts.
- No editing: prefer one-take layouts (Office/Room Yap, Car Yap); say which formats will need cuts.

## 7. The month-end evaluation (Kallaway, 7 Dec 2026)
Outlier score bands for their own posts (their account's normal = 1.0x): **1x and below is a bad sign, 1 to 3x is murky,
3x and up is good, 5x and up is great.** Each pillar has 10 videos and each subtopic 5.
Run in this order, and say each verdict with its numbers:
1. **Pillar kill:** a pillar with all 10 under 1x is killed (both its subtopics go).
2. **Subtopic kill:** a subtopic with zero videos above 1x is killed. The pillar stays; a new subtopic from the pillar's list
   replaces it.
3. **Subtopic keep:** 2 or more videos at 3x or more: kept next month, guaranteed.
4. **Your call:** exactly one video at 3x or more: their call, keep or swap.
5. **One more month or not:** all 5 between 1x and 2x: murky; their call.
6. **Everything else** (some above 1x, none at 3x): murky; recommend a swap unless they have a reason to keep it.
7. **Format column:** a format with no video above 1x: ask "Is it that you can't execute this format yet, or that it
   doesn't fit what you're good at?" Can't execute: keep it one more month and practise. Doesn't fit: swap it for the next
   format from the same group.
8. **Staple flag:** any 10x or more (its subtopic is a keep, whatever rule 4 says): double down on that subtopic in that format; it may become a staple format. Kallaway said this logic is still to be worked out: flag it, don't rebuild the grid around it.
Then rebuild month 2: keep the pillars that weren't killed, keep the kept subtopics, swap the rest from each pillar's
subtopic list (rerun Part 1 via `treg` for fresh outliers if the list is used up), keep or swap formats by rule 7, and rerun
Parts 3 and 4 for the new cells only.
**If nothing is swapped:** month 2 is the same grid with new videos. Ask for one new thing they learned per subtopic, and
never reuse a hook or a point from month 1.
**Enough posts to judge (OURS).** His rules assume a full month. A subtopic needs 3 of its 5 posted and scored before any
verdict, a format 4 of 6, and a pillar all 10 for a kill. Under that, the verdict is "Too early" (`tone` ask), with the
count. A 3x or better post can still be pointed out early.
Posts not made yet or not matched count as missing, never as failures; evaluate only cells with a score, and say how many.

## 8. six-by-five.md (the saved state)
```
# Six by five: [handle], [platform]
Built: [date]   Data: treg   Spend: $[X.XX]
Pool: [N] outliers from [N] accounts, last [90] days, [3]x+, [2]%+ engagement

## Pillars and subtopics (rows)
Pillar 1: [name]
  1. [subtopic]   2. [subtopic]
...
Other subtopics on file: [pillar]: [list]   (swaps for month 2)

## Formats (columns)
1. [format] ([group]) / [layout]
...
Makeable answer: [their answer]

## Brain dumps
### [subtopic]
- True and uniquely valuable: [Q1, as given]
- Tactics, frameworks, tools, numbers: [Q2, as given]
- Real example: [Q3, as given]
- What most people miss: [Q4, as given]

## Calendar
| Day | Subtopic | Format | Structure from | Recommended hook | Status | Posted | Outlier |
...
## Scripts
### Day [N]: [subtopic], [format]
Hooks: 1. [recommended] 2. [...]
Draft A: [full text]
Draft B: [full text]
...
## Month-end read
[date]: [verdicts]
```
Status is one of: planned, drafted, posted, skipped.
