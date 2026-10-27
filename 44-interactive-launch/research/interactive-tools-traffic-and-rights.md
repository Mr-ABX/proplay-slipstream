# Slipstream Interactive — evidence, rights and a small first launch

Checked **27 October 2026**. This is product research and rights triage, not a legal opinion or an audit of competitor analytics.

## What Formula Dream actually exposes

**Observed publisher pages:** its Interactive hub links qualifying-gap visualisation, minisector comparisons, a 3D car showroom, circuits and searchable team radio. Its Games page currently advertises **Grid Rush** and **Pit Word**, with daily resets. These are publisher descriptions, not independently tested accuracy/performance claims. [Interactive hub](https://www.formuladream.app/f1-interactive), [Games](https://www.formuladream.app/f1-interactive/games).

**Important difference:** the present Grid Rush page describes a changing-rule **3×3 grid with 25 signals**, accumulated reaction time and one ranked daily run. It is not simply a five-light start test. We should independently design Slipstream’s own reaction challenge, rather than reproduce that board, rule sequence, artwork or name. [Grid Rush description](https://www.formuladream.app/f1-interactive/games/grid-rush).

The showroom says its models follow published proportions and uses illustrative liveries; this does not establish permission to reuse those models. [Showroom](https://www.formuladream.app/f1-interactive/tools/showroom).

## Does this generate traffic?

**Unknown:** the pages do not give us verified tool-level visits, retention, acquisition cost or install conversion. Their presence in navigation, search-visible explanatory pages and links towards the app show a discoverable acquisition path, not proof that it succeeds.

**Hypothesis for Slipstream:** a fast, shareable challenge can bring repeat visits and introduce the companion app. Test it across two race weekends. Measure game starts, valid finishes, return visits, qualified app/beta clicks and completed activation where measurable; separate organic-search visits from social/referral traffic. Search Console can report clicks/impressions by page and country, but those are not install counts. [Google’s performance metrics](https://support.google.com/webmasters/answer/10268906?hl=en).

Do not present traffic estimates, follower counts or plays as revenue evidence. No claim that these tools are Formula Dream’s main traffic source is established.

## What can we build, and what needs rights?

| Item | Practical route |
|---|---|
| **Original reaction game** | Yes: write original code, layout, copy and sounds under Slipstream branding. A general idea is different from copying its expression; software/artwork can be protected. Interface appearance may also attract design protection, so avoid near-identical presentation. [UK business copyright guidance](https://www.business.gov.uk/support/intellectual-property/using-copyright-protect-creative-work/), [IPO GUI/design guidance](https://www.gov.uk/guidance/designs-examination-practice/part-b-absolute-grounds-for-refusal). |
| **Team-radio recordings/transcripts** | Not automatically reusable because another app hosts them. F1’s current guidelines assert audio/video rights and restrict reproduction. UK guidance requires permission, an acquired right or an applicable exception; attribution alone is not a licence. Do not ship a radio archive or download audio for this prototype. [F1 guidelines](https://www.formula1.com/en/information/guidelines.4EOKE9RRqevL4niTK9kWyt), [GOV.UK reuse rules](https://www.gov.uk/using-somebody-elses-intellectual-property/copyright). |
| **Telemetry, timing and APIs** | Public accessibility is not commercial clearance. **OpenF1’s current site labels free and sponsor access personal use**, directs other uses to a licensing discussion and displays CC BY-NC-SA 4.0. It does not claim ownership of underlying F1 rights. Ask for written commercial scope covering display, caching, redistribution, radio and derived graphics; paying for access alone does not settle that. [OpenF1 FAQ/access](https://openf1.org/). UK law can separately protect substantial database investment/extraction. [Database regulations](https://www.legislation.gov.uk/uksi/1997/3032/part/III/made). |
| **Cars, liveries, logos and circuit shapes** | Use original generic racing art for now. Check each model licence and team/sponsor/design rights; do not extract Formula Dream assets. F1 directs team/driver/circuit enquiries to their respective holders and prohibits its marks as game branding. An unofficial disclaimer does not grant rights. [F1 guidelines](https://www.formula1.com/en/information/guidelines.4EOKE9RRqevL4niTK9kWyt). |
| **Public leaderboard** | Start with a local best score. Usernames/identifiers can still be personal data; an online board needs clear collection/retention/deletion rules, security and anti-cheat. Do not imply a client-only score is a verified global ranking. [ICO identifiers guidance](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/personal-information-what-is-it/what-is-personal-data/what-are-identifiers-and-related-factors). |

## Recommended priority

1. **Launch Reaction:** a short original challenge with random delay, false-start handling, five-round median and consistency. Label it recreation, not professional-driver training or a medical/ability assessment. Browser timing precision is not equivalent to controlled hardware measurement. [Timing API](https://developer.mozilla.org/en-US/docs/Web/API/Performance/now).
2. **Weekend planner:** timezone/session clarity complements the app’s core repeat task; use a cleared schedule source.
3. **Later experiments:** an original flag/rules quiz and a clearly hypothetical pit-stop decision puzzle. Test usefulness before building a broad games catalogue.
4. **Defer:** live telemetry visualisers, radio archives and branded 3D cars until funded maintenance and rights are clear.

**Positioning recommendation, not a proven unique claim:** “Plan the weekend. Follow the grid. Play between sessions.” Wallpapers and the future in-app game should be labelled according to their actual availability; do not advertise them as shipped merely because this web prototype exists.

