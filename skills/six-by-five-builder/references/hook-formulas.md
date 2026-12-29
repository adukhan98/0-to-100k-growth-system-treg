# What a hook is, and the four formulas

Everything here matches Kallaway's video "I Reverse Engineered 10,000 Viral Hooks. Just Copy This". Use the same words with the user.

## The psychology: three jobs in the first two seconds
1. **Stop the scroll.** Usually done visually. The first frame is a stun gun: high motion, high color, high contrast. Not flashy, just something they weren't expecting to see.
2. **Set the context.** The first sentence tells them what the video is about. If they can't tell in two seconds that it's for them, they're gone. Confusion leads to churn.
3. **Create contrast.** The gap between what they expect to hear and what you tell them. Think of a scale from minus 100 to 100. Saying what they already believe sets them at 100. Flipping it with your take slides them to minus 100: a 200-point swing. A weak hook leaves them at zero, so they scroll. Now there's a gap in their mind, and the only way to close it is to watch the video.

## The anatomy: every hook is three hooks
- **Visual hook:** what they see.
- **Text hook:** the words on screen.
- **Spoken hook:** what you say.
All three point at the same idea. If the words say business and the picture says vlog, the viewer has to stop and work out what this is.

## Where the four come from
Kallaway's team pulled 788 of the biggest outliers (2x and up, last 60 days, 17 niches) on 1 November 2026. Four formats made up half of all the outliers. Ranked by median outlier score:

| Rank | Formula | Share of outliers | Median outlier score |
|---|---|---|---|
| 1 | Problem | 13.1% | 24.5x, the best of every common hook type |
| 2 | List | 8.6% | 23.5x |
| 3 | Contrarian | 20.4%, the most frequent winner | 22.7x |
| 4 | Secret Reveal | 8.1% | 21.2x |

Question hooks came last of the big types (16.3x), about two thirds of what a problem hook did. That's why this skill never writes them.

## Category map (local `spoken_hook_category` tag to formula)
| `spoken_hook_category` | Formula |
|---|---|
| `problem` | Problem |
| `trap_mistake` | Problem (a close cousin: the mistake is the problem) |
| `list` | List |
| `contrarian` | Contrarian |
| `secret_reveal_breakdown` | Secret Reveal |

Everything else (personal_experience, authority, question, tutorial, scenario_hypothetical, comparison, ranking_rating, case_study) stays out of the bank. Exception: if a madlib filed under another category clearly passes one formula's shape test (an `authority` row shaped "there's a rare type of [person] who...", or a counted list filed under `contrarian`), file it under that formula.

## Formula 1: Problem
- **What it is:** name what's going wrong for them, then name the real reason behind it.
- **The video's formula:** "The only reason you [have this problem] is [the real cause]."
- **The video's proof:** @beverlydines, 43.7x, 1.6M views: "The only reason why you can't wait for the weekend each week is because you don't have F-U money."
- **Write it like this:** the viewer's words, not industry words. Nobody says "staff retention issue"; they say "why do my employees leave?" The cause has to be one they haven't blamed yet.
- **Shape test:** the madlib names a problem or mistake AND a cause or fix the viewer hasn't tried. A madlib that only names a group or a topic ("The [target group] [concept name].") fails.
  - Pass: "The reason you [problem] is [cause]." / "If you [problem], stop [usual fix]." Fail: "If you have [problem], start with this [thing]." (no cause, no contrast) / "If you [action], we need to talk." (names the mistake, gives no cause or fix)
- **Use it when:** something is wrong for them right now and the video fixes it. If the video doesn't solve the problem you named, they feel tricked and won't trust your next hook.

## Formula 2: List
- **What it is:** promise a set count of things, and each one has to sound worth waiting for. The count tells them exactly how much they're getting before they decide to stay.
- **The video's formula:** "[Number] highest ROI [things] to start in your [stage of life]."
- **The video's proof:** @pedersonperformance, 65.0x, 0.9M views: "Stop wasting your time. Here are 5 highest ROI hobbies to start in your 20s."
- **Write it like this:** a real number (3 to 7 reads fastest), the thing, and who it's for or when. The number in the hook must match the number in the video. "Highest ROI" is a variable too: use the words your viewer would say ("best", "easiest", "fastest").
- **Shape test:** the madlib has a [number] that counts the items the video delivers. A number of years, followers, dollars or minutes is not a count. No count, no list.
  - Pass: "[Number] [things] that [result]." Fail: "The best [thing] for [group]." (no count)
- **Use it when:** the video really is a set of separate points.

## Formula 3: Contrarian
- **What it is:** say what your viewer believes, tell them it's wrong, then give the new point of view. The 200-point swing in its purest form.
- **The video's formula:** "People think you need [a lot], but you only need [a few]."
- **The video's proof:** @nathanporlucas_, 2237.8x, 12.8M views: "People think you need like 20 different hobbies, but in reality you only need 5."
- **Write it like this:** say the belief out loud first, then flip it in the same line. "But", "actually" and "in reality" are the hinge.
- **Shape test:** the madlib states a belief or common move, then turns it ("but", "actually", "stop", "isn't", "in reality"). A madlib with no belief in it fails.
  - Pass: "Everyone says [belief]. It's [opposite]." / "I'm more impressed by [X] than [Y]." (the belief that Y impresses is implied, then turned). Fail: "Here's what I eat in a day." (no belief)
- **Use it when:** the viewer believes something you can prove wrong. Only if the video can prove the flip, or people feel tricked.

## Formula 4: Secret Reveal
- **What it is:** let the viewer in on something they didn't know, about the world or about themselves.
- **The video's formula:** "There's a rare type of [person] who [has a strength] but [does something you wouldn't expect]."
- **The video's proof:** @nategaffney, 593.5x, 3.7M views: "There is a very rare type of person who has extremely strong pattern recognition but is playful about it."
- **Write it like this:** make it feel like inside information. Everyone watching should want to know if it's them or someone they know.
- **Shape test:** the madlib promises hidden or inside information: a rare type of person, what a study or expert found, what most people never notice. A plain list or tip fails.
  - Pass: "There's a rare type of [person] who [trait]." / "[Study or expert] found [fact]." Fail: "I'm going to show you how I [do X]." (a tutorial, nothing hidden) / "You can [result], but there's [number] conditions." (a list in disguise). The body decides: if the madlib ends in a count of things to do ("make sure you do these [number] things"), it's a list, not a secret reveal.
- **Use it when:** you know something they don't. If everybody already knows it, it's not a secret.

A madlib phrased as a question never goes in the bank. Question hooks are the losing type.

The video's proof examples are the fallback only. Always prefer real examples pulled from the user's own niche via `treg` in this session.
