# Which service change clears a two-point target?

An operations team can fund coaching or switch call scripts. How should it judge an improvement when each agent handles many calls?

**In this synthetic pilot, coaching cleared the target after six weeks.** The estimated gain was 4.47 points and the lower confidence limit was 2.47. The script estimate was negative overall. Queue-level estimates point in opposite directions.

| Six-week contrast | Change on a 100-point scale | Approximate 95% interval |
|---|---:|---:|
| Coaching | +4.47 | +2.47 to +6.47 |
| New script | −0.96 | −2.95 to +1.04 |
| Interaction | −0.50 | −4.50 to +3.49 |

## Explore the pilot

Download [dashboard.html](dashboard.html) and open it in a browser. All data, styles and JavaScript are embedded. No server or BI license is needed. Try the following checks.

- Select weeks 1–4. The lower limit for coaching drops to 1.95, just short of the two-point target.
- Compare Billing and Orders in week six. The estimated script change is +1.36 in Billing and −3.27 in Orders.
- Raise the minimum gain to three. The full-period coaching result becomes uncertain under the stricter rule.

## What counts as evidence?

The generator assigns 160 synthetic agents evenly across a two-by-two factorial design. Each handles ten calls in each queue every week for six weeks. Coaching effectiveness grows over time by design. The generator also gives the script a different effect by queue. These choices demonstrate the workflow and cannot establish how a real workplace would respond.

The 19,200 calls come from **160 independent experimental units**. Each agent contributes one mean within a view. The main effects compare marginal means. The interaction is the change in script effect between coached and uncoached agents. Variance is estimated from the four groups of agent means using the squared contrast weights. Intervals use a normal approximation with 1.96 standard errors.

The decision rule requires the lower limit to exceed a user-selected minimum. It uses the displayed two-decimal limits. Repeated looks and overlapping filters are exploratory. A real pilot would require a prespecified analysis window and a plan for multiple comparisons.

## Rebuild and check

Python 3.12.4, standard library only. Run `python build.py` and `python -m unittest -v`. Seed 580 generates the same independent-agent simulation. [build.py](build.py) embeds nine aggregate views into [template.html](template.html). Tests check group balance, known contrasts, uncertainty and the exported file.

## Origin

This new AI-assisted dashboard extends a question from my Penn State STAT 580 design coursework. All scenarios, data and code were created separately for this portfolio. The example uses no staff records, course prompt, commercial data or private research.
