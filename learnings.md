# Knock-on · Learnings

## Phase 0 · Discovery and requirements

**How did you decide what goes into your MVP and what stays out?**
- Every requirement traces back to one of my problem hypotheses, then I prioritised with MoSCoW (for example, potential loss is Must, the dashboard is Could).
- Out of scope is written down with a reason (no price predictions, no real-time data), and the limitation is that the requirements come from one user, me.

**Your tool talks about investments. How did you make sure it doesn't give financial advice?**
- Under MiFID II, personalised advice is regulated, and objective information without value judgements is not a recommendation (ESMA guidance).
- I designed it to only show numbers and facts, made that a non-functional requirement, and plan to measure it in evals with a target of zero recommendations.

**LLMs hallucinate. How does your design deal with that?**
- The LLM never computes numbers. The code does, and every number in the explanation is checked automatically against the code's results.
- Every cause-and-effect link the LLM proposes is tested against historical data and marked as confirmed, weak or not confirmed, and the evals measure how often it fails.