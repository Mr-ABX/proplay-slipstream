# ProPlay F1: monetisation and unit economics

Prepared 7 October 2026. Suitable for sharing after founder review. **All numerical scenarios are illustrative sensitivity tests, not forecasts, evidence of ProPlay traction, competitor revenue estimates or vendor quotations.** Current audience, geography mix, retention, costs, willingness to pay and licences are unknown.

## Commercial judgment

Ads and subscriptions are payment mechanisms, not reasons to use an app. The commercial question is whether a specific fan group repeatedly gets something valuable enough to return for and, for a smaller subset, pay for. An empty community provides little social value. Generic results/news are difficult differentiation hypotheses when free alternatives already exist; validate the exact unmet need before building more screens.

For the first experiment, favour **one community use case and a measurable repeat behaviour**: for example a moderated race-week discussion group around an original briefing and hosted Q&A. That is a hypothesis, not proof of a market opportunity. Test it manually with recruited fans before adding a paid tier. This respects the founder's preference to avoid games; prediction and fantasy mechanics are outside the initial scope. Keep the founder's desire for a second income separate from the evidence that consumers will fund it.

## How revenue models would work

| Model | What users or buyers purchase | Evidence needed | Main economic constraint |
|---|---|---|---|
| Ads | Advertisers buy attention from eligible users | Retained audience, country/format mix, actual filled impressions and net eCPM | Low revenue per user at light ad loads; attention and trust cost |
| Consumer subscription | An ongoing useful premium benefit | Real willingness to pay and repeat use | Conversion, refunds, renewal/churn, tax and store fees |
| Sponsorship | A relevant brand buys defined exposure/activation | Verified audience, suitability and measurable deliverables | Sales effort, brand safety, concentration and contract costs |
| Merchandise | Buyers purchase a physical product | Demand at price, original/legal designs and delivered margin | Stock, returns, fulfilment, consumer duties and rights clearance |
| Affiliate commerce | Partner pays a commission for an attributed purchase | Approved partner, permitted links, traffic and actual conversion | Attribution, cancellations and disclosure |

For subscriptions, ad-free access is an obvious benefit but is not automatically worth paying for. Private groups, better personalisation or original explainers might help only if fan interviews and tests show that they solve a real problem. Do not paywall basic safety/reporting, or describe premium features as validated before a paid test.

Do not assume merchandise is safer than an app: logos, driver identities, team branding and other rights can create different clearance requirements, and physical commerce adds a new operating system. The existence of a competitor shop establishes a revenue channel; it does **not** establish how much it earns or whether merchandise exceeds its app revenue. Keep such claims marked unknown unless accounts or reliable disclosed evidence become available.

## Advertising model: show the whole funnel

Google defines eCPM as earnings per thousand impressions. Its AdMob guidance also distinguishes requests, match rate and displayed impressions; a request does not guarantee an impression. [AdMob eCPM definition](https://support.google.com/admob/answer/15337570?hl=en) and [requests, match rate and impressions](https://support.google.com/admob/answer/6168758?hl=en).

Use publisher earnings eCPM from the dashboard, not an advertiser's CPM. Do not subtract an assumed network cut again if the supplied metric already represents publisher earnings. Estimated earnings can differ from finalised payment. Actual country mix, format, demand, consent, invalid-traffic adjustments and race season all matter; no representative ProPlay eCPM has been measured.

Definitions:

- **MAU:** unique monthly active users, not lifetime downloads or Instagram followers.
- **d:** average DAU / MAU. Using 20% means average DAU is one fifth of MAU; it does not mean only 20% ever use the app that month.
- **q:** share of MAU on an ad-free paid tier.
- **r:** attempted ad opportunities per active user per day.
- **f:** matched/fill fraction of requests.
- **v:** displayed-impression fraction after matching. This includes failed rendering or an ad not actually shown.
- **e:** publisher earnings per thousand displayed impressions, in GBP.

Illustrative formula:

`impressions = MAU × (1 − q) × d × 30 days × r × f × v`

`ad earnings = impressions / 1,000 × e`

This approximation assumes paid and free users have the same activity ratio. Replace it with actual free-user DAU and measured impressions once available. If using a single effective served-impression fraction instead of separate f and v, do not apply both again.

Sensitivity below assumes **no subscribers**, d = 20%, r = 3 opportunities/day, f = 80%, v = 90%. None of those assumptions is a benchmark. “Three opportunities” is arithmetic, not a recommendation for intrusive placement.

| MAU | Average DAU | Monthly displayed impressions | At £1 eCPM | At £3 eCPM | At £5 eCPM |
|---:|---:|---:|---:|---:|---:|
| 1,000 | 200 | 12,960 | £12.96 | £38.88 | £64.80 |
| 10,000 | 2,000 | 129,600 | £129.60 | £388.80 | £648.00 |
| 50,000 | 10,000 | 648,000 | £648.00 | £1,944.00 | £3,240.00 |

That table does not prove ads cannot work; it shows why “we will put ads in” is not yet a funded business plan. Raising ad load may reduce retention and future impressions. Choose a placement policy and measure retained users, complaint rate and earnings together. Never incentivise invalid clicks.

## Subscription model: consumer spend differs from receipts

Google's current official fee page shows updated regional rules. For UK, EEA and US transactions, the rollout date is **30 June 2026**; automatically renewing subscriptions show a **10% service fee plus a 5% fee when using Google Play Billing**, for new and existing installs. Other markets awaiting rollout still show 15% for automatically renewing subscriptions. In-app purchases and external purchase arrangements have other conditions; do not assume one universal fee. [Google Play service fees, checked 7 October 2026](https://support.google.com/googleplay/android-developer/answer/112622?hl=en).

The example therefore uses **15% combined Play charges** for a UK consumer billed through Google Play. Verify the applicable product, territory, billing method and console agreement before launch; Apple and web checkout require their own models. The standard UK VAT rate is 20%. Google says it collects/remits VAT for UK and EU customers' app sales under the described Play arrangement. [UK VAT rates](https://www.gov.uk/vat-rates); [Google Play tax information](https://support.google.com/googleplay/answer/2850368?hl=en-GB). This does not settle ProPlay's company tax, registration, service-fee tax or other territories' treatment.

Illustrative assumptions: £3.99 monthly consumer price including UK VAT; 2% of gross billed value refunded; 15% combined store/billing charges applied to retained ex-VAT value. Refund fee treatment and actual fee bases must be reconciled to settlement statements. Use these as explicit model assumptions, not an exact settlement prediction.

`net monthly receipts per initially billed subscriber = £3.99 / 1.20 × (1 − 0.02) × (1 − 0.15) = £2.769725`

| At 10,000 MAU | 1% paid share | 2% paid share | 5% paid share |
|---|---:|---:|---:|
| Initially billed subscribers | 100 | 200 | 500 |
| Gross consumer billings | £399.00 | £798.00 | £1,995.00 |
| Receipts after model VAT/refunds/fees | £276.97 | £553.95 | £1,384.86 |

Paid share is a current stock of subscribers, not a one-time conversion event. Track new buyers, renewals, cancellations, payment failures, cohort retention and refunds separately. Monthly subscribers who cancel during the off-season do not contribute a full year of revenue merely because they subscribed once.

## Combined worked example — include labour

At **10,000 MAU**, 2% ad-free paid share, the ad assumptions above and £3 eCPM, advertising falls to **£381.02** because 200 paid members no longer receive ads. Subscription receipts are **£553.95**. Combined monthly receipts are **£934.97**, before operating expenses and corporation/income tax.

Illustrative calendar-month operating budget, chosen to make labour visible. This is a **broader experienced product-lead cost sensitivity** at £37.50/hour. A separate sensitivity below uses the proposed £750/48-hour four-week pilot, subject to actual fit, experience and budget:

| Item | Example monthly amount | Status |
|---|---:|---|
| Product lead | £1,950 | 52 hours × illustrative £37.50; separate cost sensitivity, not the proposed trial fee |
| Engineering maintenance | £1,200 | Arbitrary placeholder; obtain actual team commitment |
| Community moderation/operations | £600 | Placeholder, not enough evidence to claim full coverage |
| Content production | £300 | Placeholder; production scope unknown |
| Baseline infrastructure | £350 | Placeholder, separate from usage cost |
| Accounting/tools | £150 | Placeholder |
| Fixed subtotal | **£4,550** | No claim of a sufficient or market-priced budget |
| Variable usage/support cost | **£400** | Illustrative £0.04 × 10,000 MAU |
| Total included costs | **£4,950** | Before excluded costs below |
| Result | **−£4,015.03** | £934.97 − £4,950 |

This is not a ProPlay loss forecast; its actual costs and MAU are unknown. It illustrates that unpaid founder/contractor labour can hide a non-viable model. If your services are currently unpaid, cash burn temporarily decreases but economic cost does not disappear.

**Tailored trial-price sensitivity:** £750 for each four-week block is £812.50 per average calendar month, rather than £1,950. Replacing only that labour line reduces included fixed costs to £3,412.50, total included costs at 10,000 MAU to £3,812.50, and the example result to **−£2,877.53/month**. Under the same unchanged model, arithmetic break-even falls to approximately **63,789 MAU**. This still excludes the unquoted costs below and does not claim that the lower fee is a sustainable long-term price for the user or sufficient capacity for all work.

Excluded/unquoted: initial development, redesign, licences/data feeds, legal clearance, paid acquisition, founder labour, insurance, fraud/security incidents, localisation, any fee tax/withholding, exchange fees and corporation/income taxes. Record each as **unknown**, not zero. For sensitivity, 100 founder hours valued at an illustrative £25/hour adds £2,500 economic cost; this is not a market salary or an actual cash payment. Paid acquisition must have its own explicit budget.

## Break-even sensitivity, not a growth forecast

Under that joint model, expected receipts per MAU are £0.0934969, comprising £0.0381024 ads and £0.0553945 subscriptions. After the illustrative £0.04 variable cost, contribution is **£0.0534969 per MAU per month**. With £4,550 fixed costs, arithmetic break-even is about **85,052 MAU**. It assumes unchanged retention, paid share, activity, ad yield, costs and no excluded costs. At that scale moderation/engineering may cost more, so the figure is not a target you can guarantee.

Holding MAU at 10,000 and all other assumptions constant, the included £4,950 budget would require approximately **1,671 billed subscribers**, or **16.7% paid share**, allowing for ad revenue displaced by each ad-free subscriber. This high illustrative requirement is a reason to test willingness to pay and cost structure, not an asserted achievable conversion.

To see acquisition constraints, use a deliberately simple example: if each month's subscription receipt stays £2.769725 and monthly churn is a constant hypothetical 10%, expected gross lifetime receipts under a geometric approximation are £2.769725 / 0.10 = **£27.70**. This is before service costs, ad revenue foregone, discounts and acquisition spend. It does not justify a £27.70 CAC. Net contribution LTV must exceed fully loaded CAC by a chosen buffer, and payback must fit cash runway. Short race-season cohorts and variable churn can make that approximation inappropriate.

## Monetisation experiments and decision gates

1. **Verify repeat demand first.** Recruit a small intentional fan cohort, state its audience definition, and observe multiple race-week cycles plus an off-week. Measure meaningful participation and return by cohort; installs alone do not satisfy this gate.
2. **Ask about existing spend and alternatives.** Interview fans about actual behaviour. “Would you pay?” is weak evidence. Test a concrete offer, price and benefit with clear availability/refund terms and an ethical opt-in.
3. **Test one paid promise.** Choose a feature that repeatedly saves time, supports identity/community or supplies original value. Compare paid interest and sustained use, not just reactions to a mockup. No invented success percentages: choose thresholds before the test from runway and the model.
4. **Introduce modest ads only when measurement and privacy dependencies are met.** Obtain actual publisher eCPM and displayed impressions per free MAU by country/format; compare retention against an appropriate no-ad baseline.
5. **Sell sponsorship only with evidence.** A founder can explore a pilot with a relevant local partner, but deliver audience reporting and transparent advertising disclosure. Sponsorship cash should not be projected before a buyer and terms exist.
6. **Investigate merchandise through rights-cleared demand tests.** Start with original designs, supplier quotes and contribution arithmetic; avoid stock purchases on the strength of a competitor's visible shop.

A merchandise order model should deduct tax, manufacture, shipping subsidy, packaging, payment fees, expected returns/defects, customer service, rights/licensing and acquisition. A £30 sale with £20 of combined variable expenses contributes £10 before overhead only if those inputs are actually evidenced. No competitor margin is claimed here.

## Inputs required from the founder

Request current analytics and a complete cost/runway sheet; store account/entity and billing setup; target countries; user age assumptions; real content/data rights and costs; moderation plan; who pays each team member; intended premium benefit; and any evidence of prior subscribers or sponsors. Ask for finalised ad statements if ads have run. Build the first financial forecast only after those inputs, with low/base/high cases explicitly connected to measured retention and costs.

The strongest immediate commercial deliverable is a credible experiment and cost plan, not a large revenue number. A focused fan product may become useful; the information available does not yet establish a sustainable second income for the founder or unpaid operating equity for you.
