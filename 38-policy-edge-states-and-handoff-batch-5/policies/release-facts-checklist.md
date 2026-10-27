# Release facts to confirm

Prepared 23 October 2026. **Design-ready policy routes do not mean release-ready policies.** All entries below remain unverified unless evidence is recorded by the responsible owner.

| Decision / evidence | Proposed owner | Completion test |
|---|---|---|
| Exact controller/publisher, address, monitored privacy/support/rights contacts | Product owner + entity owner | Matches contracts, store account and approved notice |
| Package ID, version/build, territories, actual shipped feature list | Lead developer | Record release-candidate identifier |
| Account creation, cloud sync, in-app browser and purchases present? | Lead developer | Inspect build; remove inapplicable policy sections |
| Complete dependency/SDK + permission inventory, including transitive SDKs | Lead developer | Record versions, settings, events, data recipients and actual network behaviour |
| Purpose, lawful basis, optionality and retention for every confirmed data category | Privacy owner + developer | Approved data table; no arbitrary retention numbers |
| Hosting/support/analytics/ads providers, locations and safeguards | Privacy owner + developer | Contracts/configuration and links recorded |
| Target age and likelihood of UK under-18 use | Product/privacy owner | Document audience assessment and appropriate design decisions |
| Actual ad partners, regional consent flow and privacy-options entry | Ads/privacy owner + developer | Test first visit, accept/refuse/change choice, regional and failure states |
| Deletion process if accounts exist | Developer + support | In-app and external request routes work, including associated data handling |
| News/data/API commercial rights, latency, caching and redistribution | Entity owner + developer | Read actual contract/terms; free access alone fails this check |
| Map preview provider/tiles/geodata, required visible attribution | Developer + rights owner | Licence fit checked; no cropped watermark or hidden required attribution |
| Each logo/photo/helmet/circuit/wallpaper and derivative | Rights owner | Item register; permitted app/display/download use; replace unresolved items |
| Public privacy HTML URL + in-app links + Play Data safety | Release owner | Public working URL, no login; declarations match actual build/SDKs |
| Final terms / consumer review and any paid offer | Entity owner + qualified reviewer | No invented legal venue, age, refund or liability terms |
| Legal links, accessibility, long text and external-link behaviour | Designer + developer | Test real device, text scaling, screen reader and offline/error behaviour |

## Keep disabled until supported

- Wallpaper Download: item-specific redistribution permission is not established.
- Any paid offer: no actual price/renewal/refund mechanism is established here.
- Claims such as “official”, “live”, “secure”, “anonymous”, “no data collected”: only after proof appropriate to the precise claim.

## Ready to remove the draft badge when

The named owner has resolved all applicable placeholders, matched policies to the release candidate, obtained necessary rights, verified platform declarations and approved the effective date. Unresolved policy copy may stay in a private Figma review; it must not be presented as a completed production policy.
