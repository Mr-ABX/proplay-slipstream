# AdMob, rewarded ads and team radio — practical answer

Checked 27 October 2026 against the primary sources linked below. No Google account, ad unit, public service, radio licence or commercial permission was created by this work.

## 1. Do we need an approved AdSense website first?

**Generally, no.** AdMob needs a Google publisher account for payment; Google creates one during signup if needed. Website AdSense monetisation is a separate activation. An existing AdSense account with approval, access, verification or policy problems can affect AdMob signup, so resolve those rather than making duplicate accounts. [Google: publisher-account relationship](https://support.google.com/admob/answer/7356173?hl=en-GB), [website activation](https://support.google.com/admob/answer/6023158?hl=en-topic), [signup errors](https://support.google.com/admob/answer/7356424?hl=en).

It is a different process, not a guarantee of easier approval. For Slipstream, the practical order is:

1. Use the correct publisher/operator identity and payment details. Complete the account checks shown by Google. [Account setup](https://support.google.com/admob/answer/15948559?hl=en).
2. Add the Android/iOS app and link its supported public-store listing when ready. An unpublished app can be added for development, but adding it does not establish monetisation approval. [App setup/readiness](https://support.google.com/admob/answer/9989980?hl=en-GB).
3. Put Google's actual personalised app-ads.txt entry on the developer domain associated with the store listing, then request verification. New apps need ownership verification and app-readiness approval before full ad serving. Do not publish invented publisher IDs. [Verification](https://support.google.com/admob/answer/14538460?hl=en-GB), [file setup](https://support.google.com/admob/answer/9363762?hl=en).
4. Integrate the Flutter Google Mobile Ads SDK and use Google's **test ads** during development. Set up required privacy messages/choices with UMP and check whether ads can be requested. [Rewarded integration/testing](https://developers.google.com/admob/flutter/rewarded), [Flutter consent implementation](https://developers.google.com/admob/flutter/privacy).
5. Check the app's policies, privacy disclosures, target audience and actual ad behaviour before enabling production IDs. Approval and eligible ad requests still do not guarantee meaningful earnings. We have no measured Slipstream traffic, fill rate or eCPM to forecast revenue.

AdMob belongs in the **native mobile app**. The ordinary browser landing page is a different monetisation surface; putting an AdMob ID into this HTML is not a web-ad integration. The current web games have no ad SDK or tracking. For the browser-game website, Google’s **AdSense H5 Games Ads** is a separate by-application route: it requires an approved AdSense account, and H5 acceptance is not guaranteed. Its Android WebView/AdMob integration also requires the appropriate SDK setup; it is not enabled by pasting a publisher ID into a page. [H5 signup requirements](https://support.google.com/adsense/answer/1705831?hl=en-GB), [H5 overview/platform scope](https://support.google.com/adsense/answer/9959170?hl=en-GB).

## 2. Rewarded ads without damaging the games

Google requires clear reward/action disclosure and affirmative opt-in for standard rewarded ads. Cash or equivalent direct monetary rewards are prohibited. Use the SDK's earned-reward callback; server-side verification can be added for appropriate reward validation. Do not test by clicking production ads. [Reward policies](https://support.google.com/admob/answer/7313578?hl=en), [Flutter implementation](https://developers.google.com/admob/flutter/rewarded).

**Our product recommendation:** finish the run first. Offer an optional cosmetic unlock, or a hint in clearly unranked word practice. Never interrupt a live reaction/timing round. Do not sell extra daily guesses, time reductions or score multipliers into a shared ranked board. Keep ordinary play usable without accepting an ad; do not invent artificial limits just to force ad views. These fairness choices are our design recommendations, not a claim that Google mandates our exact scoring rules.

With a Flutter WebView, the native host should own the ad lifecycle and confirm earned rewards. Pause/cancel gameplay before presentation. Do not trust arbitrary JavaScript messages or a client-supplied “reward earned” flag. No reward or native ad bridge has been implemented in these prototypes.

## 3. How to add real team radio safely

**Get the rights before building a public radio archive.** F1's published guidelines assert rights in audio and restrict copying/reproduction. A free URL, payment for an API, a disclaimer or attribution does not itself establish commercial publication permission. OpenF1 currently describes personal/non-commercial uses, directs other uses to a licensing discussion and says it does not own the underlying F1 rights. [F1 guidelines, sections 2 and 3](https://www.formula1.com/en/information/guidelines.4EOKE9RRqevL4niTK9kWyt), [OpenF1 access/FAQ](https://openf1.org/).

Ask a rights holder or supplier for a written proposal covering:

- The **chain of rights**, not just permission to call the API.
- Slipstream's Android, iOS and web uses; countries; ads/subscriptions; users and licence term.
- Live versus delayed/archive clips, clip duration and permitted editing.
- Streaming, caching, downloads/offline access and retention/deletion.
- Transcription, translation, summaries/AI use and required credits.

F1 lists a licensing enquiry route at **brandprotection@f1.com** and asks commercial proposals to include financial details. That is an enquiry route, not confirmation of availability or price; no email was sent. [Official licensing guidance](https://www.formula1.com/en/information/guidelines.4EOKE9RRqevL4niTK9kWyt).

**After permission:** let the backend request permitted metadata; use provider-authorised audio delivery or your own licensed delivery, enforce territory/expiry/cache limits, and show the required attribution. A backend or signed URL improves delivery control but does not create rights. Do not scrape, rehost competitor clips, treat transcripts as a rights workaround, or remove source controls.

**Until then:** use ordinary external links to authorised publishers, subject to their terms. For game atmosphere, commission original fictional engineer cues with rights-cleared voices and scripts, labelled as fictional; do not clone a real driver or present it as real team radio. No radio audio is included in this batch.
