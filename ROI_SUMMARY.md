# Developer AI ROI Summary

## Purpose

This model turns a headline productivity claim into a business case a CFO or Business Head can interrogate. Instead of saying "AI saves developers time," it makes the assumptions explicit:

- How many developers are in scope
- What share of them actually adopt the tool
- How many hours each active developer saves per week
- What one developer hour is worth on a fully-loaded basis
- What the annual programme costs

That matters because the first follow-up question in an interview is usually: "What assumptions are doing the work here?"

## Core logic

The model calculates value in four steps:

1. `Active developers = headcount x adoption rate`
2. `Hours saved per week = active developers x hours saved per active developer`
3. `Annual capacity value = hours saved per year x fully-loaded hourly cost`
4. `Net benefit = annual capacity value - annual programme cost`

It then derives:

- ROI multiple
- ROI percentage
- Payback period in days
- Cost per active developer

## Why adoption rate matters most

The most important variable is adoption rate.

A headline number like "100,000 hours saved per week" sounds impressive, but it only becomes credible when linked to how many developers actually changed behaviour. In most enterprise rollouts, not every licensed user becomes an effective weekly user on day one.

That is why the model includes:

- A full Citi-style reported scenario
- A conservative 60% adoption scenario
- A more cautious 40% adoption floor case

The interview point is simple: even if productivity gains are real, enterprise value depends on uptake. That shows commercial judgment, not just enthusiasm for the tooling.

## Scenario explanations

### Citi scenario (reported headline, 2025)

This scenario back-solves the reported `100,000 hours/week` claim across a `30,000` developer population. That lands at roughly `3.3 hours saved per active developer per week`.

Assumptions:

- `30,000` developers in scope
- `100%` adoption
- `3.3` hours saved per week
- `GBP 80` fully-loaded hourly cost
- `GBP 15m` annual programme cost

Output:

- `GBP 396m` annual capacity value
- `GBP 381m` net annual benefit
- `26.4x` ROI
- `14` day payback

This is the "headline" case. It is useful as a benchmark, but it should be defended with caution because full adoption is rarely a year-one reality.

### Conservative scenario A

This scenario assumes only `60%` of developers adopt the tooling in a way that changes weekly output, and that the realised saving is `2.0` hours per week rather than `3.3`.

Assumptions:

- `30,000` developers
- `60%` adoption
- `2.0` hours saved per week
- `GBP 80` hourly cost
- `GBP 15m` annual programme cost

Output:

- `GBP 144m` annual capacity value
- `GBP 129m` net annual benefit
- `9.6x` ROI
- `38` day payback

This is a good "credible year-one" discussion case because it still shows a strong return without relying on perfect rollout conditions.

### Conservative scenario B

This is the floor case for a cautious CFO conversation. It assumes both slower adoption and a lower realised productivity gain.

Assumptions:

- `30,000` developers
- `40%` adoption
- `1.5` hours saved per week
- `GBP 80` hourly cost
- `GBP 15m` annual programme cost

Output:

- `GBP 72m` annual capacity value
- `GBP 57m` net annual benefit
- `4.8x` ROI
- `76` day payback

This is useful because it shows the investment can still clear a high internal hurdle even under restrained assumptions.

## How to talk about it in interview

Three points usually land well:

1. The value is not "AI magic"; it is labour capacity unlocked through adoption and workflow change.
2. The biggest driver is adoption rate, which means enablement, governance, and team habits matter as much as licence count.
3. The right way to pressure-test the case is through sensitivity analysis, not a single heroic headline number.

## Practical caveats

This model values saved time as recoverable engineering capacity. That does not automatically mean hard cash savings in-year. A CFO may reasonably ask whether the benefit appears as:

- Faster delivery
- Lower contractor spend
- Reduced hiring demand
- Better control outcomes
- Less rework or incident cost

That is an important distinction. The model is best used as a capacity-value model first, then translated into P&L impact depending on the operating plan.

## Files

- Model: [dev_ai_roi_model.py](/Users/tripti/PycharmProjects/dev_ai_roi_model/dev_ai_roi_model.py)
- Scenario output: [roi_scenarios.json](/Users/tripti/PycharmProjects/dev_ai_roi_model/roi_scenarios.json)
