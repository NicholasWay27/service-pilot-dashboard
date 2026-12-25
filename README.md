# Would I expand a coaching pilot after four weeks?

**I’d wait for six weeks in this simulation.** The target is a two-point improvement on a 100-point scale. At four weeks, the lower confidence limit for coaching is 1.95. By six weeks the estimated gain is 4.47 points and the lower limit reaches 2.47.

| Six-week contrast | Change on a 100-point scale | Approximate 95% interval |
|---|---:|---:|
| Coaching | +4.47 | +2.47 to +6.47 |
| New script | −0.96 | −2.95 to +1.04 |
| Interaction | −0.50 | −4.50 to +3.49 |

## Try changing the decision

Download [dashboard.html](dashboard.html) and open it locally. The page runs offline and includes all nine views.

- Set the window to **Weeks 1–4**, then **Weeks 1–6**. Watch the coaching decision change.
- Keep **Weeks 1–6** and switch from Billing to Orders. The estimated script effect goes from +1.36 to −3.27 points. The overall figure hides the difference.
- Return to all queues and raise the target to three points. Coaching still has the same estimated effect, but the lower limit falls short of the new threshold.

## Why 19,200 calls give me 160 independent units

Coaching and script assignments happen at the agent level. A busy agent could generate a lot of observations without adding an independent treatment assignment. I gave each agent one mean per view.

The simulation assigns 160 agents evenly to the four combinations of coaching and script. Each handles ten calls per queue per week for six weeks. The generator builds in a growing coaching effect and a queue-specific script effect. The exercise shows how the decision rule behaves under those assumptions.

I compared marginal means for each intervention. The interaction measures how the script effect changes with coaching. For uncertainty I combined the four group mean variances using squared contrast weights and used 1.96 standard errors for approximate 95% intervals.

The dashboard requires the displayed lower limit, rounded to two decimals, to exceed the target. Overlapping views are exploratory. For a real pilot I’d choose a primary window in advance and plan how to handle multiple comparisons.

## Rebuild and check

Python 3.12.4, standard library only. Run `python build.py` and `python -m unittest -v`. Seed 580 generates the same independent-agent simulation. [build.py](build.py) embeds nine aggregate views into [template.html](template.html). Tests check group balance, known contrasts, uncertainty and the exported file.

## Project background

I adapted an experimental design question from Penn State STAT 580 into a dashboard for an operations manager. The scenario and simulation are original to this portfolio. I used AI to help implement the analysis and interactive controls.
