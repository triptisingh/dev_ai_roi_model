# Developer AI ROI Model — Financial Services Edition

## Purpose

This model turns a developer AI programme into a business case a CFO or Chief of Technology can interrogate. Rather than asserting that AI saves time, it makes every assumption explicit:

- How many developers are in scope
- What share of them actively adopt the tool
- How many hours each active developer saves per week
- What one developer hour costs on a fully-loaded basis
- What the annual programme costs

The first follow-up question in any investment committee is: *"What assumptions are doing the work here?"* This model is designed to answer that question.

---

## Core logic

1. `Active developers = headcount × adoption rate`
2. `Hours saved per week = active developers × hours saved per active developer`
3. `Annual capacity value = hours saved per year × fully-loaded hourly cost`
4. `Net benefit = annual capacity value − annual programme cost`

Derived metrics:

- ROI multiple (`capacity value ÷ programme cost`)
- ROI percentage
- Payback period in days
- Cost per active developer per year

---

## Why adoption rate is the dominant variable

Adoption rate determines how many developers actually change their daily behaviour. In most large financial institution rollouts, a sizeable gap opens between licences purchased and active weekly usage — particularly in year one.

This model shows the consequence of that gap in financial terms:

| Adoption | Capacity value / yr | ROI multiple | Payback |
|---|---|---|---|
| 40% | GBP 72m | 4.8x | 76 days |
| 60% | GBP 144m | 9.6x | 38 days |
| 100% | GBP 396m | 26.4x | 14 days |

All three rows use the same GBP 15m programme cost. The 5.5× spread in outcome is driven entirely by adoption.

This means the technology decision is only half the case. The other half — enablement, governance, manager buy-in, and habit formation — determines whether the investment returns anything at scale.

---

## DORA metrics and engineering performance

Developer AI tooling that lifts adoption also tends to shift DORA performance tier. The relationship is not mechanical, but the pattern is consistent:

| Adoption tier | Typical DORA profile | Indicative impact |
|---|---|---|
| Low (≤40%) | Medium performer | Incremental speed gains in isolated areas |
| Moderate (60%) | High performer | Measurable reduction in cycle time and review burden |
| Full (≥80%) | Elite performer | Change failure rate drops; lead time for changes halves |

For a financial institution, elite DORA performance also carries control implications: faster, smaller deployments with automated quality gates reduce operational risk exposure and support audit-readiness.

---

## Scenario explanations

### Full deployment scenario

Models 100% active adoption across the developer population at 3.3 hours saved per developer per week.

| Assumption | Value |
|---|---|
| Headcount | 30,000 |
| Adoption | 100% |
| Hours saved / week / dev | 3.3 |
| Fully-loaded hourly cost | GBP 80 |
| Annual programme cost | GBP 15m |

| Output | Value |
|---|---|
| Annual capacity value | GBP 396m |
| Net annual benefit | GBP 381m |
| ROI multiple | 26.4x |
| Payback period | 14 days |

This represents the ceiling case — achievable only with sustained, enterprise-wide adoption.

---

### Conservative scenario A

60% adoption, reflecting realistic year-one uptake in a large institution with mixed adoption across business lines.

| Output | Value |
|---|---|
| Annual capacity value | GBP 144m |
| Net annual benefit | GBP 129m |
| ROI multiple | 9.6x |
| Payback period | 38 days |

A strong, defensible return under realistic conditions. A good anchor for Year 1 business case submissions.

---

### Conservative scenario B

40% adoption — the floor case for a sceptical investment committee or a programme still in early rollout.

| Output | Value |
|---|---|
| Annual capacity value | GBP 72m |
| Net annual benefit | GBP 57m |
| ROI multiple | 4.8x |
| Payback period | 76 days |

Even at the floor, the investment returns almost five times its cost. The argument for proceeding is robust even under restrained assumptions.

---

## Practical caveats for a CFO conversation

This model values saved time as recovered engineering capacity. That is not automatically a hard cash saving in-year. A CFO will reasonably ask how the benefit manifests in P&L terms:

- **Faster delivery** — shortened time-to-market for revenue-generating features
- **Lower contractor and hiring demand** — capacity released from existing headcount
- **Reduced rework and incident cost** — fewer defects reaching production
- **Better control outcomes** — smaller, more frequent deployments improve audit trails
- **Regulatory confidence** — demonstrable tooling investment in productivity and quality

The model is best positioned as a capacity-value model first, then translated into P&L impact depending on the operating context.

---

## Files

- Model: `dev_ai_roi_model.py`
- Config: `config.py`
- Scenario output: `roi_scenarios.json`
- LinkedIn graphic generator: `generate_graphics.py`
- LinkedIn graphic: `linkedin_graphic.svg`
