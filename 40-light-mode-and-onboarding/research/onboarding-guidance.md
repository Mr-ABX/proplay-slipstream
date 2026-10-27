# Slipstream — splash, onboarding and light-theme guidance

Checked **26 October 2026**. Primary official sources only. These are design recommendations for the proposed Flutter app, not a live implementation audit. The newly promised screenshots have not been supplied in this task; no unseen screen content is assumed.

## Proposed scope

**Splash + five onboarding destinations = six screens per theme**, or twelve dark/light views: Welcome → favourite driver → favourite team → notification choice → setup complete. The separate light copies of the seven major app screens retain their existing information/layout. Do not add account creation or additional permissions without a product requirement.

## Design decisions

| Area | Apply to Slipstream |
|---|---|
| Native launch versus branded splash | Treat the branded screen as a brief onboarding opening, separate from the platform launch resource. On iOS, keep the real launch screen visually consistent with the first app screen. Android 12+ uses its splash API, a solid window background and a masked icon area; check logo fit. Do not add an artificial hold or a second spinner just to show branding. [Android splash](https://developer.android.com/develop/ui/views/launch/splash-screen), [Apple launching](https://developer.apple.com/design/human-interface-guidelines/launching), [Apple branding](https://developer.apple.com/design/human-interface-guidelines/branding). |
| Optional setup | Make driver/team selection skippable, preserve choices on Back and allow changes later. Welcome can lead straight into a short task rather than a long feature slideshow. Returning users should bypass completed onboarding. These are applications of Apple's guidance to keep onboarding brief and optional. [Apple onboarding](https://developer.apple.com/design/human-interface-guidelines/onboarding?changes=_7). |
| Notifications | Explain the actual benefit, then hand off to the genuine OS request after an informed user action. Do not draw an imitation system alert or use a custom “Allow” to imply permission is already granted. The notification choice can be deferred; the first reminder action is a stronger contextual request point. If implementing a dedicated iOS pre-alert screen, follow Apple's single Continue/Next action guidance. [Apple notification permission](https://developer.apple.com/documentation/UserNotifications/asking-permission-to-use-notifications?changes=__7_8), [Apple permission design](https://developer.apple.com/design/human-interface-guidelines/privacy/), [Android runtime permission](https://developer.android.com/develop/ui/compose/notifications/notification-permission?authuser=90). |
| Completion | Use neutral success copy such as “You're all set. Explore Slipstream.” Never claim notifications are enabled from a Figma tap; reflect granted/denied/deferred state in the real build. Skipping favourites should still reach Home. |
| Light appearance | Use light canvas, white or subtly tinted surfaces, dark text and quiet borders. Preserve #FB010B for the brand/accent; do not mechanically invert photographs, team logos or semantic colours. Selected cards need a check/label or border as well as colour. This palette/behaviour is our design recommendation. |
| Accessibility | Target at least 4.5:1 for normal text and 3:1 for large text; test actual foreground/background pairs. Use generous logical tap areas, preferably 48×48 dp for Android, and allow text scaling. WCAG's web target minimum is a different measure and is not the Android dp recommendation. [W3C contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html), [Android touch targets](https://support.google.com/accessibility/android/answer/7101858?hl=en-GB). |

## Important colour check

Calculated with the WCAG relative-luminance formula: **#FB010B against white is 4.109:1**; against #F4F5F7 is **3.767:1**. These fail the 4.5:1 normal-text threshold. Keep the requested brand primary, but use a separate accessible action/text tone where needed: white on **#D40009 is 5.521:1**, and **#C50A14 on white is 6.127:1**. These are suggested semantic roles, not a replacement logo primary. Check gradients at their weakest contrast point.

## Developer and review checks

Verify native splash crop, first-frame continuity, system appearance, reduced-motion behaviour, resume/bypass logic, local preference persistence, complete/skip/Back routes, large text and real OS permission outcomes. A Figma animation duration does not set a required app-start delay. No new auth, location, calendar-write or tracking permission is implied.

Direct Apple HTML pages often returned JavaScript shells and Markdown fetches failed; official Apple content was recovered through indexed first-party results. The Android Views notification page timed out; its official Compose runtime-permission page was accessible. No secondary blog was used to settle a requirement. Native device testing remains necessary.
