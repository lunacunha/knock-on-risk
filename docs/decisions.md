# Decisions

This log records decisions that affect the project's method, results or scope. Each entry has the decision, the alternatives considered and the reason.

## D001 · Main language
- **Decision:** Python and SQL. Revisit a TypeScript frontend in Phase 6 or 7.
- **Alternatives:** TypeScript frontend from Phase 6; no TypeScript at all.
- **Reason:** All planned libraries are Python. A single language keeps the scope small until the core product works. A custom frontend adds little for the target roles (AI, risk, BA), so it is only worth it if time allows.

## D002 · Phase 0 approach
- **Decision:** Base discovery on my own experience as the first user. No interviews.
- **Alternatives:** Personal experience plus 3 short interviews; full plan (5–8 interviews).
- **Reason:** I'm building the tool for my own use first.
- **Consequences:** The README describes the problem in first person, not as a general claim about other investors. Requirements reflect one user's needs.

## D003 · Event scope
- **Decision:** The MVP analyses geopolitical events and macro market news (for example conflicts, interest rate changes, oil shocks). Company-specific events move to Phase 7.
- **Alternatives:** Include company-specific events in the MVP; exclude them permanently.
- **Reason:** Macro events affect many assets through common factors that can be tested against historical data. Company-specific events can't be explained by factor models and need a different method (event studies). In Phase 7 they could be shown as current events with a clear disclaimer that their impact can't be predicted.

## D004 · Data sent to the LLM
- **Decision:** Only the event description, tickers and portfolio weights (%). Never personal data and never amounts in euros.
- **Alternatives:** Event description only; full portfolio including amounts.
- **Reason:** Weights let the LLM tailor the chain to the portfolio. Amounts add nothing because all numbers are computed by code.

## D005 · Out of scope for the MVP
- **Decision:** No price predictions or "good investment" assessments (permanently). No real-time data. No general investment glossary (Phase 7 candidate).
- **Alternatives:** Directional price predictions; real-time prices; a full glossary in the MVP.
- **Reason:** Predictions conflict with NFR1, may approach regulated investment advice under MiFID II, and short-term price direction is very hard to predict reliably. Risk models use daily returns, so real-time data would barely change results. A general glossary is not tied to risk and grows without limit.
- **Note:** A Phase 7 experiment may test whether a price direction classifier beats a simple baseline. Its results are documented in the repository and never shown in the app.

## D006 · Backlog tool
- **Decision:** GitHub Projects (Kanban board with issues), from Phase 0. Phases are tracked with milestones, MoSCoW priority with labels (`must`, `should`, `could`).
- **Alternatives:** Jira; Azure DevOps; no backlog tool.
- **Reason:** Everything stays in one place (code, docs, backlog and history), issues can be closed from commits, and the backlog is publicly visible in the repository. Jira would add a CV keyword but is unnatural for a solo project, and I haven't decided yet whether to target BA roles.

## D007 · API with OpenAPI documentation
- **Decision:** A small FastAPI service exposing the risk engine, as a Could in Phase 6.
- **Alternatives:** Should in Phase 6; Phase 7 extension.
- **Reason:** FastAPI generates the OpenAPI specification and the Swagger page automatically, so the extra work is small once the risk engine exists. The same API would also serve a TypeScript frontend if one is built (D001). As a Could, it doesn't put the core Phase 6 work at risk.

## D008 · Success metrics
- **Decision:** Three task-based metrics, checked once in Phase 6. M1 (I can explain in one sentence how much I could lose in a bad day), M2 (using a past fall such as March 2020, I can say whether it was within the range of earlier falls), M3 (for 2–3 macro events, I can say which of my assets are exposed and whether the data confirms it).
- **Alternatives:** Adding a behaviour metric (checking Knock-on before each investment decision); a comprehension test with 1–2 other people.
- **Reason:** The MVP is for my own use and the project focuses on data and AI. Product metrics only confirm the tool is useful to me. The main evidence of quality comes from the Phase 5 model metrics.
- **Limitation:** The metrics are self-assessed, and by Phase 6 I will already know the concepts, so they say little about whether the explanations are clear to others.

## D009 · LLM and running costs
- **Decision:** Start with a local open-source LLM running on my Mac. The code works with any LLM, so a paid API can be added later if needed (decided in Phase 4).
- **Alternatives:** A paid API with a spending limit; a local model only, with no option to switch.
- **Reason:** I don't want running costs. A local model costs nothing and keeps all data on my computer. Keeping the code LLM-agnostic avoids being locked in if the local model's quality isn't good enough.

## D010 · Database
- **Decision:** SQLite. Move to PostgreSQL later only if there is a clear need.
- **Alternatives:** PostgreSQL from the start.
- **Reason:** A single file with no setup, supported by Python out of the box, which keeps the rebuild script simple. The SQL is almost the same in both, so switching later is a small step.

## D011 · Asset universe
- **Decision:** My current holdings (NVIDIA, Flutter, Vanguard S&P 500 Acc, Vanguard FTSE All-World Acc) plus one sector ETF per sector, including energy and airlines.
- **Alternatives:** My holdings only; my holdings plus 2–3 individual stocks per sector.
- **Reason:** Scenarios like "oil rises, airlines fall" need assets in those sectors. Sector ETFs react to macro factors rather than company news, which fits the macro focus (D003), and keep the dataset small.

## D012 · Price data for my holdings
- **Decision:** Use only US-listed assets in USD. SPY represents my Vanguard S&P 500 ETF, VT represents my Vanguard FTSE All-World ETF. FLUT is used only from 2024-01-29, its NYSE listing date.
- **Alternatives:** Xetra listings in EUR (VUAA, VWCE), which only have data from 2024 and 2019; filling missing history with proxies spliced into each series.
- **Reason:** Keeps it simple. One ticker per asset, one currency, and long histories that cover the 2008, 2020 and 2022 crises. The FLUT history before the NYSE listing has implausible daily moves (up to about 80% in one day, found with code), so it is not reliable for risk measurement.
- **Limitations:** SPY tracks the same index as my ETF, but VT tracks a similar, not identical, global index. Currency risk (EUR/USD) on my holdings is not included. Assets that didn't exist during a crisis show "no data" for that crisis.

## D013 · Historical period stored
- **Decision:** Store the full price history available for each asset (FLUT only from 2024-01-29, see D012). The analysis window is decided in Phase 2.
- **Alternatives:** A common start date for all assets (for example July 2008, when VT starts).
- **Reason:** Storing more data costs nothing and avoids downloading again later. The window used for risk measurement is a Phase 2 decision.