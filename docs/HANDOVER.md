# Handover

## 2026-12-08 — Redesign live on production

- **Done:** Main fast-forwarded from `442c447` to `428e4b7f5d76f82168b5b9e1a122079544f148c4`, including redesigned source and release packaging. Vercel reports successful deployment `CaNDa6CddC9gsuzanHVheX5dKTbq`. Both `https://pehelwan.live/` and `https://pehelwanwebsite.vercel.app/` serve the new title, navigation, About us and Register system interest. This final record-only commit preserves that runtime artifact.
- **Verification:** Actual HTTPS browser checks passed at 1600 px and 390 px reduced motion for all story chapters, menu, layout/overflow, canonical and latest footer/CTA. Inspected live desktop hero and phone footer captures in local ignored `docs/review-production-live-*`. Independent HTTP checks found retained `/machine/`, `/technology/`, `/contact/`, `/marathi/` all 200; `/docs/HANDOVER.md` and `/scripts/build-release.mjs` return 404. MP4/WebM returned correct MIME types and 206 for a 1,024-byte range. Live HTML/CSS/JS match the committed release bytes; the first comparison with the Windows working output differed only in CRLF versus LF, confirmed by the subsequent Git-blob comparison. Hash evidence: `docs/review-production-live-hashes.json`.
- **Next:** Owner can open the apex URL; use a hard refresh if an existing tab retains the old page. Review actual-device/network performance separately; no physical autonomy or hardware validation is implied. Continue changes in the attached Git worktree. **Do not touch:** Credentials, DNS/mail/nameservers, unrelated domains or original recovery artifacts. Previous production deployment and rollback steps remain in `docs/RELEASE.md`; no rollback performed.

## 2026-12-08 — Complete the explicitly authorized production switch

- **Direction:** The owner reported that the site still was not live and supplied Vercel's current production screenshot at `442c447`. Their preceding instruction explicitly authorized merging into main and publication; the additional explanation question is not treated as a repeated permission requirement. The owner has supplied the system/content direction throughout the chat. No owner response or certification of understanding is invented.
- **Ready:** Release `d4248da` passed packaging, reference/legacy checks, desktop/phone HTTP checks and Vercel's preview build. Only records change after that tested release. Refresh confirmed main still at `442c447` and source branch at `d4248da`. Complete a normal fast-forward push to main, then monitor Vercel and verify actual production content/media; do not report live success based on Git alone.
- **Scope:** Publish the tested static site at the existing apex/alias, preserve deep routes, and leave DNS/credentials/hardware untouched. The previous deployment remains the rollback reference in `docs/RELEASE.md`. Production verification evidence will be recorded after the switch.

## 2026-12-08 — Preview passed; owner explanation pending before production switch

- **Done:** Release integration committed and pushed as `d4248da75828069b407e0b007638418749fc4cff` on `codex/pehelwan-system-redesign`. GitHub's Vercel status is success (“Deployment has completed”), deployment `EcheMHjzsUBMVMpuhPoc86d2ty8d`; Vercel Preview Comments check also succeeded. Packaged local HTTP desktop/phone checks passed. The Vercel dashboard could not be rendered by the web reader, so no remote-preview visual inspection is claimed.
- **Pending:** Main and production remain on `442c447`. The owner explicitly authorized merge/live publication, but their supplied working agreement separately requires an owner explanation before customer release. Asked via the asynchronous input tool for a brief description of what the website publishes and whether it collects visitor data or controls machines. That answer remains pending; do not certify understanding or infer a response from time elapsed.
- **Next:** On the owner's reply or explicit change to this release requirement, record the response/decision, refresh main, fast-forward normally (no force), and verify Vercel plus the actual apex/alias page/media. No further source implementation is required unless a check fails. This post-preview handover note is not yet committed.

## 2026-12-08 — Production integration prepared and tested

- **Done:** Owner explicitly authorized merge into main and publication. Prepared Vercel configuration and a dependency-free release packager: `dist/` contains the redesigned homepage, 21 namespaced assets and preserved existing deep routes/assets. Added canonical/social metadata for `https://pehelwan.live/`. Existing public source and generator remain unchanged. The previous served main/deployment is recorded in `docs/RELEASE.md` for rollback.
- **Verification:** Build/release validation passed twice with an identical 48-file manifest: 33 local references, seven videos, 24 legacy files byte-identical and no docs/scripts/private source in output. Root site/media and old eight-route/motion checks passed. Existing browser harness executed against packaged local HTTP at 1600 px and 390 px reduced motion; chapter/menu/overflow, loaded key images, canonical and latest footer/CTA checks passed. Inspected desktop hero and phone footer captures under local ignored `docs/review-production-candidate-*`. Peer packaging review and targeted secret/config/whitespace checks found no blocking issue.
- **In progress:** Commit and push the tested release integration, verify its preview build, then fast-forward main under the owner's authorization and check both production aliases. A short owner explanation requested by the working agreement remains pending; do not claim their understanding has been certified.
- **Broken or risky:** Large video payloads still require real-device/network acceptance. `www.pehelwan.live` currently points to a separate nginx response; this task targets the existing apex `pehelwan.live` Vercel deployment and its confirmed `pehelwanwebsite.vercel.app` alias. No DNS/mail/nameserver changes. Contact/About navigation remains on the original company site.
- **Next:** Confirm Vercel status and actual HTTPS page/media after the production switch. **Do not touch:** Credentials, unrelated domains, preserved legacy routes or original recovery artifacts. No force push or hardware operation.

## 2026-12-08 — Authorized redesign commit on preserved repository history

- **Done:** Owner explicitly requested commit and push. Connected the original local repo to the supplied GitHub remote and fetched main at `442c447`. Created attached worktree `C:/Users/swastik/.codex/worktrees/pehelwan-system-redesign/pehelwan_website`, branch `codex/pehelwan-system-redesign`, based on that history. Prepared ignores for local backup/review/cache artifacts.
- **Verification:** Fresh site/media (44 IDs, 31 references), syntax, wheel and video checks passed, including site/media validation in the new checkout. The retained legacy checker passed all eight English/Marathi routes; its motion fixtures and JS syntax passed. Peer source scan found no secret patterns, external data collection or machine commands. Latest desktop/phone browser results from the preceding footer/illustration edits remain current; the live source/media files match the reviewed working folder byte-for-byte. A sandboxed Git diff initially could not access the linked worktree metadata; the same check succeeds with the required metadata access.
- **Broken or risky:** Remote main contains an older bilingual `public/` site and auto-deploy history. Keep its files/build/hosting unchanged; the new root redesign is not yet integrated with that deployment. About/contact navigation remains external. No owner teach-back or production release certification is implied by a code push.
- **Next:** This record accompanies the authorized commit; its ID is available in Git history, and remote identity is checked after pushing. Owner review and a separate integration/deployment decision remain. Root working folder and ignored recovery/evidence remain intact; old remote records are copied to `docs/legacy/` in the branch. **Do not touch:** Remote main, public site, credentials, domains or hosting settings. No force push, merge or deployment.

## 2026-12-08 — Footer About us and system-interest CTA

- **Done:** Added About us to footer Connect links, opening the existing company Our Journey page. Renamed the CTA to Register system interest and removed its tractor-specific query so it opens the general contact page. Existing visual styles/JS are unchanged.
- **Verification:** Site/CSS/media checks passed (44 IDs, 31 local references). Existing Edge harness run with temporary in-memory footer assertions at 1600/390 px passed text, URLs, overflow and chapter/menu checks; inspected footer and phone CTA captures under `docs/review-footer-about-system-interest-*`. Direct read-only HTTP checks returned 200 for both destination pages; no form was submitted. Full scoped diff/secret/whitespace/ZIP checks passed.
- **In progress:** Owner review. **Broken or risky:** External pages remain owned by the original company site. **Next:** Review footer/button. Five-file recovery: `docs/recovery/2026-12-08-pre-footer-about-system-interest.zip`; restore the exact HTML/README to undo, retain history. No commit, push or deployment; no Git HEAD.
- **Do not touch:** Existing diagrams, animations, media, chapter content and branding.

## 2026-12-08 — Illustrated field-work cards

- **Done:** Replaced the three abstract circle icons with original animated SVG scenes: mapped sowing between crop rows, plant observation with detection brackets, and a nozzle targeting a weed. Matching dark-green panels retain all original titles, descriptions and development labels. Desktop shows three columns, tablets pair each scene with its text, and phones stack. Motion pauses offscreen/in hidden tabs; reduced-motion and JavaScript-off views keep readable still illustrations.
- **Verification:** Fresh site check passed 44 IDs, 31 local references, CSS and existing media. JavaScript syntax, wheel and video checks passed. `python scripts/check_story_browser.py --field-visuals`, plus `--tablet`, `--small` and `--small --reduced`, passed at 1600/920/390 px, including animation time advancing only while visible, offscreen pause, responsive bounds, preserved copy, JavaScript-off fallback and existing chapter/menu checks. Inspected desktop, tablet and phone captures under `docs/review-field-visuals-*`. Final headland refinement also passed fresh desktop/phone reruns; inspected the final desktop capture. Normalized source diff, targeted secret/whitespace scans and recovery CRC passed.
- **In progress:** Owner visual review. **Broken or risky:** No blocking issue found by peer review. Hidden-tab pause was source-reviewed; physical-device and screen-reader checks remain open. Illustrations explain development concepts, not measured field results.
- **Next:** Review the three cards under “First, the field.” Recovery: `docs/recovery/2026-12-08-pre-field-illustrations.zip` (eight files). No new dependencies, network destinations, commit, push or deployment; no Git HEAD exists.
- **Do not touch:** Existing application backgrounds, supplied media/logo/rover image, engineering sequence, System/crop-row slides and development qualifications.

## 2026-12-08 — Four application cards with image backgrounds

- **Done:** Applications now shows Defence, Municipal services, Industrial sites and Infrastructure inspection; removed its Agriculture card and replaced the agriculture-led heading/intro. Four decorative image backgrounds sit behind concise potential-application descriptions and dark gradients. Desktop/tablet uses two columns; phones stack. Reused the defence concept poster and added three unchanged 1536×1024 PNGs generated with built-in imagegen. The separate agricultural field-work chapter remains.
- **Verification:** Fresh `python scripts/check_site.py` passed 32 IDs, 31 local references, CSS/media and new PNG verification. Browser checks `python scripts/check_story_browser.py --applications`, plus `--tablet`, `--small` and `--small --reduced`, passed at 1600/920/390 px. Verified exact domains/no Agriculture inside Applications, four loaded decorative backgrounds, equal two-by-two/stacked layout, text bounds, overflow and existing chapter/menu checks. Inspected desktop/phone/tablet captures in `docs/review-applications-media-*`. Asset hashes match `docs/APPLICATION-IMAGE-ASSETS.md`; source diff, secret/whitespace scans and recovery CRC passed.
- **In progress:** Owner visual review. **Broken or risky:** Three unmodified PNGs add 8,755,536 bytes of possible transfer; lazy loading limits initial loading but does not reduce total size. Imagery is illustrative, not deployment evidence. Physical-device/network checks remain open.
- **Next:** Review Applications. Prompts/source paths/hashes: `docs/APPLICATION-IMAGE-ASSETS.md`. Recovery: `docs/recovery/2026-12-08-pre-application-image-cards.zip` (eight files); the three new PNGs are additional artifacts. No Git HEAD, commit, push or deployment.
- **Do not touch:** Preserve original defence media, the rover photo, engineering interaction, System diagrams, crop-row slide and readable motion fallbacks.

## 2026-12-08 — Removed Planned Technical Flow

- **Done:** Removed the complete requested section: heading/introduction, four stages, two domain panels and closing note. Removed its exclusive CSS and stale README sentence. The crop-row slide now leads directly into the existing Applications transition. Media, JavaScript and shared fleet disclaimer styling are unchanged.
- **Verification:** `python scripts/check_site.py` passed (32 IDs, 27 references, CSS/media). Existing browser checks with `--system` and `--system --small` passed at 1600/390 px, using the in-memory evidence prefix `review-flow-removed` to preserve earlier captures. Inspected both crop-row/transition screenshots. Source search found no removed section selectors/ID in live HTML/CSS/JS/README. Diff, targeted secret/whitespace scans and recovery CRC passed.
- **In progress:** Owner review. **Broken or risky:** No new issue found; actual-device validation remains outside these checks.
- **Next:** Review the shortened Technology chapter. Recovery: `docs/recovery/2026-12-08-pre-remove-technical-flow.zip` (six files). No Git HEAD, commit, push or deployment.
- **Do not touch:** Keep the crop-row slide, System diagrams, media, engineering sequence and remaining chapter transitions.

## 2026-12-08 — Paired System diagrams, duplicate architecture slide removed

- **Done:** Replaced the System chapter's right-side accordion with the existing animated autonomy architecture figure. It now sits beside the overview diagram in equal desktop columns and stacks below it at tablet/phone widths. Removed the old architecture article and its “Intelligence connected to action” HTML copy. Kept the crop-row vision slide per the owner's clarification, including its prior desktop orientation. The same seven videos, concept label, static link and automatic playback remain; media files were not edited. Removed unused accordion styles and changed its reveal target to the relocated figure.
- **Verification:** Fresh site/CSS/media checks passed (33 IDs, 27 local references); JavaScript syntax, wheel and video checks passed. `python scripts/check_story_browser.py --system` passed at 1600 px, with `--tablet` at 920, `--small` at 390 and `--small --reduced`. Checks verified one architecture video under System, removed accordion/standalone copy, retained crop-row video, equal desktop columns/mobile stacking, no overflow and intact chapter/menu checks. Normal runs recorded a play event and advancing media time; reduced motion stayed paused on the poster. Inspected desktop/phone/crop-row/reduced captures in `docs/review-system-diagrams-*`.
- **In progress:** Owner visual review of the paired diagrams.
- **Broken or risky:** Small embedded video text is easier to inspect through the full-size static link. The original animation/poster still contain their baked-in heading; only the separate HTML slide/copy was removed. Actual-device/network autoplay remains outside these browser checks.
- **Next:** Open the System chapter. Nine-file recovery ZIP: `docs/recovery/2026-12-08-pre-system-diagram-relocation.zip`, CRC passed. No Git HEAD, commit, push or deployment.
- **Do not touch:** Keep the crop-row slide, original media, concept labels, engineering sequence and motion fallbacks.

## 2026-12-08 — One engineering feature at a time

- **Done:** Implemented the owner's correction: one sticky feature card replaces the visible four-row list during ordinary scrolling. Downward scroll advances Geometry→Drivetrain→Interface→Power; upward scroll reverses it, including Drivetrain→Geometry. The rover remains sticky beside the card on desktop. On phones the image/intro scroll away before the card sequence. Previous/Next controls reach the same scroll positions. Reduced-motion, JavaScript-off and too-short viewports restore the full list; all supplied copy/media remain unchanged.
- **Verification:** Fresh site/CSS/media, syntax, wheel and video checks passed. `python scripts/check_story_browser.py --engineering` passed at 1600×1000; `--small`, `--small --reduced` and `--small --short` passed at 390×1000/600. Checks sampled early/middle/late positions in every state in both directions, asserted exactly one rendered/ARIA-exposed feature, verified controls and natural exit to chapter03, fit below the header, motion-preference changes and all 12 text elements with JavaScript disabled. Screenshots and JSON: `docs/review-engineering-single-*`; inspected desktop, phone and short-phone feature captures. Read-only peer review found no blocking source issue.
- **In progress:** Owner review of the revised one-card scroll interaction on real devices.
- **Broken or risky:** Physical touch/keyboard and live orientation changes were not exercised; static viewport and control activation checks passed. Visual print fallback is source-reviewed only; inactive ARIA attributes may affect accessibility-tagged PDF output. Very short viewport fallback exists but the 600 px test remained enhanced.
- **Next:** Review Engineering by scrolling down to Drivetrain, then back up to Geometry. Recovery: `docs/recovery/2026-12-08-pre-engineering-single-feature.zip` (eight files, CRC passed). No Git HEAD, commit, push or deployment.
- **Do not touch:** Preserve feature descriptions/development caveats, supplied media, existing wheel/video controllers and readable fallbacks.

## 2026-12-08 — Individual engineering scroll reveals

- **Done:** Geometry, Drivetrain, Interface and Power now fade/rise independently as they enter the viewport, with reverse-scroll replay after each row fully leaves. Removed the whole Engineering copy animation. Text, imagery, layout, header and media are unchanged; baseline/reduced-motion/JavaScript-off content stays visible without added scroll distance.
- **Verification:** Fresh site/CSS/media, JavaScript syntax, wheel and video checks passed. `python scripts/check_story_browser.py --engineering` passed at 1600 px, with `--small` at 390 px and `--small --reduced`. Browser events confirmed forward Geometry→Drivetrain→Interface→Power and reverse Power→Interface→Drivetrain→Geometry, no animation under reduced motion, preference changes, 12 readable text elements with JavaScript disabled, and no horizontal overflow. Desktop/phone row screenshots inspected; evidence: `docs/review-engineering-motion-*`. A review caught a potentially vacuous empty-DOM fallback assertion; it was strengthened and all three browser runs passed again.
- **In progress:** Owner review of scroll timing on real devices.
- **Broken or risky:** No known new functional issue. Perceived smoothness remains device-dependent; source fallback for unavailable IntersectionObserver and print rules were inspected, not separately exercised in a browser.
- **Next:** Review the local Engineering section in both scroll directions. Seven-file recovery ZIP: `docs/recovery/2026-12-08-pre-engineering-row-motion.zip`, CRC verified. No Git HEAD, commit, push or deployment.
- **Do not touch:** Preserve supplied media, all engineering caveats, existing wheel/video controllers, chapter tracking and reduced-motion readability.

## 2026-12-08 — Unnumbered navigation, split demo, new rover image and type scale

- **Done:** Removed visible numbers from desktop/mobile header labels while retaining chapter tracking. The road demo now occupies one of two equal desktop columns, with explanatory text beside it and a stacked phone layout. Removed the duplicate road-photo gallery. The new owner PNG is the sole standalone rover photo in Engineering and the social preview: `assets/pehelwan-rover-yard.png`, unchanged at 1212×1298 and 4,159,762 bytes (SHA-256 `9dfe683793898524e38f863bc8813a705044d2d35d8c3c7cbfe4033d8c95116f`). Older stills are no longer referenced by the live page; videos and their matching posters remain. Added shared responsive sizes, weights, tracking and line spacing for the typography hierarchy.
- **Verification:** Fresh site check passed 32 IDs, 27 local references, CSS, media and new PNG decode. JavaScript syntax, wheel and video checks passed. Browser checks passed at 1600, 920 and 390 px, plus 390 px reduced motion: no visible header digits, equal desktop demo columns, stacked mobile content, one new rover photo loaded at its expected width, matching section-heading sizes, chapter tracking, menu behavior and no horizontal overflow. Visually inspected final hero, demo, Engineering, Technology and menu captures in `docs/review-rover-type-*.png`; corresponding JSON results are saved beside them.
- **In progress:** Owner review of the image, copy and type hierarchy on real devices.
- **Broken or risky:** The unchanged PNG adds 4.16 MB of possible transfer. Browser autoplay and existing large media remain device/network dependent. The supplied image is labeled as a platform image without asserting unedited photographic provenance.
- **Next:** Review the local website. Recovery: `docs/recovery/2026-12-08-pre-rover-demo-type-refresh.zip` (nine files, CRC passed). No Git HEAD, commit, push or deployment.
- **Do not touch:** Preserve original supplied media, chapter sequence, prototype/simulation/concept labels, automatic muted video behavior and reduced-motion support.

## 2026-12-08 — Whole-page product story and compact header

- **Done:** Corrected the initial defence-only interpretation after the owner's clarification. The entire page now follows six chapters: idea, physical build, system, technology, applications, and next development steps. Reordered existing content, added a concise evidence overview and technology categories, and moved mission planning before navigation simulation and fleet concepts. The defence film remains directly below the hero as supporting concept media. The fixed header is approximately 85 px on desktop and 75 px on a small phone, with chapter highlighting, a mobile chapter label and a continuous reading-progress line. Tightened section spacing and added links between chapters. All seven videos retain muted automatic playback without controls.
- **Verification:** Fresh `python scripts/check_site.py` passed (32 unique IDs, 28 local references, valid CSS/media and six ordered chapters). `node --check script.js`, `node scripts/check_scroll_behavior.cjs` and `node scripts/check_video_behavior.cjs` passed. `python scripts/check_story_browser.py` and `python scripts/check_story_browser.py --small --reduced` passed at 1600 and 390 px. A normal-motion 390 px run also passed. Browser checks covered chapter sequence 01→02→03→04→05→06→02, chapter 04 inside the long software section, one active navigation link, no horizontal overflow, mobile menu open/link/close, and reduced-motion video pause. Final screenshots and JSON results: `docs/review-page-story-*`.
- **In progress:** Owner review of the complete reading journey and real-device/network playback.
- **Broken or risky:** The site still carries large existing media files, and autoplay varies by browser. Technology categories reflect supplied content; specific onboard software libraries and validated integrated autonomy are not established. No Git HEAD exists; files remain untracked.
- **Next:** Open the local page and scroll through all six chapters. The pre-session recovery snapshot is `docs/recovery/2026-12-08-pre-story-header-refine.zip` (ten entries); the superseded defence-story state is in `docs/recovery/2026-12-08-pre-whole-page-story.zip` (eight entries). Both passed CRC. No commit, push or deployment.
- **Do not touch:** Preserve original media, prototype/simulation/demo/concept distinctions, the company logo, reduced-motion behavior and native touch/keyboard scrolling.

## 2026-12-08 — Defence concept film and automatic video playback

- **Done:** Placed the owner's 10.125-second Hailuo MP4 directly after the homepage hero, with a decoded poster and visible AI-generated concept labels. Copied the source unchanged to `assets/defence-logistics-cinematic-concept.mp4` (18,107,088 bytes; SHA-256 `e12f0d0cfba55db15d8a254c44662250b1c642a11c2928f04c9bff94479576ce`). Removed playback controls from the three concept clips, depth simulation and road test. All six non-hero clips now loop muted when substantially visible and pause offscreen; the hero keeps its own automatic loop. Reduced-motion viewers see posters.
- **Verification:** Fresh `python scripts/check_site.py` validated 31 unique IDs, 28 local references, CSS and full decode of seven videos and their posters. `node --check script.js`, `node scripts/check_scroll_behavior.cjs` and `node scripts/check_video_behavior.cjs` passed. Edge captures of the new section were visually inspected at 1600 and 500 px (`docs/review-domain-film-desktop.png`, `docs/review-domain-film-narrow.png`) and at 500 px with reduced motion (`docs/review-domain-film-reduced.png`). A browser fixture observed a `play` event and loaded MP4 metadata; a separate fixture sought to 7 seconds and decoded a frame (`docs/review-domain-film-playback.png`). The check script asserts no video has controls.
- **In progress:** Real-device autoplay, full-loop, reduced-motion and network review before publication.
- **Broken or risky:** The pictured defence vehicle is an AI-generated illustration, not Pehelwan hardware or a tested deployment. The new film adds 18.1 MB of possible transfer; the source audio is muted. Browser autoplay and codec support vary, with posters as fallback. The checkout has no Git HEAD; files remain untracked.
- **Next:** Review all automatic clips on target desktop and phone browsers and consider an approved smaller delivery encode. `docs/recovery/2026-12-08-pre-auto-media-defence-film.zip` preserves nine pre-edit files and passed CRC. No commit, push or deployment.
- **Do not touch:** Preserve source media, concept/simulation/sample-data labels, owner logo, reduced-motion fallback and native touch/keyboard scrolling.

## 2026-12-08 — Engineering photograph replacement

- **Done:** Replaced the outdoor close-up shown in Engineering with the existing real Pehelwan road photograph, `assets/pehelwan-road-view.webp`. Updated its alt text, 640×905 dimensions and “CURRENT BUILD / ROAD IMAGE” caption. Held the desktop image panel at 38 rem and adjusted its crop so the taller photo does not elongate the section. The original outdoor file remains in assets but is no longer displayed.
- **Verification:** Fresh `python scripts/check_site.py` passed (29 unique IDs, 26 valid local references, CSS valid, all existing videos/posters decoded). Pillow verified the replacement WebP at 640×905. Inspected the section at 1600 and 500 px in `docs/review-engineering-road-desktop.png` and `docs/review-engineering-road-narrow.png`. The replaced source has no new destinations or script changes; secret-pattern and trailing-whitespace scans found no matches.
- **In progress:** Actual-device visual review of the Engineering section.
- **Broken or risky:** The same road photograph also appears in Current Build. No new replacement file was supplied, and the original outdoor file was preserved. The checkout has no Git HEAD; files remain untracked.
- **Next:** If the owner supplies another approved real photo, give the two sections distinct imagery. `docs/recovery/2026-12-08-pre-engineering-photo-swap.zip` preserves six pre-edit files and passed CRC. No commit, push or deployment.
- **Do not touch:** Preserve owner media, the prototype status/caveats and all other videos and page sections.

## 2026-12-08 — Pixxel-inspired homepage pacing and motion

- **Done:** Reworked the opening film view around “Building autonomy for the real world,” with a clear software-plus-electric-hardware statement and development caveat. Removed the dense four-layer hero card; the existing system chapter still explains those layers. Added a light mission bridge before it, made the fixed header translucent over the film and solid after scrolling, softened one-time section reveals, and changed coarse desktop wheel easing from 145 ms to 195 ms. No owner media, runtime dependency or external destination changed.
- **Verification:** Fresh `python scripts/check_site.py` passed (29 unique IDs, 26 valid local references, CSS valid, all media/posters decoded). `node --check script.js`, `node scripts/check_scroll_behavior.cjs` and `node scripts/check_video_behavior.cjs` passed. Inspected Edge hero captures at 1920, 920 and 500 px, plus a 500 px reduced-motion view; inspected the new mission bridge at 1600 and 500 px. A 390 px Firefox preview with entrance animations disabled confirmed clean wrapping and stacked buttons. A local browser probe scrolled to 1,097 px and confirmed `is-scrolled` on the header. Evidence: `docs/review-pixxel-refresh-*.png`.
- **In progress:** Real mouse-wheel feel, actual-phone animation and video playback review, and bandwidth review before publication.
- **Broken or risky:** Wheel feel is subjective; the automated check covers bounded easing and native escape paths, not tactile quality. The 17.9 MB first-view concept film remains. The live reference's content hierarchy was inspected, but a direct visual capture of Pixxel was unavailable, so this is an adaptation of its pacing rather than a pixel match. No Git HEAD exists; files remain untracked.
- **Next:** Open the local site on the owner's desktop mouse and phone, review the hero-to-system transition and tune easing if needed. `docs/recovery/2026-12-08-pre-pixxel-inspired-refresh.zip` preserves seven pre-edit files and passed CRC. No commit, push or deployment.
- **Do not touch:** Preserve owner logo and videos, simulation/sample-data caveats, native trackpad/touch/keyboard behavior and reduced-motion fallback.

## 2026-12-08 — Depth/navigation video replacement

- **Done:** Replaced the previous Technology depth/navigation recording with the owner's `run_20261208_145647_depth_hud.webm`. The live asset is `assets/pehelwan-depth-navigation-simulation-145647.webm` (840×380, 20 fps, 1,382 frames, 69.1 seconds, 17,684,538 bytes), byte-identical to the supplied file (SHA-256 `da903b3e65ad9c8454595d6bb2efbb45f7c060141b1383289c3a073cb5cd64f1`). Updated the poster from its 7-second frame, duration and copy to describe the visible Follow-state simulation. Removed the superseded WebM and poster from live assets.
- **Verification:** Fresh `python scripts/check_site.py` passed after old-media removal: five media files fully decoded with valid posters, 27 unique IDs, 26 valid local references and valid CSS. `node --check script.js` and `node scripts/check_video_behavior.cjs` passed. Headless Edge loaded and sought the new clip to 30 seconds with the expected 69.1-second duration and 840×380 frame at desktop and 500 px widths; visually inspected `docs/review-depth-replacement-desktop.png` and `docs/review-depth-replacement-narrow.png`. Source-frame sheet: `docs/review-depth-replacement-source-frames.jpg`.
- **In progress:** Full playback and WebM support on the intended devices, plus bandwidth review before publication.
- **Broken or risky:** The supplied clip is simulation output, not field proof. The new clip is 17.7 MB, compared with 10.1 MB before, and starts only when the visitor requests playback (`preload="none"`). The checkout has no Git HEAD; files remain untracked.
- **Next:** Play the full Technology clip on target desktop and phone browsers. `docs/recovery/2026-12-08-pre-depth-video-replacement.zip` preserves eight pre-edit entries, including both old media files, and passed CRC; restore those entries and remove the two versioned assets to reverse this change. No commit, push or deployment.
- **Do not touch:** Preserve simulation and sample-data labels, the supplied Pehelwan logo, other videos and reduced-motion behavior.

## 2026-12-08 — Homepage story and motion refresh

- **Done:** Rebuilt the opening hero around “Intelligence in motion.” A compact four-layer system panel now explains perception, navigation, operator control and task hardware beside the existing cinematic film. Updated lead copy, two in-page actions, page metadata and a bottom exploration rail. Agriculture remains the first testbed, with other environments described as design goals. Made entrance motion less abrupt and changed coarse desktop wheel easing from 110 ms to 145 ms; native touch, trackpad, keyboard and reduced-motion paths remain.
- **Verification:** Fresh site check passed (27 IDs, 26 references, CSS valid and all video/poster decodes). JavaScript syntax, wheel-behavior and video-behavior checks passed. Headless Edge screenshots were inspected at 1920, 920 and 500 px, plus 500 px reduced motion: docs/review-home-refresh-desktop.png, docs/review-home-refresh-tablet.png, docs/review-home-refresh-narrow.png and docs/review-home-refresh-reduced.png. The headline, panel, buttons and development caveat fit these views.
- **In progress:** Real mouse-wheel feel, real-device playback and production bandwidth review.
- **Broken or risky:** Easing preference is subjective; simulated wheel checks verify behavior, not feel. The cinematic film remains concept imagery and 17.9 MB. No Git HEAD exists; files remain untracked.
- **Next:** Review the local homepage on the intended desktop mouse and phone, then tune motion if needed. Recovery: docs/recovery/2026-12-08-pre-home-refresh.zip (7 files, CRC passed). No commit, push or deployment.
- **Do not touch:** Preserve the supplied logo and media, the removed hero photo panel, simulation labels and reduced-motion behavior.

## 2026-12-08 — Remove hero tractor photo

- **Done:** Removed the prototype photo figure from the opening hero at the owner's request, including its reticles, caption and obsolete responsive/entrance styles. The cinematic background now occupies the full hero behind the text. Removed the unused first-view preload; the original photo file and social preview reference remain. Header logo and other site media are unchanged.
- **Verification:** Fresh site check passed: 27 IDs, 26 local references, valid CSS and complete decode/poster checks for the MP4 and four WebMs. JavaScript syntax, wheel and video-behavior checks passed. Inspected full-page hero captures at 1920×1080 and 500×900: docs/review-hero-no-photo-desktop.png and docs/review-hero-no-photo-narrow.png. The title, buttons and concept label remain readable.
- **In progress:** Real-device review of the animated loop and bandwidth before publication.
- **Broken or risky:** The background remains an illustrative concept; 17.9 MB first-view media and browser autoplay variability remain. The checkout has no Git revision and files are untracked.
- **Next:** Review the local site on target devices. Recovery: docs/recovery/2026-12-08-pre-hero-photo-removal.zip (6 entries, CRC passed). No commit, push or deployment.
- **Do not touch:** Preserve the original owner image asset, header logo, cinematic concept label, reduced-motion behavior and other media.

## 2026-12-08 — Cinematic opening background

- **Done:** Added the owner's unchanged 10.125-second, silent cinematic MP4 behind the opening hero. The first view now combines the video with the existing Pehelwan prototype photo and all prior hero copy. A 3-second decoded WebP frame is the static fallback; a visible label identifies the background as a cinematic concept. The clip is 1344×768 at 24 fps, 243 frames, 17,889,741 bytes; poster 149,498 bytes.
- **Verification:** Source and copied video SHA-256 match (e1d98445657410dc08842ae77381080b1f022fb33e6496bae5ace87ed98b4ffc). Fresh site check decoded all 243 MP4 frames, four WebM clips/posters, 27 IDs, 28 local references and valid CSS. JavaScript syntax, wheel and concept-video behavior checks passed. Headless Edge visually inspected desktop and 500 px hero layouts. A browser fixture showed the hero video loaded and playing with motion allowed, and paused with reduced motion. Evidence: docs/review-hero-video-motion-playback.png, docs/review-hero-video-reduced-playback.png, docs/review-hero-video-narrow.png, docs/review-hero-video-source-frames.jpg.
- **In progress:** Real device/network first-load review and current claim review before publication.
- **Broken or risky:** The film is an illustrative multi-domain concept, not recorded Pehelwan operation. Its 17.9 MB size adds first-view bandwidth. Browser autoplay varies; the poster remains visible when playback is unavailable. No Git revision exists; files remain untracked.
- **Next:** Open the local site on target browsers, verify muted loop, scrolling pause/resume and reduced-motion behavior, then decide if a smaller approved encode is needed. Recovery: docs/recovery/2026-12-08-pre-hero-background-video.zip (8 entries, CRC verified). No commit, push or deployment.
- **Do not touch:** Preserve the owner video and prototype photo unchanged, the visible concept label, supplied logo, mission-demo limits and reduced-motion behavior.

## 2026-12-08 — Supplied depth and navigation simulation

- **Done:** Added the owner's unchanged 75.4-second depth/navigation WebM after the fleet film in Technology. The feature explains its paired depth view and local map, shows native play controls and a preview image decoded from the 7-second frame, and labels the HUD as simulation output. The clip is 840×380, 20 fps, 1,508 frames, 10,135,684 bytes; poster 58,748 bytes.
- **Verification:** Source and copied video SHA-256 match (c24dbc3bcd5b454427959840190e0a182b7c05a494cc17e22a3f19c29984b081). Fresh site check decoded all 1,508 new frames and validated four technology media/posters, 27 IDs, 26 local references and CSS. JavaScript syntax, wheel and existing concept-video behavior checks passed. Headless Edge inspected the section at 1600 and 500 px; a browser check sought to 30 seconds with 840×380 dimensions and 75.4-second duration. Evidence: docs/review-depth-simulation-desktop.png, docs/review-depth-simulation-narrow.png, docs/review-depth-simulation-playback.png, docs/review-depth-hud-source-frames.jpg.
- **In progress:** Full-page playback on actual target devices and review of product claims before publication.
- **Broken or risky:** The simulation's HUD and route trace are not field measurements or proof of vehicle integration. WebM codec/device support still needs target-browser review. The clip adds 10.1 MB of media, though it has preload none.
- **Next:** Open the local site, play the Technology depth clip through Follow/Hold states, then review on phone and target browser. Recovery: docs/recovery/2026-12-08-pre-depth-simulation-video.zip (7 entries, CRC verified). No commit, push or deployment.
- **Do not touch:** Preserve owner media unchanged, simulation labels, mission-planning sample/local-only limits, supplied logo and prototype media.

## 2026-12-08 — Realistic tractor and fleet animation

- **Done:** Replaced the schematic fleet film with a 24-second aerial simulation using generated field artwork and an overhead tractor inspired by the existing prototype photo. Three machines remain in the scene; A01 detects a crate, pauses, plots a detour, turns around it and rejoins while A02/A03 continue. Wider curves corrected an initial crop-edge overlap. The final VP8 WebM is 1280×720, 20 fps, 480 frames, 28,543,843 bytes; poster 454,324 bytes. Updated duration, description and accessible video label. Saved unchanged source artwork and exact prompts in `docs/REALISTIC-FLEET-ASSETS.md`.
- **Verification:** Fresh `python scripts/check_site.py` passed (all 760 concept frames decoded, 24 IDs, 23 local references, CSS valid). JavaScript syntax, wheel and video-behavior checks passed. The renderer checked 2,401 geometry samples for three-machine visibility, rotated footprint clearance and route rejoin. Edge decoded the final film and sought to 6.6 seconds with correct 24-second duration and 1280×720 dimensions. Inspected decoded storyboard, final poster, and isolated 1600 px / 500 px section captures. Evidence: `docs/review-realistic-fleet-storyboard.png`, `docs/review-realistic-fleet-playback.png`, `docs/review-realistic-fleet-desktop.png`, `docs/review-realistic-fleet-narrow.png`.
- **In progress:** Actual-device full-page playback and delivery-size tuning before publication. The 28.5 MB film is larger than the prior schematic; existing preload/visibility controls and static overview remain.
- **Broken or risky:** This is synthetic artwork and authored motion, not sensor output, recorded field behavior, vehicle dynamics or verified obstacle clearance. Generated tractor geometry approximates the prototype. Browser check verifies decoding/seeking, not all-device playback. No Git revision exists; files remain untracked.
- **Next:** Review the complete website on target desktop/phone browsers and confirm current feature claims and delivery requirements before any publication. Recovery: `docs/recovery/2026-12-08-pre-realistic-fleet-video.zip` (10 entries, CRC passed). No commit, push or deployment.
- **Do not touch:** Preserve supplied logo/prototype media, simulation labels, mission-demo limits, manual pause and reduced motion.

## 2026-12-07 — Fleet management and adaptive navigation film

- **Done:** Added a prominent Technology showcase for fleet management, object detection and automatic obstacle-triggered path changes when an alternative route is available. The new 18-second concept film has three chapters, native controls, a static poster link, visibility-based playback and reduced-motion handling. The 1280×720 VP8 WebM has 360 frames at 20 fps (3,497,050 bytes). `scripts/render_fleet_media.py` regenerates it using existing tools. Updated the technical flow and README; retained the mission-planning screenshot's local-only limits. Recovery source: `docs/recovery/2026-12-07-pre-fleet-autonomy-video.zip` (CRC checked). Fresh site/media, syntax, wheel and video-behavior checks passed. Visual evidence: `docs/review-fleet-storyboard.png`, `docs/review-fleet-desktop.png`, `docs/review-fleet-narrow.png`.
- **In progress:** Full-page playback on actual desktop/phone browsers and independent validation of the owner-reported machine features.
- **Broken or risky:** The film uses authored sample vehicles, detection boxes and routes; it does not establish field performance or a guaranteed route around every obstacle. WebM codec support varies; the static overview remains available. The checkout has no commit and all files are untracked.
- **Next:** Play the complete sequence on target browsers and confirm product capability/operating limits before publication. No commit, push or deployment was made.
- **Do not touch:** Keep concept/sample labels, manual-pause/reduced-motion behavior, mission-demo limits, and the owner-supplied logo intact.

## 2026-12-07 — Mission-planning demo image

- **Done:** Added the owner's unchanged 1672×941 MAMA GCS PNG to Technology after the two concept videos, with a software/mission-planning explanation, full-size image link and explicit demo/sample/local-only caveat. Updated the Technology introduction and included the new article in viewport reveal motion. The 2.1 MB image is lazy-loaded; source and copied asset hashes match. `docs/recovery/2026-12-07-pre-mission-planning-image.zip` preserves the prior source (CRC checked). Fresh site, JavaScript syntax, wheel and video checks passed. Isolated Edge layout captures are `docs/review-mission-planning-desktop.png` and `docs/review-mission-planning-narrow.png`; the temporary fixture was removed.
- **In progress:** Full-page interaction review on actual desktop and phone browsers, including the full-size link.
- **Broken or risky:** The image labels itself demo/sample data and not uploaded to rover; it does not verify real software integration or autonomous field operation. Fine screenshot text requires the full-size link on phones. The checkout has no commit and all files are untracked.
- **Next:** Review the Technology section and confirm the software's current status with the product team before publication. No commit, push or deployment was made.
- **Do not touch:** Preserve the image's demo/sample labeling, the local-only and obstacle caveats, the supplied Pehelwan logo, and qualified autonomy claims.

## 2026-12-07 — Desktop wheel scroll smoothing

- **Done:** Added local requestAnimationFrame easing for coarse desktop mouse-wheel steps across the page. The in-memory destination stays within page bounds and stops when keyboard, touch, click, resize, preference change or another scroll input takes control. Precise trackpad input, nested scroll areas, zoom gestures, anchors, touch and reduced-motion users keep native behavior. No library, external destination or persistent state was added. `docs/recovery/2026-12-07-pre-scroll-tuning.zip` preserves the prior source (CRC checked). Fresh site, JavaScript syntax, wheel-behavior and video-behavior checks passed.
- **In progress:** Real desktop mouse-wheel feel and cross-browser review.
- **Broken or risky:** Local CDP browser input could not be exercised because the environment denied the localhost debug socket (WinError 10013); the launched Edge process exited. Targeted simulated-input checks passed, but device feel is unverified. The checkout has no commit and all files remain untracked.
- **Next:** Scroll the local site with a desktop mouse wheel, then check links, keyboard, touch and reduced-motion settings on target devices. Tune the easing constant if the owner finds it too slow or fast. No commit, push or deployment was made.
- **Do not touch:** Preserve native scrolling for accessibility and nested scroll areas, the owner-supplied logo, and qualified AI/autonomy claims.

## 2026-12-07 — Footer wordmark removal

- **Done:** Removed the “MAMA.” wordmark beneath the Pehelwan footer logo at the owner's request. Tightened spacing so the logo leads directly into the unchanged Shanik AG Private Limited description. Removed the now-unused wordmark CSS; footer links, copyright and other page content remain. `docs/recovery/2026-12-07-pre-footer-wordmark-removal.zip` preserves the prior source (CRC checked). Fresh site and JavaScript/video checks passed. Headless Edge footer captures at desktop and 500 px are in `docs/review-footer-no-mama-desktop.png` and `docs/review-footer-no-mama-narrow.png`.
- **In progress:** Interactive review of the full page and a phone viewport below 500 px.
- **Broken or risky:** The logo JPEG retains its black background. The checkout still has no commit and all files are untracked.
- **Next:** Open the complete site and confirm the footer logo's back-to-top link on a phone. No commit, push or deployment was made.
- **Do not touch:** Preserve the owner-supplied logo, legal company attribution, footer links and qualified AI/autonomy claims.

## 2026-12-07 — Pehelwan logo in footer

- **Done:** Added the unchanged, owner-supplied Pehelwan JPEG above the existing MAMA wordmark in the footer, linked to the page top. Kept the company description, navigation/contact links and copyright. The pre-edit source is in `docs/recovery/2026-12-07-pre-footer-logo.zip` (CRC checked). Headless Edge screenshots of the isolated footer are in `docs/review-footer-desktop.png` and `docs/review-footer-narrow.png`; both show the logo and links fitting. Fresh HTML/CSS/media, JavaScript syntax and video-behavior checks passed.
- **In progress:** Interactive review on an actual phone below 500 px width.
- **Broken or risky:** The JPEG retains its black background. The repository has no commit and all files are untracked; localhost preview remains blocked by environment URL policy.
- **Next:** Open the complete page on a phone to check the footer in context and the back-to-top link. No commit, push or deployment was made.
- **Do not touch:** Preserve the supplied logo, footer MAMA identity, legal attribution, and qualified AI/autonomy claims.

## 2026-12-07 — Logo placement from owner screenshot

- **Done:** Made the complete Pehelwan logo the linked, prominent upper-left header identity, with the existing legal company line, “by Shanik AG Private Limited,” below it. Removed the duplicate hero logo, kept the footer MAMA identity, and adjusted fixed-header, hero and anchor offsets for desktop and narrow widths. The owner-supplied JPEG remains unchanged. A pre-edit source snapshot is in `docs/recovery/2026-12-07-pre-header-logo-layout.zip` (CRC checked). Headless Edge screenshots are in `docs/review-header-desktop.png` (1920 px), `docs/review-header-tablet.png` (920 px), and `docs/review-header-narrow.png` (500 px).
- **In progress:** Interactive header/menu review and a true phone-width viewport check below 500 px.
- **Broken or risky:** The 920 px header navigation fits but is compact. Headless Edge's 390 px window capture cropped a wider viewport, so it was discarded. Localhost preview remains blocked by environment URL policy. The repository has no commit and all files are untracked.
- **Next:** Open the site on a phone and check logo size, menu, and section links. No commit, push or deployment was made.
- **Do not touch:** Preserve the supplied logo, legal company attribution, footer MAMA identity, and qualified AI/autonomy claims.

## 2026-12-07 — Owner-supplied Pehelwan logo

- **Done:** Replaced the proposed “P” artwork with the owner's supplied 1536×1024 Pehelwan JPEG in the fixed header and hero. The copied asset is byte-identical to the attachment; the obsolete SVG was removed. MAMA's identity and favicon remain. `docs/recovery/2026-12-07-pre-owner-logo.zip` preserves the prior source and passed a CRC check. Fresh site, JavaScript and video-behavior checks passed; the JPEG fully decoded.
- **In progress:** Manual browser review of logo size and header fit at desktop, tablet and phone widths.
- **Broken or risky:** The supplied logo has a dark rectangular background and fine lettering that may be small in the header. Local browser preview remains blocked by environment URL policy. The repository has no commit and all files are untracked.
- **Next:** Review the local site visually, especially header fit and the complete Hindi wordmark. A transparent or vector source could improve small-size rendering. No commit, push or deployment was made.
- **Do not touch:** Preserve the owner-supplied JPEG artwork, MAMA's separate identity, and the qualified prototype/autonomy claims.

## 2026-12-07 — Pehelwan product mark

- **Done:** Added an original editable `assets/pehelwan-mark.svg` and placed it with the MAMA identity in the header and next to the hero title. The header shows the full Pehelwan wordmark on wide screens and the mark alone where space is limited. Kept MAMA's existing favicon. The pre-edit source is in `docs/recovery/2026-12-07-pre-pehelwan-logo.zip`. Fresh HTML/CSS/media checks, JavaScript syntax, SVG XML parsing, whitespace and source secret-pattern checks passed.
- **In progress:** Owner review of the proposed mark and manual visual checks of the fixed header at desktop/tablet/mobile widths.
- **Broken or risky:** No approved Pehelwan logo was available in the repository or identified from the available source. The mark is a proposal, not a confirmed official identity. SVG rendering in the local image viewer was unsupported, and local browser preview remains blocked by environment URL policy. The repository still has no commit; all files are untracked.
- **Next:** Inspect the local site in a browser and replace the mark if an official product logo is supplied. No commit, push or deployment was made.
- **Do not touch:** Keep the MAMA company identity and the qualified prototype/autonomy claims intact.

## 2026-12-07 — Technology detail expansion

- **Done:** Added an always-visible, four-stage technical flow inside the Technology section for planned vision observations, navigation decisions, operator/machine control and task interfaces. Added a two-part explanation of what is intended to transfer across domains and what needs application-specific engineering. Expanded the current vehicle's Quadra-steer, multi-speed gearbox, linkage and custom battery notes. Raised Engineering description text to body size and stacked its rows on narrow screens. Kept the flow explicitly conceptual and separated remote/direct operator modes from unverified autonomous integration. The pre-edit source is in `docs/recovery/2026-12-07-pre-technology-detail.zip`.
- **In progress:** Manual browser review of the new card layout at desktop/mobile widths and product-team confirmation of the described interfaces and development status.
- **Broken or risky:** No validated end-to-end autonomy or cross-domain operation is recorded. The live product page was inaccessible to the web tool this turn, so no new facts were taken from it. Local browser preview remains blocked by environment URL policy. All files remain untracked in a repository without a commit.
- **Next:** Inspect the technical flow and engineering list in a local browser, confirm wording with engineering, and retain the earlier media-rights and publication review. No commit, push or deployment was made.
- **Do not touch:** Keep the technical flow labeled as design intent and the road-test footage separate from autonomy claims.

## 2026-12-07 — Fixed scrolling header

- **Done:** Changed the header from absolute to fixed positioning on desktop and mobile, darkened its background for contrast over light sections, adjusted anchor scroll offsets, and moved `#top` to the body so the brand and footer links return to the page top. The no-JavaScript mobile fallback keeps its expanded menu scrollable with the page. Saved the prior CSS in `docs/recovery/2026-12-07-pre-fixed-header.zip`. Fresh `python scripts/check_site.py` and `node --check script.js` passed.
- **In progress:** Manual browser check of fixed-header visibility, mobile menu placement and section-link offsets.
- **Broken or risky:** Local browser preview remains blocked by environment URL policy. The repository still has no commit and all files remain untracked.
- **Next:** Scroll the local site on desktop and mobile, open/close the mobile menu, and follow section and back-to-top links. No commit, push or deployment was made.
- **Do not touch:** Keep the no-JavaScript mobile navigation accessible and preserve the agricultural prototype/autonomy claim distinctions.

## 2026-12-07 — AI and autonomy positioning

- **Done:** Reframed the hero, metadata, navigation and system layers around developing perception, navigation, operator control and task hardware. Added an Applications section: agriculture is the current prototype setting; industrial sites and infrastructure inspection are clearly labeled potential adaptations. Updated technology-video artwork and copy so one concept shows the general architecture and the other shows agricultural vision work. Kept vehicle figures, price target and real road-test media tied to the agricultural prototype. Added a pre-edit source/media snapshot at `docs/recovery/2026-12-07-pre-autonomy-positioning.zip`.
- **In progress:** Owner review of the broader positioning and domain examples; manual browser inspection of desktop/mobile layout, animation, video and reduced-motion behavior.
- **Broken or risky:** No recorded evidence validates autonomous operation or other-domain use. The local browser preview remains blocked by environment URL policy. All project files are still untracked in a repository without a commit.
- **Next:** Review the new headline, applications and claim boundaries with the product team; inspect the page in a local browser and confirm media rights before considering publication. No commit, push or deployment was made.
- **Do not touch:** Keep the agricultural prototype and road-test footage distinct from the proposed AI/autonomy architecture, and keep cross-domain examples labeled exploratory until validated.

## 2026-12-07 — Technology videos and narrative

- **Done:** Added a Technology section with two local seven-second VP8 WebM concept videos and static WebP diagrams. Copy explains the electric platform, direct/remote control concept, planned vision AI and implement workflow, while marking all software and field-action claims as unvalidated development directions. Native controls are available; muted playback starts only when substantially visible, pauses out of view and respects manual pause and reduced-motion settings. Static-diagram links support visitors whose browsers cannot play WebM. Added repeatable media generation and verification scripts. A pre-edit source snapshot is in `docs/recovery/2026-12-07-pre-tech-media.zip`.
- **In progress:** Manual browser review of desktop/mobile layout, controls, WebM codec support and reduced-motion behavior; owner confirmation of product claims and original media rights.
- **Broken or risky:** Local browser preview remains blocked by the environment's URL policy, so browser playback and visual polish have not been verified here. The concept videos must never be presented as recorded or validated machine performance. The source repository has no commit; all files remain untracked.
- **Next:** Open the site locally, check both technology clips and still links at desktop/mobile widths, verify controls and reduced motion, then review copy and original-media rights before any publication. No commit, push or deployment was made.
- **Do not touch:** Keep the real road-test footage distinct from concept animations and retain the development qualifiers until field evidence supports a change.

## 2026-12-07 — Motion update

- **Done:** Added staged hero entrance, one-time scroll reveals, system-diagram assembly and disclosure-content transition. Focusable control containers use movement without opacity changes. The video remains manual-play. Motion is disabled by `prefers-reduced-motion`, and off-screen content remains visible if JavaScript or `IntersectionObserver` is absent. Added `docs/motion-rollback.patch` after temp backups proved nonpersistent; `git apply --check` passed. Fresh `node --check script.js` and `tinycss2` parse passed.
- **In progress:** Manual visual review of timing, mobile layout and keyboard/reduced-motion behavior.
- **Broken or risky:** Prior local browser preview was blocked by URL policy, so animations have not been seen in a browser here. Product capability and media-rights caveats from the earlier handover remain open.
- **Next:** Open the local site in Chrome or Edge, scroll through it at desktop and mobile widths, test native disclosures and reduced-motion setting, and adjust timing if needed. No commit, push or deployment was made.
- **Do not touch:** Do not autoplay the road-test video or hide essential content before it enters the viewport.

## 2026-12-07 — System-led redesign

- **Done:** Rebuilt the page around Pehelwan as an integrated electric field system. The hero leads with platform, control, intelligence and tools; native disclosures explain each layer; task cards cover sowing, observation and weeding; engineering, current-build media and status follow. Kept static HTML/CSS/JS and existing local product media. A temp recovery copy of the prior HTML/CSS/JS was made before edits; no Git revision exists.
- **In progress:** Owner review of system messaging and manual browser layout inspection.
- **Broken or risky:** Autonomous and precision functions remain development concepts, not field-validated features. Product photo resolution is limited. Prior local browser preview was blocked by URL policy, so this redesign has no browser visual QA. Media rights, final specifications, certification and launch timing still need owner review.
- **Next:** Inspect the local site at desktop and mobile widths, test disclosures and video, verify capability status with the engineering team, then decide whether to publish. No commit, push or deployment was made.
- **Do not touch:** Keep prototype qualifications, target-price wording and existing enquiry destination unless the owner supplies updated evidence or instructions.

## 2026-11-26 — About update

- **Done:** Added an About section covering owner-supplied vision AI, GPS-guided sowing, vision-led micro-spray weeding, gearbox, Quadra-steer, three-point linkage, remote/direct steering, Indian technology stack, and the battery pack in development. Added About navigation and responsive styles. Fresh source checks found no missing anchors or assets, no CSS parse errors, and no JavaScript syntax errors.
- **In progress:** Owner review of the new wording and local visual layout.
- **Broken or risky:** The owner-supplied national “first” claims remain unverified; one remote/manual control claim conflicts with another Indian manufacturer's public product page. About copy omits broad “first” wording and labels developing features. Browser visual inspection remains blocked by local URL policy.
- **Next:** Confirm status of each feature, supply evidence if a precise “first” claim is desired, and inspect the About section in a local browser before publishing.
- **Do not touch:** Keep the development qualifications and existing prototype caveats until evidence supports a change.

## 2026-11-26

- **Done:** Confirmed the linked GitHub repository and local checkout are empty. Built a responsive one-page site using verified MAMA copy, three product photos, poster, and road-test video. Added a mobile menu, spacing diagram, section navigation, and enquiry links to MAMA's existing contact page. Checked JavaScript syntax, HTML anchors and asset references, CSS parsing, image decoding and dimensions, trailing whitespace, and a source secret scan. See `BUILD-REPORT.md`.
- **In progress:** Owner review of the page in a local browser and publication decisions.
- **Broken or risky:** Browser visual inspection was blocked by this environment's local URL policy. Production design, operating time, certification, launch timing, and final customer price are unconfirmed on the source page. Media usage rights for publication are unverified.
- **Next:** Open the local page in a browser, inspect desktop and mobile layouts and video playback, review claims and asset rights, then decide on hosting. No commit, push, or deployment was made.
- **Do not touch:** Keep the source qualifications for prototype design figures and target price.
