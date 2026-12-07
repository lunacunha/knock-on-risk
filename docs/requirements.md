# Requirements

## 1. Problem
I'm the first user of Knock-on. This section is based on my own experience as an investor (see D002). It does not include interviews, so the problems below are mine and are not claimed to be common.

### My last investment decision
- **What.** Last week, NVIDIA shares.
- **Trigger.** The share price had dropped a lot. I saw it in the news and on Yahoo Finance.
- **Doubt.** I was afraid the price would not recover.
- **Losses.** I bought shares in a company I believe in and the price went down. I didn't sell, so I didn't consider it a loss.
- **Reaction to news.** The NVIDIA drop followed news of a scandal involving the founder (my account, not verified here).
- **Measuring risk.** I think roughly about how much I could lose, but I never calculate it.

### Problem hypotheses
- **H1.** I make investment decisions based on news and price charts, without measuring how much I could lose.
- **H2.** When prices fall, my reaction is driven by fear rather than by a view of my portfolio's risk.
- **H3.** I don't count unrealised losses as losses, so I underestimate my real exposure.
- **H4.** When a geopolitical or macro event happens, I can't tell how it could affect my portfolio.

### Scope note
My most recent example was a company-specific event. The MVP focuses on geopolitical and macro events (see D003). Company-specific risk is out of scope, and the tool says so when it explains a result.

## 2. Functional requirements

| ID | Requirement | Source | Priority |
|---|---|---|---|
| R1 | Enter my portfolio (assets from the database universe, with weights or amounts) | Base | Must |
| R2 | See how much I could lose in a bad day or month (VaR, Expected Shortfall) | H1 | Must |
| R3 | See the portfolio's largest historical fall (maximum drawdown) | H2 | Must |
| R4 | See which assets contribute most to risk (concentration) | H1 | Should |
| R5 | See current value and unrealised gain or loss against purchase price | H3 | Should |
| R6 | Apply past crises to my current portfolio (2008, March 2020, 2022) | H4 | Must |
| R7 | Test hypothetical scenarios (for example oil +20%) | H4 | Must |
| R8 | Describe an event and get a cause-and-effect chain with each link checked against data | H4 | Must |
| R9 | Plain-language explanation of every result, including every technical term shown | H1–H4 | Must |
| R10 | Warning when an asset's risk is mostly company-specific and factors explain little | D003 | Should |
| R11 | Save my portfolio between sessions | Convenience | Should |
| R12 | Dashboard (Power BI or alternative) | Portfolio | Could |

### User stories for Must requirements

**R1 · Enter portfolio**
As an investor, I want to enter my portfolio, so that every analysis uses my real positions.
- **Given** the asset universe in the database, **when** I enter assets with weights or amounts, **then** the app shows my portfolio with weights that add up to 100%.
- **Given** an asset that is not in the universe, **when** I try to add it, **then** the app tells me it isn't available.

**R2 · Potential loss**
As an investor, I want to see how much I could lose in a bad day or month, so that I don't rely on gut feeling.
- **Given** a portfolio, **when** I open the risk screen, **then** I see VaR and Expected Shortfall in % (and in euros if I entered amounts), at the confidence level and horizon chosen in Phase 2, each with a one-sentence plain-language explanation.

**R3 · Largest historical fall**
As an investor, I want to see the largest fall my portfolio would have had in the past, so that a drop today feels less like the unknown.
- **Given** a portfolio, **when** I open the risk screen, **then** I see the maximum drawdown over the historical window, the dates of the peak and the bottom, and a plain-language explanation.

**R6 · Historical crises**
As an investor, I want to apply past crises to my current portfolio, so that I see how it would have behaved.
- **Given** a portfolio, **when** I choose a historical crisis, **then** I see the estimated impact on my portfolio with an uncertainty range and a plain-language explanation.

**R7 · Hypothetical scenarios**
As an investor, I want to test "what if" scenarios, so that I understand which moves in the world hurt my portfolio.
- **Given** a portfolio, **when** I choose a scenario (for example oil +20%), **then** I see the estimated impact with an uncertainty range and the quality of the relationships behind it (strength and statistical significance).

**R8 · Event analysis**
As an investor, I want to describe a world event and see how it could reach my portfolio, so that I understand the news in terms of my own risk.
- **Given** an event description, **when** I submit it, **then** I see a chain from event to factor to asset, with each link marked as confirmed, weak or not confirmed according to historical data.
- **Given** a chain, **when** the impact is computed, **then** only confirmed links are used and the result shows an uncertainty range.

**R9 · Plain-language explanations**
As an investor new to risk, I want everything explained simply, so that I never need to search elsewhere to understand what I see.
- **Given** any result, **when** it is shown, **then** it comes with a plain-language explanation that states what the data does not confirm.
- **Given** a technical term on screen (for example VaR or drawdown), **when** I hover over it, **then** I see a simple explanation.

## 3. Non-functional requirements
- **NFR1 · No predictions, no recommendations.** The tool never predicts prices and never says buy, sell or whether something is a good investment. Non-negotiable. Measured in Phase 5 (target is zero cases).
- **NFR2 · Every number comes from code.** The LLM never computes numbers. Every number in a generated explanation is automatically checked against the code's results (target is zero unverified numbers). What happens when the check fails is decided in Phase 4.
- **NFR3 · Uncertainty is always shown.** Every risk or scenario result includes an uncertainty range.
- **NFR4 · Privacy.** Only the event description, tickers and portfolio weights are sent to the LLM. Never personal data and never amounts (see D004).
- **NFR5 · Response time.** Limit set in Phase 4, after measuring.
- **NFR6 · Cost.** No running costs (see D009).

## 4. Success metrics
Checked once in Phase 6 (see D008).

| ID | Metric | Hypothesis |
|---|---|---|
| M1 | I can explain in one sentence how much I could lose in a bad day and what that means | H1 |
| M2 | Using a past fall (for example March 2020), I can say whether it was within the range of earlier falls | H2 |
| M3 | For 2–3 macro events, I can say which of my assets are exposed and whether the data confirms it | H4 |

**Limitation.** The metrics are self-assessed. By Phase 6 I will already know the concepts, so they say little about whether the explanations are clear to others. The main evidence of quality comes from the Phase 5 model metrics.

## 5. Constraints
- **MiFID II.** Knock-on only shows numbers and facts about the portfolio and never says what to do. Under MiFID II, investment advice means personal recommendations to a client, and objective information without value judgements is not a recommendation (ESMA, 2023). A disclaimer alone is not enough, so this is enforced by NFR1. As a personal project, Knock-on is probably not subject to MiFID II, but it is designed as if it were.
- **GDPR.** Knock-on works with portfolio percentages and amounts that stay on my computer. It doesn't need personal data, and only the event description, tickers and weights are sent to the LLM (NFR4).
- **Cost.** No running costs. The LLM runs locally (D009) and the data sources are free to access.
- **AI Act.** The AI Act doesn't apply to personal, non-professional use (Article 2(10)). Generated explanations are still labelled as AI-generated.

Sources
- MiFID II, Article 4 definitions (ESMA Interactive Single Rulebook): https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mifid-ii/article-4-definitions
- ESMA supervisory briefing on the definition of advice under MiFID II (2023): https://www.esma.europa.eu/press-news/esma-news/esma-updates-its-guidance-definition-advice-supervisory-briefing
- GDPR, what is personal data (Irish Data Protection Commission): https://www.dataprotection.ie/en/faqs/general/what-personal-data
- AI Act, Article 2 (European Commission AI Act Service Desk): https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-2

## 6. Out of scope (Won't)
- Price predictions or "good investment" assessments (permanently, see D005).
- Real-time data. Data is updated daily.
- Connection to brokers.
- Company-specific events (Phase 7 candidate, see D003).
- General investment glossary beyond the terms the app shows (Phase 7 candidate).