# Slipstream social kit — platform guidance

Research checked 23 October 2026. Scope: organic static templates and video covers for Instagram and WhatsApp; no publishing or account changes.

## What we should build

These are **Slipstream design recommendations**, not claims that the platform requires these exact export sizes.

| Template | Working/export size | Use |
|---|---:|---|
| Portrait feed / carousel | 1080 × 1350 (4:5) | Main Instagram education, weekend schedule, results and product posts. Use one consistent ratio across each carousel to simplify reuse and review. |
| Square update | 1080 × 1080 (1:1) | Compact Instagram/WhatsApp update, poll prompt or sharing card. |
| Story / Reel cover | 1080 × 1920 (9:16) | Full-height composition, with a separate cover-safe title position. A still cover is not a finished Reel/video. |

Use portrait as the default feed family, square for concise sharing, and vertical for Stories and covers. Do not promise that one export will display identically in feed, profile grid, Reels grid, Stories and WhatsApp previews.

## Instagram: verification limits and practical decisions

**Access limitation:** Instagram’s photo-resolution and Reel-size Help pages returned HTTP 429 on this check. Meta’s Stories specification pages redirected to login/temporary-block pages. Therefore this research **does not freshly verify Instagram’s entire current supported aspect-ratio range**, current carousel maximum, cover-pixel rule or a universal safe zone. Do not present the older “4:5 maximum” as a confirmed current rule; do not present 3:4 as unsupported. The selected 4:5, 1:1 and 9:16 authoring families are deliberately conservative design choices pending an upload-preview check.

Official pages to recheck before publication:

- [Instagram: image resolution of photos](https://help.instagram.com/1631821640426723) — attempted 23 October 2026; HTTP 429.
- [Instagram: Reel size and aspect ratios](https://help.instagram.com/1038071743007909) — attempted 23 October 2026; HTTP 429.
- [Meta: Instagram Stories image ad specifications](https://www.facebook.com/business/ads-guide/image/instagram-story) — attempted 23 October 2026; login/temporary-block response. Ad rules must not automatically be labelled organic-post rules.
- [Meta: Stories design requirements](https://www.facebook.com/business/help/2222978001316177) — same access restriction.
- [Meta: Instagram content publishing](https://developers.facebook.com/docs/instagram-platform/content-publishing/) — attempted 23 October 2026; HTTP 429. API/scheduler acceptance can differ from the native composer and should be tested in the tool actually used.

**Recommended crop/safe-area approach:**

- Keep headline, Slipstream mark, essential data and face focal points away from the canvas edges. Provide editable, non-exporting guide layers.
- For 9:16, label the guides **“Slipstream working guides — verify in app”**. UI can cover the top, bottom and right edge; do not claim a universal official pixel-safe rectangle.
- Keep Reel-cover title and main subject within a compact central area. Test the actual profile/grid crop and full-screen view before publishing; a full-height cover alone does not guarantee readable thumbnails.
- Avoid placing critical information only in a bottom footer. Put the source/date in the caption as well as in the artwork.
- Design covers and carousel starts to remain meaningful when cropped. Avoid split-grid artwork that relies on adjacent profile tiles aligning.
- Keep the finished carousel’s slides at one ratio as a workflow choice; this is not a newly verified platform restriction.
- Export a still cover plus a clean title/end-card for the eventual video editor. Do not count a cover as a produced Reel.

## WhatsApp: verified channel behaviour and reuse

**Verified official-source facts:** WhatsApp Channels are one-way broadcasts supporting text, photos, videos, stickers and polls. Followers can react and vote. WhatsApp’s current Channels page says notifications are muted by default; it also supports distributing the channel link/QR through Status and chats. These are platform capabilities, not a guarantee of reach. [WhatsApp introduction to Channels](https://blog.whatsapp.com/introducing-whatsapp-channels-a-private-way-to-follow-what-matters), [current Channels page](https://www.whatsapp.com/channels), accessed 23 October 2026.

**Design recommendation:** reuse the square/portrait art with a short native caption, a useful fact and one clear link. Do not rely on a “link in bio” CTA, a drawn button that is not clickable, or an Instagram carousel swipe sequence to communicate the whole message. Rebuild polls with WhatsApp’s native poll feature when publishing; a poll-looking image is only an illustration. A Story-sized card can be adapted for Status, but Channels and Status are separate placements. No official channel-image pixel requirement was established in the accessible sources, so 1080 square is a recommended reuse format, not an official WhatsApp specification.

## Publication checks

1. Preview each export in the real account/composer and intended crop before posting; test scheduler/API separately if used.
2. Confirm dates, session timezone and source; publish one clearly labelled timezone per card.
3. Verify image/logo/data permissions. Attribution and an independence disclaimer do not themselves grant rights.
4. Keep explanatory content readable without tiny text or relying on red/green colour alone.
5. Add platform-native caption, alt text/accessibility description where available and the correct destination link. Mockup polls/buttons are not functional controls.

No specification uncertainty above blocks creating editable review templates. It does prevent labelling those templates “officially platform-certified” without the final preview checks.
