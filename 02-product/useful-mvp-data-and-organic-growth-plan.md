# ProPlay — useful MVP, data automation and organic growth

Prepared 7 October 2026. Recommendations are testable hypotheses, not proven market gaps or forecasts. No app code, backend or API integration was inspected or built. Public source terms below were checked today; providers may change them. No account, API subscription or commercial permission was obtained.

## Resolve the Sensor Tower screenshot

The supplied screenshot explicitly labels both KPI cards **Worldwide • Last Month**. Therefore the <$5k revenue estimate is for last month worldwide, not lifetime or UK-only. Under $5k includes possible zero. The separate 10K–50K installation band is cumulative installation metadata, not monthly downloads or active users. Selecting United Kingdom does not override the cards' explicit scope. The exact date boundaries were not exposed. See the research comparison for all six profiles and store-only revenue coverage.

## Is there an audience?

There is strong evidence of a substantial F1 audience, but no proof of ProPlay's product-market fit. FIA reported a global fanbase of 827 million in July 2025. This is a dated industry-reported estimate, not today's independently verified count or the number willing to install/pay for our app. [FIA statement](https://www.fia.com/news/formula-1-commission-meeting-22072025-media-statement).

The 2025 official fan survey received over 100,000 responses across 186 countries, from self-identified highly engaged fans. It offers audience insight, but self-selection means its answers cannot be treated as a representative adoption/conversion rate for all fans. [Survey announcement](https://www.formula1.com/en/latest/article/formula-1-and-motorsport-network-unveil-2025-global-fan-survey.4YqMebNy8BLaapyJfjzDXO.).

Our relevant question is narrower: can we reach a defined group, solve a recurring problem better than their existing tools, retain them and cover costs? Founder fandom since 2018 helps editorial judgement; it does not establish distribution or willingness to pay. A giant audience does not make an interchangeable app viable.

## Proposed first audience and benefit

Start with **English-speaking fans who follow races but cannot watch every session**, initially recruitable through the founder's UK network. This is a recruitment and positioning hypothesis, not a verified UK market gap. Interview adults in this segment before committing. If Pakistan is easier to recruit, test separately rather than mixing geographic results. Do not presume an Urdu preference without evidence.

Proposed promise: **Know when to watch, what matters, and catch up without unwanted spoilers.**

| User's task | Small feature to test | Specific benefit | What must be validated |
|---|---|---|---|
| Find the next session | Local-time weekend card, timezone label, calendar/reminder | Fewer searches and missed sessions | Existing calendar may already solve it; verify reminder reliability |
| Catch up later | Explicit spoiler setting with a manual reveal action | User controls when results appear | Notifications, widgets and previews must also avoid spoilers |
| Understand the weekend | Original short brief: three storylines, one explained rule, source links | Less effort understanding why events matter | Users may prefer an existing creator; test comprehension and return use |
| Follow a favorite | Favorite-driver filter and a focused update card | Less irrelevant information | Avoid excessive data/feed costs and noisy alerts |

Build only the smallest journey that demonstrates the promise. Widgets can follow if users specifically value glanceability. Defer live telemetry, team radio, broad chat, merchandise inventory and a second sport. Weather is optional, not essential. Generic news, wallpapers and a large feature count are weak differentiation by themselves.

## Data sources: access versus commercial permission

| Source | Useful role | Verified access facts | Commercial decision |
|---|---|---|---|
| Jolpica | Race schedule/results/standings candidate; Ergast-compatible structured data | Published unauthenticated limits: 4 requests/second, 500/hour. Terms specify free non-commercial access and CC BY-NC-SA 4.0 | Contact provider for commercial use and establish permission scope before release; technical accessibility is not approval |
| OpenF1 | Historical session analysis; live-data experiments | Historical sessions since 2023 accessible without authentication; homepage personal-use live sponsor tier €9.90/month | Both tiers are labelled personal use. FAQ directs other uses to a licensing discussion; paying the sponsor tier does not establish commercial rights |
| API-Sports Formula-1 | Alternative structured race-data supplier to evaluate | Advertises a free 100-request/day plan | Terms expressly do not grant publication/commercial competition rights. Request the exact permissions and coverage; no assumption a paid plan solves rights |
| Open-Meteo | Optional weather forecast by circuit coordinates | Free hosted tier non-commercial; commercial hosted use requires subscription. Weather data is CC BY 4.0 with attribution | Differentiate hosted-service terms from data licence. Confirm commercial plan and attribution; do not call forecast measured track weather |
| Original editorial | Briefs, explainers and social posts | Created by our team, with independently checked facts and source links | Human review and asset permissions still required; attribution is not permission to copy articles/photos |

Sources: [Jolpica documentation](https://github.com/jolpica/jolpica-f1/blob/main/docs/README.md), [terms](https://github.com/jolpica/jolpica-f1/blob/main/TERMS.md), [limits](https://github.com/jolpica/jolpica-f1/blob/main/docs/rate_limits.md); [OpenF1 homepage/FAQ](https://openf1.org/), [API documentation](https://openf1.org/docs/); [API-Sports offer](https://api-sports.io/sports/formula-1), [terms](https://api-sports.io/terms); [Open-Meteo pricing and licence distinctions](https://open-meteo.com/en/pricing).

Formula 1's own guidelines assert rights over timing/results/statistics and restrict substantial commercial reproduction, as well as app use of its other IP. This is the rights-holder's published position, not a court ruling about every isolated fact. Scraping official data or using public logos/radio/photos is not a permission shortcut. Confirm data and asset rights for the intended product with the relevant provider/rightsholder and appropriate advice. [Official guidelines](https://www.formula1.com/en/information/guidelines.4EOKE9RRqevL4niTK9kWyt).

**No commercially cleared free F1 feed was established in this check.** Free technical access can help evaluate feasibility within its terms; a business release needs a resolved rights path. A provider's software licence does not automatically license upstream sports data. Founder should first disclose the current app's feed and agreements; replacement work may be unnecessary.

## How updates should work

Proposed architecture: **permitted supplier → scheduled backend import → validation/database/cache → app cards and reminders**. Original briefs go through a small content-management form into the same backend. API credentials remain server-side. User screens should not each independently request an external supplier on every refresh.

| Information | Proposed operating method | Human responsibility |
|---|---|---|
| Calendar/session times | Import ahead of weekends and refresh for changes, respecting terms/quotas | Review changed/cancelled sessions and resolve conflicting sources |
| Results/standings | Import after sessions when available, distinguish provisional/final | Handle corrections/penalties and stale data |
| Local time/countdown | Store UTC instants; convert to device timezone using standard timezone support | Verify UK daylight-saving and timezone-change cases |
| Reminders | Schedule from validated sessions; reschedule/cancel on changes | Check opt-in, duplicates, delivery and spoiler policy |
| Weather, if justified | Cache a permitted provider's forecast on a suitable refresh interval | Label forecast versus observation and show freshness |
| Briefs/social posts | Original writing or assisted draft, editorial review, publish through CMS | Fact-check, source, permissions and meaningful interpretation |

This avoids retyping every schedule/result into every app screen. Manual exception handling and editorial work remain. A tiny pilot can use manually checked schedule records while source permissions are resolved, but manual copying is not an exemption from rights and sourcing requirements.

Quality controls: stable session IDs; source and fetched-at fields; timezone-aware dates; stale labels; provisional flags; validation of changed schedules; retry/backoff within quota; last-known data with its date; alert an operator on failed imports; an override/correction log. Never present stale data as live. A scheduled notification is not evidence it arrived. No uptime or latency promises until measured.

Illustrative caching arithmetic: one shared supplier fetch every 30 minutes is 48 requests/day; several endpoints and pagination increase that count. This is an engineering example, not a sufficient race-day refresh plan or a claim the free tier covers our product. Quota, caching permission and acceptable freshness must be evaluated together.

## Organic content connected to actual use

Start with one primary social channel chosen from interviews and reachable fans, not every platform. Make a small repeatable race-weekend series; do not require daily filler.

| Moment | Original content format | Useful app action | Measurement |
|---|---|---|---|
| Before the weekend | One clear storyline/explainer plus local-time schedule illustration | Open the upcoming weekend card; optionally save/remind | Tagged link → activated user |
| Before qualifying/race | Short explanation of one factor to watch | Open the relevant brief or permitted reminder | Brief use and repeat sessions |
| After the race | Clearly marked spoiler post or spoiler-free catch-up invitation | Choose whether to reveal and read the original recap | Recap use; spoiler complaints |
| Between races | Reply to a recurring fan question with original diagram | Open the relevant explainer | Saves/shares plus actual activated users |

Use original graphics, analysis and owned/cleared assets. Do not assume editing broadcast clips, using screenshots or crediting a photographer permits reuse. Copying competitors' scripts/artwork is outside the strategy. Repurpose our own researched brief into a carousel or short narrated video to reduce workload. Any automated draft remains subject to human checks, especially results, penalties and regulation claims.

Content reach is acquisition; app value must supply retention. Track **tagged content click → first useful action → next race-weekend return → paid test**. Views, followers and downloads alone do not establish business success. Use event definitions that can be audited, deduplicate people, and avoid unnecessary personal data.

## Learning from rivals without assuming easy scale

Borrow patterns: readable cards, reminders, freemium, original explainers and useful widgets. A gap is established when target users repeatedly experience a problem, have a weak workaround and prefer our solution after using it. A competitor missing a feature can also mean demand is low or delivery is costly.

Combining every rival's best feature often combines their engineering, content, data and moderation costs too. Public success does not reveal retention, failed tests, acquisition spending, rights agreements or profit. Reproducing surface features does not reproduce distribution. The practical shortcut is narrower scope and fast learning; invention is unnecessary, but a specific advantage must be observable.

## Four-week decision experiment

Timing depends on actual race dates and existing build quality; use two upcoming race weekends, not an arbitrary deadline if races are unavailable.

1. **Setup:** obtain current feed/rights and tester evidence; interview 10–15 adult target fans about the last race weekend and tools already used. Define one priority inconvenience, measure it and document the budget.
2. **Prototype:** reuse current build if viable; test the schedule/spoiler/brief journey with five fans. Fix confusing steps and reliability failures. Do not redesign the entire UI first.
3. **Pilot:** recruit 20–30 external adults in the chosen segment, with consent and measurable activation. Publish three useful original content items per weekend. Record acquisition sources and invitees who never activate.
4. **Decide:** inspect cohort return at the next race weekend, actual useful actions, requests and existing alternatives. Test one real optional paid benefit only after permissions/billing are ready. Measure support/content hours and costs.

Illustrative decision rule, not an industry benchmark: among 20 people who completed a meaningful first action, seek at least eight unprompted next-weekend returns and five specific examples of a task improved. If only prompted friends return, change the proposition. If users return but nobody pays, test a different benefit/business model rather than declaring subscription fit. Real paid pilot purchases help, but a handful cannot establish sustainable revenue. Schedule/rights failures are release blockers regardless of engagement. A missed threshold diagnoses this experiment, not the entire F1 niche.

The product owner should own interviews, scope, backlog and evidence review; the developer owns import reliability/timezones/reminders; an explicitly assigned editor owns briefs; the founder owns access, funding, rights decisions and recruitment. These are distinct workloads. Record actual hours before promising ongoing daily content or broad community operations.
