# Decisions

## 2026-12-10 — Close confirmed launch QA gaps (before remaining implementation)

- **Context:** A live 390 px review found a short mobile menu, a 404 social image, absent legal links and a failed FormSubmit test inquiry. The approved recipient is `updates@mamaapp.live`; the provider's documented AJAX request matches the current code, and a read-only provider check timed out. The cause of the failed inquiry is unverified.
- **Choice:** Keep the existing provider and recipient. Make the mobile menu fill the viewport below the header, use the deployed farm visual for social metadata, and add concise local Privacy and Terms pages linked from the footer. Preserve the form implementation until the provider response can be inspected. Legal copy describes the site's known data path and development status without inventing retention or operational promises.
- **Alternatives and trade-off:** Changing form services or adding a server-side proxy would add an external destination or production component without a diagnosed root cause. Showing a false success would hide failed delivery. The legal pages require owner review before publication, and live delivery remains an open launch gate. Verify mobile layout, keyboard close, package references and the form's controlled response states; a normal revert of this branch restores the prior site. No new dependency or hardware behavior. Model: GPT-6-based Codex; exact version unavailable.

## 2026-12-10 — Replace Engineering image with supplied farm vehicle visual (before implementation)

- **Context:** The owner marked the shaded-yard photo in Engineering and supplied `Realistic Agricultural Utility Vehicle on a Working Farm.png` as its replacement. The 1672×941 RGB image is landscape; the present image box uses a portrait ratio. The feature worktree also contains earlier uncommitted work.
- **Choice:** Copy the supplied image unchanged under a descriptive local asset name, replace only the Engineering image reference and alt/caption, and use its natural ratio with contain fit to preserve the full vehicle. Keep other page media, copy and layout structure. Update the existing browser assertion to expect the new asset and dimensions.
- **Trade-off/check:** The landscape image will be shorter than the old portrait photo in that column, but preserves the whole vehicle without cropping. Inspect desktop and phone, run source/media/package checks and review the diff. A normal reviewed revert restores the old reference and ratio; the old asset remains for recovery. No new dependency, visitor data path, destination or machine command. Model: GPT-6-based Codex; exact version unavailable.

## 2026-12-10 — Powered by MAMA in the System section (before implementation)

- **Context:** The owner approved placing `Powered by MAMA` above the System heading to connect Pehelwan's vehicle story to the MAMA autonomy platform. The hero already expands MAMA as Modular Autonomy for Mobile Assets. Earlier edits remain uncommitted in this feature worktree.
- **Choice:** Replace the existing `OUR SYSTEM` eyebrow with `Powered by MAMA`, reusing the current eyebrow mark, type and spacing. Keep the main heading, story panels, hero and header unchanged. This avoids a second label competing with the section title.
- **Check/recovery:** Verify desktop and phone heading layout, source/package integrity and combined diff. A normal reviewed revert restores the eyebrow. No new font, color, dependency, data path or machine behavior. Model: GPT-6-based Codex; exact version unavailable.

## 2026-12-10 — Remove requested status and footer phrases (before implementation)

- **Context:** The owner requested removal of the engineering `Design · field testing pending` tags, `IN DEVELOPMENT` labels and the exact price/development footer sentence from the current homepage. Earlier page and brand edits remain uncommitted in this worktree.
- **Choice:** Remove the four engineering tags and four system labels; shorten the three agriculture category tags to `GPS`, `VISION` and `MICRO-SPRAY`; remove the footer sentence. Retain the section content and real/simulation/concept evidence legend. Clean up styles used only by removed tags. Regenerate the current homepage architecture animation and poster because they also display the exact `IN DEVELOPMENT` words. Do not alter older standalone legacy routes.
- **Trade-off/check:** Removing status qualifiers makes development maturity less prominent, so check that remaining headings, evidence labels and body copy still convey the intended story. Inspect desktop/phone spacing and validate the package. A reviewed revert restores the wording. No new dependency, data path or machine behavior. Model: GPT-6-based Codex; exact version unavailable.

## 2026-12-10 — Remove hero scroll strip (before implementation)

- **Context:** The owner marked the horizontal `SCROLL TO EXPLORE` and chapter-label strip below the hero for removal. The main header navigation and hero CTAs already link to the page sections; the feature worktree contains earlier uncommitted page changes.
- **Choice:** Remove the whole strip, its unused styles and reveal animation, and give the hero content the viewport height previously reserved for the strip. Keep the main header navigation, CTAs and following mission section.
- **Trade-off/check:** The hero loses a redundant section cue but keeps direct navigation. Check desktop and phone layouts, source/package integrity and the combined diff. A reviewed revert restores it. No new dependency, data destination or machine behavior. Model: GPT-6-based Codex; exact version unavailable.

## 2026-12-10 — Remove header company credit (before implementation)

- **Context:** The owner asked to remove “by Shanik AG Pvt Limited” from the header. The visible credit currently spells out “by Shanik AG Private Limited” under the badge and is also in the header link's accessible label. The branch has the prior story and logo edits uncommitted.
- **Choice:** Remove the header-only credit and shorten the link label to “Pehelwan, back to top.” Keep the company name in About and the footer. Leave the logo dimensions and fixed-header spacing unchanged so navigation and scroll offsets remain stable.
- **Verification/recovery:** Check source/reference integrity and desktop/phone header screenshots for spacing and overflow. Review the diff and package. A normal reviewed revert restores the credit. No new dependency, external destination, visitor data or machine behavior. Model: GPT-6-based Codex; exact version unavailable.

## 2026-12-10 — Dark badge supersedes circular mark (before implementation)

- **Context:** The owner supplied `Dark Pehelwan Badge with Ivory Glyph.png` immediately after the earlier circular logo change and asked to use it. This 1254×1254 RGBA asset has transparent outside corners and a fine outer ring. Feature revision `28b3fccc7480b4498a17c4fde4232ff6da271ea9` remains the recovery base; the story rewrite and previous logo replacement are uncommitted.
- **Choice:** Copy the new PNG unchanged to a versioned asset, replace the homepage header/footer/favicon references and related assertions, and retain the current contain fit and header geometry. Remove the superseded untracked circular PNG only after the new references and package pass; its original remains in Downloads. Keep older tracked JPEG assets for recovery.
- **Trade-off/check:** The thin ring may be subtle at favicon size, so inspect desktop and phone logo placements and verify the full 1254-pixel source and package links. No new font, color, dependency, visitor-data path, destination or machine command. No commit or live publication in this request. Model: GPT-6-based Codex; exact version unavailable.

### Outcome

- The new header/footer/tab references use the versioned badge asset. Desktop and 390 px browser captures show the glyph and fine ring, and the package check includes the new asset. The superseded untracked circular copy was removed after verifying it had no active reference; the supplied originals remain in Downloads.

## 2026-12-10 — Circular Pehelwan mark (before implementation)

- **Context:** The owner supplied `Circular ivory Devanagari monogram.png` and asked to use it as the logo. The 1254×1254 RGBA image has transparent outer corners. The working branch is at `28b3fccc7480b4498a17c4fde4232ff6da271ea9` with the prior, uncommitted story rewrite preserved.
- **Choice:** Copy the supplied PNG unchanged under a new asset name and use it for the header, footer and browser icon. Keep the existing rectangular header/footer image boxes and switch their fit to contain so the full circular mark remains visible without changing header height or scroll offsets. Update package assertions to require the new source. Keep the older JPEG for recovery.
- **Trade-off/check:** The visible circular mark is smaller inside the current wide boxes, but the navigation layout remains stable. Inspect desktop/phone header and footer, verify all asset references and package output, and confirm no horizontal overflow. No dependency, visitor data path, external destination, credential or machine control changes. Main publication requires separate authorization. Model: GPT-6-based Codex; exact version unavailable.

## 2026-12-10 — Machine-to-field story rewrite (before implementation)

- **Context:** The owner supplied the section order and concise first-party copy for the machine, engineering, system, software proof, field tasks, other domains and next steps. Base feature revision `28b3fccc7480b4498a17c4fde4232ff6da271ea9`. The owner chose to leave roadmap quarters off rather than publish guessed dates.
- **Choice:** Reuse the existing dark-green type, spacing and button system and existing media. Move the defence concept film after the potential-domain sequence, keep the real road run alongside the machine introduction, and identify the software assets as demo, simulation and concept. Preserve scroll-driven Engineering and System controls while shortening their text. Use phase labels for potential domains and the owner-supplied one-line price disclaimer.
- **Alternatives/trade-off:** A new visual redesign or newly rendered footage would add scope without helping the requested narrative. Removing all capability status could imply tested autonomy, so the short development tags and the proof legend stay visible. The proposed quarters are omitted pending owner-supplied dates. No new dependency, destination, visitor data or machine command.
- **Verification/recovery:** Check page order, copy, section anchors, responsive and reduced-motion rendering, video behavior, source references and release package. Review the complete diff and credential patterns. A normal reviewed revert to this revision restores prior copy/order; main publication requires separate authorization. Model: GPT-6-based Codex; exact version unavailable.

## 2026-12-10 — Remove the hero prototype status line (before implementation)

- **Context:** The owner asked to remove `Prototype stage. Integration and field validation come next.` from the homepage hero. Remote main now contains the supplied logo via PR #7, and the live HTML references that logo in the header, footer and favicon; its JPEG returns HTTP 200. The earlier screenshot showed the prior mark, but the cause of that observed state was not established.
- **Choice:** Remove only the hero status paragraph. Preserve the headline, main description, CTAs, other development-status copy and logo paths. Leave the now-unused class rules alone in this narrow copy edit.
- **Trade-off/revisit:** The hero loses its short status cue, while the later What Comes Next section still describes integration and testing. Revisit if the owner wants a different concise status near the CTAs.
- **Verification/recovery:** Run source, responsive browser and package checks; inspect hero spacing and the diff. A normal revert restores the paragraph. No dependency, data path, credential or physical-hardware change. Model: GPT-6-based Codex; exact version unavailable.

### Outcome

- Removed the single hero paragraph. Phone 390×600 and desktop 1600×1000 captures show the CTAs and scroll prompt without an awkward gap or horizontal overflow. Fresh source/media and packaged-release checks passed. No form or logo path changed in this edit.

## 2026-12-10 — Use the newly attached JPEG logo (before implementation)

- **Correction:** The owner supplied `Pehelwan_Tractor_Logo.jpeg` after the earlier extensionless PNG. It is the same square cream `प` mark by visual inspection, but this named JPEG is now the requested source. The earlier PNG choice below is superseded before publication.
- **Choice/trade-off:** Copy the JPEG unchanged into a new versioned asset and point the header, footer and favicon to it. Its 665,393 bytes are smaller than the temporary 1,144,867-byte PNG. Remove only that temporary, untracked PNG I added. Keep the existing centered display crop and inspect that the mark stays complete.
- **Verification/recovery:** Compare source and copy hashes, run site/package checks, inspect phone and desktop previews, and review the diff. The old illustrated assets remain available for a normal revert. No new data path, dependency or credential. Model: GPT-6-based Codex; exact version unavailable.

### Outcome

- The copied `pehelwan-mark-2026.jpeg` has the same SHA-256 hash as the attached JPEG (`915addd7c614c84fa92dd615c2f0987a3c8de84b6319ff54c356e855c1f481aa`). Removed only the temporary untracked PNG from the earlier attempt. The homepage now uses the JPEG in its header, footer and icon link; the old logo assets are unreferenced there.
- Site/media, desktop and phone browser, static build and package checks passed. The 390 px header and desktop footer previews show the complete mark. The favicon URL is packaged; its final 16 px tab rendering has not been independently inspected.

## 2026-12-10 — Replace the site logo (before implementation)

- **Context:** The owner supplied an extensionless 1254×1254 RGB PNG containing a cream `प` mark on a dark square and asked to use it in place of the old illustrated logo. The homepage currently references the old JPEG in the header/footer and an SVG favicon that embeds that JPEG.
- **Choice:** Copy the supplied PNG unchanged into versioned site assets and use it for the header, footer and favicon. Keep the existing compact landscape logo boxes and center-crop their dark margins; inspect that no part of the mark is cut off. Keep the company credit and accessible link names. Retain the old asset only as an unreferenced recovery artifact.
- **Alternatives/trade-off:** A regenerated or traced icon could distort the supplied mark. The original PNG is about 1.1 MB and its generous margins may make the mark small at favicon size; inspect the actual rendered layouts and tab. A new filename avoids stale logo caching. No remote image source or runtime package is added.
- **Verification/recovery:** Check source hash against the copied asset, references and package inclusion; inspect desktop/phone header and footer plus favicon; run existing site/package checks and review the diff. A normal revert restores the old references and sizing. No visitor data, credential or machine behavior changes. Model: GPT-6-based Codex; exact version unavailable.

## 2026-12-10 — Refine the hero acronym and expansion (before implementation)

- **Correction:** The owner refined the prior local hero wording to `MAMA / Modular Autonomy for Mobile Assets`, explicitly to separate the short name from its full form. The earlier local choice below is superseded, not a separate published version.
- **Choice/trade-off:** Use the slash exactly as supplied and turn off uppercase transformation for this hero eyebrow only, leaving its existing color, size and spacing tokens. This preserves the intended title case; check that the longer displayed line fits a 390 px phone.
- **Verification/recovery:** Review desktop/phone captures, run source/package checks and inspect the diff. Reverting these two presentational lines restores the prior label. No data path, dependency or credential changes. Model: GPT-6-based Codex; exact version unavailable.

### Outcome

- The hero now displays `MAMA / Modular Autonomy for Mobile Assets` with only its uppercase transform overridden. The 390×600 and 1600×1000 captures show the phrase on one line, with no horizontal overflow. Source and packaged-release checks passed. The prior uncommitted form notice removal remains intact.

## 2026-12-10 — Hero identity line (before implementation)

- **Context/choice:** The owner asked to replace the homepage eyebrow `PEHELWAN · GROUND AUTONOMY` with `MAMA Modular Autonomy for Mobile Assets`. Use that exact wording in the existing eyebrow element and retain its established type and color tokens.
- **Trade-off/revisit:** The longer line may wrap on narrow screens. Check mobile layout and revisit typography only if it overlaps or overflows. The product name, main headline and other brand content stay as they are.
- **Verification/recovery:** Run the local page and package checks, inspect desktop/phone captures and review the diff. A normal revert restores the previous label. No new data path, dependency or credential. Model: GPT-6-based Codex; exact version unavailable.

### Outcome

- Replaced only the hero eyebrow text. The existing uppercase styling displays it consistently with the site. Desktop 1600×1000 and phone 390×600 captures show no wrap or horizontal overflow; source and package checks passed. The earlier local form-notice removal remains uncommitted beside this edit.

## 2026-12-10 — Remove inline form disclosure (before implementation)

- **Context:** The owner specifically asked to remove the sentence below the written-interest fields that names FormSubmit, its recipient and retention period. The form currently references that paragraph through `aria-describedby`; the no-JavaScript fallback shares its CSS class but is separate.
- **Choice:** Remove the visible sentence and its now-invalid ARIA reference. Keep the actual delivery destination, data fields, error handling, phone fallback and no-JavaScript notice unchanged. Adjust the browser check to require the old paragraph to be absent.
- **Trade-off and revisit:** The form looks simpler, but it no longer tells visitors at the point of submission that a third party processes their details. The provider and retention remain documented in project records. Revisit if the owner adds a privacy page or wants a shorter disclosure near the form.
- **Verification/recovery:** Check source structure, browser form behavior and packaged release; inspect the diff. Revert this small edit if the notice is needed again. No new dependency, destination or credential. Model: GPT-6-based Codex; exact version unavailable.

### Outcome

- Removed the paragraph and its `aria-describedby` reference. The no-JavaScript notice still uses the existing style class. The browser check now asserts the inline paragraph is absent; the endpoint and data path are unchanged.
- Fresh site, JavaScript syntax, 390 px browser form flow and packaged-release checks passed. The mobile form capture shows the submit button directly after the fields with no leftover blank notice row. The visitor no longer sees the provider or retention information at the point of submission; revisit if a shorter notice or privacy page is requested.

## 2026-12-10 — Live registration delivery repair (before implementation)

- **Context:** The owner showed a failed submission on `pehelwan.live`. Remote `main` is `42e7dba` and the public page/script serve the form. FormSubmit's preflight permits the site's origin, but the site currently hides the provider's rejection reason behind one generic error. The owner cannot access the configured `info@mamaapp.live` inbox, so its activation link cannot be confirmed by the owner. A replacement inbox the owner controls is pending.
- **Choice:** Keep the in-site written flow and phone fallback. When the owner supplies an accessible recipient, update only the exact FormSubmit destination, adjacent disclosure and endpoint assertions. Show a specific, plain-language fallback when FormSubmit reports that an inbox still needs activation; preserve entered text after any rejection. Do not treat HTTP 200 or a nonempty `"false"` string as delivery. Retain the bounded timeout and explicit success check.
- **Alternatives/trade-off:** Retrying the inaccessible inbox cannot solve activation. Redirecting to a `mailto:` draft shifts work to the visitor's email app and does not confirm delivery. Silently hiding an unactivated form would prevent the requested written path. The replacement address is visible in page source until FormSubmit supplies an activated opaque link. A provider response may still fail for reasons other than activation; do not claim the cause without response evidence.
- **Scope/verification/recovery:** Work from clean `42e7dba` in an isolated branch. Update form destination and error presentation, targeted browser/package checks and current records. Mock accepted, activation-rejected and network-failed responses without contacting the live provider or exposing visitor data. Check desktop/phone layout, source/package checks and diff/secret scan. The existing live commit is the recovery reference; do not publish a new recipient until the owner explicitly supplies it and the release gate is met. Model: GPT-6-based Codex; exact version unavailable.

### Outcome

- The owner explicitly selected `updates@mamaapp.live` as the inbox they control. Updated the one form endpoint, its adjacent disclosure and exact endpoint checks. Kept provider messages out of the DOM except for a fixed activation-specific explanation; other failures stay generic. The browser's explicit `"true"` success check remains.
- Source/media, JS syntax, desktop/phone/reduced-motion browser and packaged-release checks passed. FormSubmit origin preflight was allowed. A controlled local-page submission with dummy details displayed the activation-specific response. After the owner reported activation, a second dummy submission showed success, and the owner reported inbox receipt. The earlier user screenshot is evidence of a failed page submission, not of its provider-side cause. Commit and live publication remain separate decisions.

## 2026-12-10 — Written Pehelwan interest form (before implementation)

- **Context:** The owner wants written registration on Pehelwan after first requesting internal About/Discuss destinations and a feature-branch commit/push. The static site has no submission backend. The owner supplied `info@mamaapp.live` as the recipient and authorized a hosted form service. Current base is feature branch `0ae57ddeed3d5e925d98fcc9178d993b84fa673f` plus the uncommitted internal-section change.
- **Choice:** Put a short, accessible form in the existing Discuss section. Ask for name, email and use-case description, with organization optional; collect no files, passwords, payment or hardware credentials. Send by browser POST to FormSubmit's AJAX endpoint for the supplied inbox, show success/error on the same page and retain visible telephone links as a fallback. Use no runtime library or API key. Add a hidden honeypot and a plain disclosure that FormSubmit handles delivery. Preserve native field constraints and set a bounded request timeout. Keep Submit unavailable when JavaScript is disabled because the AJAX endpoint otherwise returns JSON rather than a useful page.
- **Alternatives/trade-off:** A new Vercel function plus mail API needs credentials, an outbound email provider and a larger production failure surface. Formspree needs an account-specific endpoint the owner has not supplied. FormSubmit accepts an email-address endpoint but requires inbox activation after the first submission; the owner must confirm receipt before main publication. Its documentation says unactivated and archived submissions are retained up to 30 days; a failed provider response leaves the phone path visible. The recipient address appears in client source. No claim of tested delivery until an actual submission and activation are confirmed.
- **Trust boundary and verification:** Visitor-entered name, email, optional organization and task description leave pehelwan.live for FormSubmit; the provider processes and emails them to `info@mamaapp.live`. No copy is stored by site code. Validate client length and required fields, avoid reflecting typed data into HTML, handle network errors and duplicate submits, and check desktop/phone/reduced-motion layouts plus a mocked success/failure browser path. Review the generated package and scan for credentials; never submit live personal data during automated tests. No physical-machine command. Normal reviewed revert of this scoped change removes the form; provider-side submissions already delivered or retained would require separate owner action. Model: GPT-6-based Codex; exact version unavailable.

### Outcome

- The first source edit was rejected by automatic approval review because the owner had approved a hosted service in general but not FormSubmit's exact endpoint and fields. The owner then explicitly approved FormSubmit for those fields and `info@mamaapp.live`; the same scoped edit completed.
- The finished form uses native fields, no library, an empty `_honey` field, a 15-second client timeout and explicit JSON success handling. Browser fixtures replace `fetch`, so success/failure and the no-JavaScript phone fallback were tested without exporting visitor data. Provider activation and actual inbox receipt remain unverified. [FormSubmit documentation](https://formsubmit.co/documentation) describes the AJAX endpoint and retention; its [help page](https://formsubmit.co/help) describes activation and mail delivery.

## 2026-12-10 — New vehicle and tree in the fleet film (before implementation)

- **Context/choice:** The owner supplied a red-and-green compact utility-vehicle image and wants it in the Technology fleet film, with a small tree replacing the crate. Clean starting revision: `3a6a5507a44696a072e654da9029cca3bf7c6fb7`. Make a transparent straight-down interpretation of the supplied angled vehicle for all three animated machines. Make a transparent overhead tree, remove the crate baked into the existing field artwork at render time, and place the tree at the same authored obstacle location. Change the detection label and accessible video description. Keep the existing route sequence, fleet states, duration and concept/simulated-data framing, allowing a minimal detour adjustment if the new sprite's footprint requires clearance. Use versioned output media URLs to avoid stale browser video caches.
- **Alternatives/trade-off:** Pasting the angled studio image into the overhead field would break perspective and show its gray backdrop. Regenerating the whole field could move the crop lanes away from the existing route coordinates. A bounded clear-soil blend plus tree cutout preserves the lane layout but must be inspected for visible retouching. The overhead vehicle is an illustration of the supplied design, not an exact mechanical drawing or field evidence.
- **Scope/verification/recovery:** Change the fleet renderer, new source cutouts, WebM/poster, the one video reference and its media specification, plus affected provenance/release records. Preserve original source media and historical reports. Re-run the full authored-footprint clearance check, decode all 480 frames, inspect the eight story moments and desktop/phone poster, then run source/package/browser checks. No new runtime dependency, visitor data, external destination or hardware control. Normal reviewed revert to the clean starting revision restores the former film; no rollback is authorized. Model: GPT-6-based Codex; exact version unavailable. Built-in image-generation model/version unavailable.

### Outcome

- The generated cutouts retain the supplied design's red roof, green frame, silver cargo bed and four tires; the tree reads as a compact overhead canopy. The original field and earlier film remain untouched. A 2-pixel detour shift cleared the new vehicle's full 2D footprint after the initial geometry run found a tiny intersection. A first inpaint left a soft patch; blending nearby soil from the same lane gave a more continuous texture. Keep the illustrated route and tree scale under review if the vehicle artwork changes again.
- The rendered poster and decoded eight-frame storyboard show the detection, detour and three-vehicle fleet sequence. Source/media and release-package checks passed; local Edge checks passed at 1600px, 390px and 390px reduced motion. The reduced-motion test initially assumed metadata would load; with `preload="none"`, a paused poster correctly remains at readyState 0, so the assertion now tests that behavior. No physical clearance or autonomous performance has been verified.

## 2026-12-09 — Pehelwan browser-tab icon

- **Request/choice:** Replace the generic M favicon with a square view of the existing Pehelwan logo. Crop its central figure, orange sun and green field in an SVG wrapper that embeds the unchanged logo JPEG; use a new filename so browsers request the new icon rather than reuse the cached M. The tab label remains the page title.
- **Reason/trade-off:** The full wide logo would be too small to recognize in a 16-pixel tab. Embedding the existing 180 KB JPEG keeps the exact supplied artwork and makes the SVG self-contained, at a modest one-time icon transfer cost. No new image-generation asset, dependency or runtime script.
- **Verification/recovery:** Preview at tab scale, check favicon MIME/reference in the production package and live URL after the established main-branch publication. Clean previously live base `549e4c8b8a11d08d6a0acbb091fc02c4ce27579f`; normal reviewed revert only. No visitor data or hardware effect. Model: GPT-6-based Codex; exact version unavailable.

## 2026-12-09 — Unnumbered section labels and shorter captions

- **Request/choice:** Remove the four named crop-row/mission/application text fragments. Preserve the crop-row film and static-diagram link, removing the now-empty caption line and footnote styling. Remove visible chapter prefixes and matching fleet/milestone decorative numbers; preserve internal chapter data, anchor IDs, list semantics and feature-position readouts. Close the milestone indentation left by its removed counters.
- **Verification/recovery:** Scoped presentation change, no new performance claim, dependency, media, external destination, visitor data or hardware command. Check phrase/prefix absence, static link, responsive spacing and all six chapter links, then build and verify production under existing authorization. Clean live recovery base: `92b2729bdb39ebb123257681df951f4a6891c6c6`; normal reviewed revert only. Model: GPT-6-based Codex; exact version unavailable.

## 2026-12-09 — Power figure and spelled-out feet units

- **Request/choice:** Add the owner's supplied 24 horsepower figure as a fourth specification and spell both length units “feet”. Use four columns on wide screens, two on tablets and one on phones so the longer units remain readable. Give units their own normal letter spacing rather than inheriting the large numbers' tight tracking. Remove the November-only attribution from the existing figures note because the owner supplied power in this December update.
- **Verification/recovery:** The 24 horsepower value is owner-reported, not independently measured. Check exact values/labels, single-line units, responsive bounds and the following chapter link, then build and verify the established live destination. No runtime/dependency/data-flow change. Clean, live recovery base: `7b1c3bed4f2314849858ec5738e2784e94088867`; normal reviewed revert only. Model: GPT-6-based Codex; exact version unavailable.

## 2026-12-09 — Remove the requested presentation labels and caveats

- **Request/choice:** Remove the named hero/defence labels and fleet/field disclaimer paragraphs, shorten the simulation note and remove “not validated deployments” from Applications. Also remove the defence film's adjacent duplicate AI-generated illustration note. Delete empty elements and their exclusive styles rather than leave blank text blocks; keep the remaining defence label aligned on the right.
- **Scope/verification:** This is an owner-directed copy reduction, not new performance evidence or a change to machine behavior. Media, functional feature descriptions, links and video playback stay intact. Update the field-card browser assertion to expect the explicitly removed paragraph to be absent. Check rendered desktop/phone spacing, phrase absence and production packaging before publication. No dependency, credential, data flow or external destination change. Recovery is the clean, live revision `a670c34eadcc9bf656a5ef3e666105719c6d94ad`; normal reviewed revert only. Model: GPT-6-based Codex; exact version unavailable.

## 2026-12-09 — Scroll through the four system layers

- **Request/choice:** Replace the left static System diagram with Perception & AI, Navigation, Operator control and Task hardware, presented one at a time in both scroll directions. Reuse the Engineering section's position-driven controller for both sequences. Keep its existing hooks and timing, with separate per-instance state. The right architecture film remains automatic and sticky beside the desktop sequence; it precedes the text on narrow screens.
- **Alternatives/trade-off:** A timed carousel would not follow the reader's scroll direction; a second independent controller would duplicate the same behavior. Native page position and previous/next controls keep the sequence reversible without trapping wheel, touch or keyboard input. Reduced motion, disabled JavaScript and insufficient viewport height retain all text in a normal list. Shared code means Engineering needs regression checks.
- **Boundaries/verification:** Four authored DOM panels per instance, ephemeral active index/geometry only, no new dependency, persistence, external input or machine command. Retain development qualifications and the existing film/static link. Check both directions, controls, resize/preference changes, static fallbacks, responsive alignment and playback; package and verify the existing production destination after the authorized push. No physical capability is validated by the website.
- **Recovery:** Clean base `b124ead48ec448791808a5c9b07e305f8fa51667`; eight-file CRC-verified snapshot `docs/recovery/2026-12-09-pre-system-text-story.zip`. Revert the scoped change with a normal reviewed commit if needed; no rollback executed. Model: GPT-6-based Codex; exact version unavailable.

## 2026-12-09 — Full-cover domain film with a right-side text overlay

- **Request/choice:** The owner wants the “Beyond one terrain” video to cover its whole section, with the existing copy overlaid on the right. Move the media outside the constrained text shell, use an absolute cover layer and keep the right-hand content in normal layout flow. A directional dark gradient protects the text while retaining the vehicle on the left. On phones the copy occupies the lower part of the same full-cover scene, with a bottom-heavy gradient and room above it for the film.
- **Scope/trade-off:** Retain original media, labels, note, CTA, typography scale and existing visibility/reduced-motion behavior. Cover cropping is intentional; match the poster and video focal positions. Content-driven section height prevents clipping on short screens. Remove obsolete split-grid/reduced-motion width overrides. No new media, script, dependency or data path. The ongoing live-site publishing authorization applies to this requested presentation update after verification.
- **Verification/recovery:** Check full-width video bounds, overlay placement, readable labels/copy, CTA, playback/poster, phone/short-screen fit and packaged release output. Base is clean `0d339407a80b41d43b03f110676b12b639d4bc25`; six-file snapshot `docs/recovery/2026-12-09-pre-cover-domain-video.zip` passed CRC. Reverse the scoped HTML/CSS changes through a normal reviewed commit if needed; no rollback executed. Model: GPT-6-based Codex; exact version unavailable.

## 2026-12-08 — Publish the redesign through the existing Vercel project

- **Authorization/context:** The owner explicitly requested merging the redesign into main and making it live. Production `https://pehelwan.live/` and `https://pehelwanwebsite.vercel.app/` currently serve the old main homepage through Vercel; main is `442c4477fe726b0e8509946e3b62f1f81e6049bb`. The branch is `fface33`. GitHub's Vercel status confirms the existing project integration.
- **Choice:** Build a dedicated ignored `dist/` output using Node built-ins. Copy the existing static `public/` routes and assets, then replace only the output homepage with the redesigned root page/styles/script. Put the new page's referenced media under `redesign-assets/`, rewriting its relative HTML/CSS media paths while packaging. Configure Vercel's build/output directory in `vercel.json`. Add canonical/social metadata for the existing production domain. Do not serve the source root or change DNS.
- **Alternatives/trade-off:** Serving the root would expose source/records and lose existing route structure. Overwriting `public/assets/` would collide with three old asset names. A separate output and asset namespace preserve those routes without duplicating committed media or adding packages. The old generator remains usable for legacy content but is not the production entry command.
- **Verification/rollback:** Check build idempotency, all local output references, exact preservation of old deep routes/assets, exclusion of source/records, mobile/desktop HTTP rendering and media delivery. Preview the feature branch before merging where accessible, then verify main's Vercel status and production response. Previous successful Vercel deployment is `8yg9bYhccpCoWaaDWuLQT8c64cH3`; commit `442c447` is the known served artifact reference, not a claim of comprehensive validation. A reviewed revert of the integration returns hosting to public; no data migration. No rollback executed. The owner has authorized release; owner understanding is not independently certified.

## 2026-12-08 — Commit and push the redesign on a review branch

- **Authorization/context:** The owner explicitly requested “commit and push.” This local working folder had no commits or remote. The supplied GitHub repository's `main` is `442c4477fe726b0e8509946e3b62f1f81e6049bb`, containing an earlier bilingual website under `public/` and records stating that main auto-deploys.
- **Choice/reason:** Fetch that history and create `codex/pehelwan-system-redesign` in an isolated linked worktree. Add the current root-level static redesign, its assets/checks and Markdown records. Preserve the old public site, generator and release record unchanged, and archive overlapping remote README/handover/decisions in `docs/legacy/`. Push the feature branch without rewriting history, merging or changing hosting configuration. This satisfies version-control authorization without changing the live website.
- **Scope/trade-off:** This is the first commit containing the local redesign, so all its source/media are included together. The 26 assets total 106,259,649 bytes; no file exceeds 29 MB. Exclude local recovery ZIPs, review media/diffs/results and caches with `.gitignore`; retain them on disk. Both site versions coexist until a separately authorized integration/deployment choice.
- **Verification/recovery:** Fresh root site/media, JS syntax, wheel and video checks passed. Recent desktop/phone footer and illustration browser evidence remains applicable because runtime source is unchanged. Review staged files, secrets, whitespace, existing legacy checks and final remote commit identity before reporting completion. Parent `442c447` is a history/recovery reference, not a newly certified production release. Model: GPT-6-based Codex; exact version unavailable.

## 2026-12-08 — Footer About link and system-interest wording

- **Scope/choice:** Add “About us” in the footer's Connect column, linked to the company's existing `https://www.mamaapp.live/our-journey` route found in its public home-page navigation. Rename “Register vehicle interest” to “Register system interest” and use the existing general contact URL, removing the tractor-specific query. This fulfills the owner's explicit footer/CTA request without creating a new company page or inventing a contact-form query parameter.
- **Risk/verification:** Ordinary external links; the remote site owns destination availability and any contact-data handling. No local form, dependency, visitor data, JS or layout change. Check link text/URLs, local source validation and footer/CTA fit at desktop/phone widths. Five pre-edit files are in `docs/recovery/2026-12-08-pre-footer-about-system-interest.zip`; CRC passed. No Git HEAD, commit, push or deployment.
- **Model:** GPT-6-based Codex; exact model version unavailable.

## 2026-12-08 — Replace abstract field-work icons with illustrated scenes

- **Context/scope:** The owner rejected the three abstract circle diagrams in the agricultural field-work slide. Replace them with readable task illustrations while retaining the three titles, descriptions and development status.
- **Choice:** Create original responsive inline SVG scenes: a sowing route between crop rows, plant observation with detection brackets, and a nozzle targeting a weed between crop plants. Use matching dark-green panels with lime/amber detail and restrained CSS motion. Pause animation offscreen and in hidden tabs; reduced-motion/no-JavaScript views retain a meaningful static illustration. Tablet layouts pair the scene with text; phones stack.
- **Alternatives/trade-offs:** Generic photos would add transfer cost and explain the specific workflow less clearly. These diagrams are best authored as vector markup rather than generated raster images. They illustrate planned functions, without performance readings or claims of real detection/spraying. No external assets, runtime package or machine control.
- **Verification/recovery:** Check three distinct scenes, responsive fit, animation/paused states, reduced motion, preserved copy and current chapter behavior. Eight pre-edit files are saved in `docs/recovery/2026-12-08-pre-field-illustrations.zip`, CRC passed. No Git HEAD, commit, push or deployment.
- **AI model/version:** GPT-6-based Codex; exact version unavailable. SVGs are authored directly in the repository; no image-generation tool is used for these diagrams.

## 2026-12-08 — Four application cards with image backgrounds

- **Request/scope:** Replace Agriculture in the Applications slide with Defence and Municipal services, alongside Industrial sites and Infrastructure inspection, and add image backgrounds to descriptions. Update this section's heading/intro to match; retain the separate agricultural field-work chapter.
- **Choice:** Four image cards in a two-by-two desktop grid, stacked on phones, using decorative lazy-loaded images and a dark gradient for text contrast. Reuse the owner's defence concept poster; generate three matching contextual environments with the built-in imagegen tool. These illustrate possible applications, not verified products/deployments. Keep concise development-qualified descriptions and one imagery/concept note.
- **Alternatives/trade-offs:** Four narrow columns would crowd descriptions; remote stock-image links would add third-party dependencies. Local imagery gives stable delivery, but adds transfer cost; record source/provenance and optimize delivery files if supported without altering their content. No new runtime package, visitor data or external endpoint.
- **Verification/recovery:** Check exactly four requested domains, decoded backgrounds, contrast/legibility, responsive geometry, overflow and existing chapter behavior. Eight-file snapshot: `docs/recovery/2026-12-08-pre-application-image-cards.zip`, CRC passed. No Git HEAD, commit, push or deployment.
- **AI model/version:** GPT-6-based Codex; exact version unavailable. Image-generation provenance and final prompts will be recorded with the assets.

## 2026-12-08 — Remove the Planned Technical Flow slide

- **Scope/choice:** The owner explicitly requested removal of the complete Planned Technical Flow section, including its four stages, both domain panels and closing note. Delete that section and its exclusive CSS; keep the preceding crop-row vision slide and following chapter transition. Update the README's now-stale technical-flow description. No replacement content is requested.
- **Alternative/trade-off:** Collapsing or hiding the section would retain unwanted content and spacing; removing it from the document matches the request and shortens the page. Shared styles, media, scripts and other development labels remain.
- **Verification/recovery:** Check removed selectors/ID, existing site references/CSS/media and desktop/mobile transition from crop-row content into Applications. Six pre-edit files are in `docs/recovery/2026-12-08-pre-remove-technical-flow.zip`, CRC verified. No Git HEAD, commit, push or deployment. No dependency, data or network change.
- **AI model/version:** GPT-6-based Codex; exact version unavailable.

## 2026-12-08 — Move animated architecture into the System section

- **Context/scope:** The owner requested replacing the System section's right-side text accordion with the existing “ANIMATED AUTONOMY ARCHITECTURE / CONCEPT ONLY” diagram and removing its separate “Intelligence connected to action” copy slide. The owner explicitly clarified that the next crop-row vision slide should remain.
- **Choice:** Move the existing architecture video/figure beside the left overview diagram, preserving its source, static link, concept label and automatic muted playback. Remove the accordion and the old duplicate article/copy. Keep all seven videos, the crop-row article and other technology content. Stack the paired System figures at narrow widths.
- **Alternatives/trade-offs:** Duplicating the architecture film in both places would retain the redundant slide the owner rejected. A newly drawn diagram is unnecessary because the owner named the existing animation. No media generation, new dependency or destination is needed. Source files remain available for recovery.
- **Verification/recovery:** Verify one architecture video in System, no duplicate copy/accordion, crop-row preservation, responsive fit and existing playback/reduced-motion behavior. Nine pre-edit files saved in `docs/recovery/2026-12-08-pre-system-diagram-relocation.zip` (CRC passed). No Git HEAD, commit, push or deployment.
- **AI model/version:** GPT-6-based Codex; exact version unavailable.

## 2026-12-08 — Correction: one engineering feature at a time

- **Context:** The owner clarified that only one feature should be shown, with downward scrolling advancing Geometry→Drivetrain→Interface→Power and upward scrolling returning to the previous feature. This explicitly replaces the earlier independent-row reveal interpretation.
- **Choice:** Use native page scroll through a bounded track with a sticky card. All four source rows share one grid cell; exactly one is visible and exposed to assistive technology while enhanced. Keep the rover image alongside and sticky on desktop; the image/intro scroll away on phones. Previous/Next buttons provide keyboard access to the same scroll positions. Scroll position determines state in both directions; no wheel capture, new library or external destination.
- **Trade-offs/fallback:** The sequence requires some deliberate scroll distance, now requested by the owner. A timed carousel would not follow reverse scrolling; capturing wheel steps would interfere with touch/keyboard input. Keep the static list when JavaScript is absent, reduced motion is requested, printing, or the viewport cannot fit the card. Inactive cards retain layout space to avoid jumps, but use visibility/ARIA state to avoid duplicate visible or announced descriptions.
- **Verification/recovery:** Verify one visible card throughout the track, all four states forward/reverse (especially Drivetrain→Geometry), controls, exit, resize and readable fallback. Eight files saved in `docs/recovery/2026-12-08-pre-engineering-single-feature.zip`, CRC verified. No Git HEAD; no commit, push or deployment.
- **AI model/version:** GPT-6-based Codex; exact version unavailable.

## 2026-12-08 — Reveal engineering features individually on scroll

- **Context and scope:** The owner requested Geometry, Drivetrain, Interface and Power appearing one by one while scrolling. Preserve all four descriptions, the image, responsive layout and other chapter behavior.
- **Choice:** Replace the whole Engineering copy reveal with an independent viewport animation for each existing row. A brief fade and 16 px rise runs on entry and resets only after the row fully leaves view, allowing reverse-scroll replay. Stagger only rows entering together, with a short capped delay. Observe the stable row box and animate its children to avoid moving the observer target.
- **Alternatives/trade-off:** A pinned single-card slideshow would change reading order and require extra scrolling. Permanently hiding upcoming rows makes failure handling harder. Keep baseline content visible in normal flow; add animation only on entry. Reduced motion, print, unavailable observer and JavaScript-off states show the full text. A fast jump may bring several rows into view together, handled with a small stagger rather than scroll blocking.
- **Verification/recovery:** Check forward/reverse row entry, responsive layout, reduced-motion changes and no-JavaScript fallback alongside existing site/scroll/video checks. Seven pre-edit files are saved in `docs/recovery/2026-12-08-pre-engineering-row-motion.zip` (CRC verified). No Git HEAD exists; no commit, publication or machine operation is authorized.
- **AI model/version:** GPT-6-based Codex; exact model version unavailable. No new dependency or network destination.

## 2026-12-08 — Simplify navigation, pair demo with copy, unify imagery and type

- **Context:** The owner requested unnumbered header labels, the pictured road-demo video at half width with adjacent text, the newly supplied shaded-yard rover PNG replacing other rover photographs, and consistent typography.
- **Choice:** Remove only the visible header numbers while retaining chapter keys for scroll tracking. Use equal desktop columns for the road video and its explanation, stacking on phones. Remove the redundant road-photo gallery and make the supplied PNG the sole standalone rover photograph in Engineering and the social preview. Retain video content and its matching poster frames. Apply a shared responsive type scale to display, section, feature, card, body and label text.
- **Alternatives and trade-offs:** Replacing both old photo placements with duplicate copies was considered; one strong photo beside Engineering avoids repetition. A new font download is unnecessary because a common scale can unify the existing system font. The 4.16 MB PNG is preserved unchanged; a smaller delivery encode may be considered later. Image provenance is owner-supplied, so the caption does not claim an unedited field record. No package, destination, credential or physical-machine operation changes.
- **Verification and recovery:** Check unnumbered desktop/mobile navigation, chapter tracking, the 50/50 demo layout, full image framing, phone typography and existing video behavior. `docs/recovery/2026-12-08-pre-rover-demo-type-refresh.zip` preserves nine pre-edit files and passed CRC. Git has no HEAD and files are untracked.
- **AI model/version:** GPT-6-based Codex; exact model version unavailable. No image generation or source-image editing.

## 2026-12-08 — Correction: tell the story across the entire page

- **Context:** The owner clarified that scroll storytelling should explain the whole company/product journey to a first-time visitor, including what has been built and the technology used. The preceding defence-only story was the wrong scope. Its source state is preserved in `docs/recovery/2026-12-08-pre-whole-page-story.zip` (eight entries, CRC passed), alongside the earlier ten-file pre-session snapshot.
- **Choice:** Sequence the page as idea → physical build → connected architecture → software workflow → applications → next development steps. Keep the supplied defence film immediately after the hero as a compact supporting concept. Replace its local story controller with page-wide chapter tracking in the thin header, a continuous progress line, chapter numbers and links between chapters. Reorder the technical evidence to mission planning, depth/navigation simulation and fleet concept. Add a concise overview of the known technology categories without inventing software libraries or verified capabilities.
- **Trade-off and verification:** This changes content order and navigation, so verify every anchor, the chapter state in both scroll directions, mobile navigation, reduced motion and no horizontal overflow. The existing autoplay behavior remains. No dependency, destination, credential, visitor data or hardware action is introduced. The physical prototype, supplied simulation and sample planning screen retain distinct evidence labels.
- **AI model/version:** GPT-6 Astra for this correction; prior session variant unavailable. No generated media.

## 2026-12-08 — Compact header and reversible film story

- **Context:** The owner asked for a thinner header, content beside the second (defence) film, a story that changes on scroll in both directions, and less empty space. The current header is at least 8.75 rem on desktop, while the defence film fills the full width before a separate padded copy block. The mobile hero and following mission bridge also have large vertical pauses. There is no Git HEAD; `docs/recovery/2026-12-08-pre-story-header-refine.zip` preserves ten pre-edit files and passed CRC.
- **Alternatives:** Reduce margins only; scrub the ten-second MP4 by scroll position; build a sticky film beside short in-flow story beats, with a reversible active-state indicator.
- **Choice:** Keep the supplied film playing automatically and place it beside three numbered narrative beats on desktop. Use a passive scroll and animation-frame update to select the beat nearest a viewport reading line when scrolling down or up. Stack the film and beats in natural flow on narrow screens and under reduced motion. Tighten header, hero and mission spacing with coordinated scroll offsets. Keep every concept and validation caveat visible.
- **Reason:** The existing film has no verified semantic frame boundaries for seeking. In-flow beats provide a sequence without depending on a fragile video scrub, while the adjacent layout occupies the current dead area. The responsive fallback remains readable without JavaScript.
- **Cost and risk:** Sticky layout can crowd short viewports and fixed headers can cover anchors if offsets drift. A scroll listener must avoid layout work outside the chapter. Visual and reverse-scroll tests are required. This is a static presentation change with no new dependency, destination, visitor data, credential or machine command.
- **Revisit when:** Target-device review shows a preferred pacing, a shorter header treatment, or the owner supplies verified cross-domain footage with meaningful scene markers.
- **AI model/version:** GPT-6; runtime variant unavailable. No generated media or new package.

## 2026-12-08 — Add concept film and automatic visible playback

- **Context:** The owner supplied a new Hailuo MP4 and asked for it directly below the homepage, with every video/animation starting automatically and no play/pause controls. The file is a 10.125-second, 1344×768, 24 fps cinematic scene of an imagined defence logistics vehicle, 18,107,088 bytes. It does not depict verified Pehelwan hardware or a deployment. Current concept clips already start when substantially visible, but the depth simulation and road test require controls. The checkout has no Git HEAD; `docs/recovery/2026-12-08-pre-auto-media-defence-film.zip` contains nine pre-edit files and passed CRC.
- **Alternatives:** Add `autoplay` to every video and start all downloads at page load; leave technical videos click-to-play; use one viewport-aware controller for all non-hero videos.
- **Choice:** Place a clearly labeled, full-width concept-film section between the hero and mission bridge. Copy the owner MP4 unchanged, create a decoded-frame poster, remove native controls from the six non-hero clips, and give them a shared automatic visible-playback class. Keep the existing observer's offscreen pause, loop, muted audio, static posters and reduced-motion behavior. The hero retains its own automatic decorative playback logic.
- **Reason:** Visitors see motion without buttons while the 18 MB new film and other heavy clips wait until they enter view. Muting supports browser autoplay rules, and explicit concept labels avoid implying a defence product or operating capability.
- **Cost and risk:** The new file adds 18.1 MB of possible media transfer. A browser may still block autoplay; the poster remains. WebM codec support varies. Muting means any source audio is intentionally not played. Reduced-motion viewers see still imagery. No new runtime dependency, credential, visitor data, external destination or hardware command.
- **Revisit when:** The owner supplies a verified cross-domain demonstration, requests sound or approves smaller delivery encodes after target-device review.
- **AI model/version:** GPT-6; runtime variant unavailable. No image generation; the poster is a decoded video frame.

## 2026-12-08 — Replace the Engineering section photograph

- **Context:** The owner pointed to the outdoor close-up in the Engineering section and asked for a different photo there, without supplying a new file. The project already has a distinct owner-sourced road photograph of the current Pehelwan vehicle. `docs/recovery/2026-12-08-pre-engineering-photo-swap.zip` preserves six pre-edit files and passed CRC. The checkout has no Git HEAD.
- **Alternatives:** Use the brighter edit of the same outdoor scene; generate a new machine image; reuse the real road photograph already present in Current Build.
- **Choice:** Show `assets/pehelwan-road-view.webp` in Engineering, with matching alt text, dimensions and a road-image caption. After visual review, hold the image panel at its previous 38-rem height and crop the taller source around the vehicle. Keep the source media unchanged and retain the original outdoor file in assets for recovery.
- **Reason:** This is a visibly different real vehicle photo and needs no invented or unverified machine imagery. The tall framing fits the existing image panel.
- **Cost and risk:** The road photo will also appear in Current Build. Duplication can be resolved when another approved real photo is supplied. This is a static local image change with no visitor data, runtime dependency, new destination or physical-machine command.
- **Revisit when:** The owner provides a preferred replacement photo or requests distinct imagery for each section.
- **AI model/version:** GPT-6; runtime variant unavailable. No image-generation model used.

## 2026-12-08 — Pixxel-inspired pacing and smoother homepage motion

- **Context:** The owner asked for a smoother Pehelwan site using https://www.pixxel.space/ as inspiration. That page leads with a concise platform message and then separates its hardware, software and applications into spacious chapters. Pehelwan's current first view has a dense four-layer card over the cinematic film, while coarse desktop wheel input uses a 145 ms easing constant. The checkout has no Git HEAD; `docs/recovery/2026-12-08-pre-pixxel-inspired-refresh.zip` contains seven pre-edit files and passed CRC.
- **Alternatives:** Adjust wheel speed alone; copy the reference's layout or assets; adapt its narrative pacing and motion to Pehelwan's supplied film and established design language.
- **Choice:** Simplify the first view to a large, development-qualified autonomy statement over the existing film, move the detailed four-layer explanation into the following system chapter, add a short mission bridge, soften section entrance and coarse-wheel easing, and make the fixed header settle visually on scroll. Keep native touch, trackpad, keyboard and reduced-motion behavior.
- **Reason:** The film and proposition need more breathing room, while software plus hardware must remain obvious on the first screen. A small number of reversible HTML/CSS/JS edits can change the feel without introducing a framework or new media.
- **Cost and risk:** Visual preference and wheel feel need target-device review. The taller/clearer typography may need responsive tuning; reduced-motion and no-JavaScript views must remain readable. The reference is inspiration, with no copied branding or assets. No new runtime dependency, external destination, credential, visitor data or hardware action.
- **Revisit when:** The owner reviews desktop mouse and phone motion or provides a specific Pixxel interaction to match.
- **AI model/version:** GPT-6; runtime variant unavailable. No asset-generation model used.

## 2026-12-08 — Replace the depth/navigation simulation

- **Context:** The owner supplied run_20261208_145647_depth_hud.webm and explicitly asked to remove the previous depth video and add this one. The new file decodes at 840×380, 20 fps for 1,382 frames (69.1 seconds). Representative frames show a color depth view, local navigation map and Follow-state HUD. The old video/poster and affected source are preserved in docs/recovery/2026-12-08-pre-depth-video-replacement.zip (CRC passed). The checkout has no Git HEAD.
- **Alternatives:** Overwrite the existing asset URL; add the new clip beside the old; replace the old with a new versioned asset URL and remove the obsolete files.
- **Choice:** Use a new versioned WebM and poster path in the existing Technology feature, update its duration and description, then remove the superseded media files after verification. Keep the new owner video byte-identical and derive only the poster from a decoded frame.
- **Reason:** One clip matches the owner's replacement request. A changed URL avoids stale browser caching, while the recovery archive retains the prior file.
- **Cost and risk:** New media is 17.7 MB versus the previous 10.1 MB and still uses WebM. It is simulation output, not field evidence. No runtime dependency, external destination, credential, visitor data or hardware command.
- **Revisit when:** A smaller approved export or verified machine recording is available.
- **AI model/version:** Primary model: gpt-6-sol. No generation model used; the poster is a decoded frame.

## 2026-12-08 — Refresh the opening story and motion

- **Context:** The owner says the homepage does not look strong, asks for smoother motion and new text. The opening hero has a full-width cinematic background but a single text column with unused visual space. The wheel controller already smooths coarse desktop mouse input. The checkout has no Git HEAD; docs/recovery/2026-12-08-pre-home-refresh.zip contains the affected pre-edit source and passed CRC.
- **Alternatives:** Rewrite text only; add a new background asset; add a system-layer panel beside revised copy and tune existing motion.
- **Choice:** Keep the supplied film and logo. Recompose the hero into a strong headline and a translucent four-layer system view that explains perception, planning, control and the machine. Use two in-page actions. Adjust existing entrance timing and desktop wheel easing modestly, retaining native trackpad, touch, keyboard and reduced-motion behavior.
- **Reason:** The first screen should communicate the product's software-plus-hardware direction at a glance, while giving the video space and a clear reading order.
- **Cost and risk:** New wording and layout need responsive and contrast checks. Slower easing can feel laggy on some mice; preserve a simple constant for later tuning. Claims remain development-qualified. No media, dependency, external endpoint, data collection or hardware behavior changes.
- **Revisit when:** The owner provides a specific visual/motion reference or reports target-device feel.
- **AI model/version:** Primary model: gpt-6-sol. No asset generation.

## 2026-12-08 — Remove prototype photo from the opening hero

- **Context:** The owner pointed to a screenshot of the first screen and requested removal of the tractor photo panel. The cinematic film already covers the hero background. The repository has no Git HEAD; docs/recovery/2026-12-08-pre-hero-photo-removal.zip preserves six affected source/record files and passed CRC validation.
- **Alternatives:** Hide the photo only with CSS; replace it with a new visual; remove the hero figure and give the film the full background area.
- **Choice:** Remove the hero figure markup and unused hero-photo styles, switch the hero content to one column, and stop preloading that photo. Keep the owner image asset and other page media intact. The clip remains a muted, looping background with the same concept label and reduced-motion poster.
- **Reason:** The video can occupy the visual space the owner selected, while the opening message stays readable and the owner-supplied image remains available for later use.
- **Cost and risk:** The film may be more visually prominent as scenes change; check text contrast on desktop and narrow viewports. No new media, dependencies, external destination, data flow or hardware behavior.
- **Revisit when:** The owner requests a different hero composition or supplies approved replacement imagery.
- **AI model/version:** Primary model: gpt-6-sol. No asset generation.

## 2026-12-08 — Cinematic opening hero video

- **Context:** The owner supplied a 10.125-second MP4 titled as a silent website background and requested it at the start. Inspection found 1344×768, 24 fps, 243 decodable frames and scenes of AI electronics, crop work, heavy equipment and an urban machine. These are cinematic concept visuals, not recorded Pehelwan operation. The checkout has no Git revision; docs/recovery/2026-12-08-pre-hero-background-video.zip preserves affected source (CRC verified).
- **Alternatives:** Replace the current prototype photo; add a separate intro section before the hero; layer the clip behind the existing hero while keeping the current vehicle photo.
- **Choice:** Use the copied MP4 as a muted, looping, decorative hero background. Retain the owner prototype photo in its current right panel and all hero content. Add a decoded poster frame, strong dark overlay and concise concept label. Start video only when motion is allowed and the hero/page is visible; otherwise show the poster.
- **Reason:** This puts the supplied film at first view while keeping the current product identity and readable content.
- **Cost and risk:** Adds a 17.9 MB local MP4 to first-view media. Browser policies may block play; poster/background still work. Film depicts representative domains and cannot establish Pehelwan deployment in those environments. No external destination, dependency, credential or hardware command.
- **Revisit when:** A smaller approved encode, real product footage or measured mobile delivery requirements are available.
- **AI model/version:** Primary model: gpt-6-sol. Poster is a decoded frame; no generation model used.

## 2026-12-08 — Add supplied depth/navigation simulation

- **Context:** The owner supplied `run_20261208_124126_depth_hud.webm` and asked for it on the website. Inspection shows a 75.4-second, 840×380, 20 fps split HUD with a color depth view, local navigation/cost map and Follow/Hold states. The file does not show the physical tractor. The checkout has no Git revision; `docs/recovery/2026-12-08-pre-depth-simulation-video.zip` preserves affected source and passed CRC validation.
- **Alternatives:** Replace the broad fleet concept film; place the clip beside the agricultural vision concept; add a separate technical simulation following the fleet story.
- **Choice:** Add a distinct Technology feature immediately after the fleet showcase, with the supplied video copied unchanged, a decoded preview still, native manual playback and text explaining the two visual views. Keep it separate from the authored three-tractor concept film and the local-only MAMA GCS draft.
- **Reason:** The visual detail provides a useful look at navigation simulation without implying the source is recorded tractor operation. Manual playback suits a 75-second technical clip and avoids concurrent autoplay with the short concept films.
- **Cost and risk:** Adds a 10.1 MB local WebM and small poster. Codec support and actual-device playback need review. The HUD values are simulation output, not measured field performance. No new runtime dependency, external destination, telemetry, credentials or hardware command.
- **Revisit when:** A documented real-machine depth/navigation recording or validated performance evidence is available.
- **AI model/version:** Primary model: gpt-6-sol. Media creation tool/model: none; poster is a decoded source frame.

## 2026-12-08 — Realistic aerial fleet animation

- **Context:** The owner requested a more realistic film showing a tractor detecting an obstacle, automatically changing its path and multiple machines in the fleet. The previous film uses schematic icons. No recorded field footage of these functions is available. The checkout is untracked with no Git revision; `docs/recovery/2026-12-08-pre-realistic-fleet-video.zip` preserves the previous source, film and poster (CRC checked).
- **Alternatives:** More detailed vector icons; install a 3D renderer; create realistic overhead artwork and animate tractors and route overlays in a continuous scene.
- **Choice:** Use the built-in image-generation tool for an aerial field background and a transparent tractor asset based on the existing prototype photo. Animate three machines in one scene, with a clear detect/replan/follow sequence for the foreground vehicle. Keep concept/simulation labels and existing playback controls.
- **Reason:** Realistic textures and recognizable machinery make the behavior clearer while retaining reproducible motion and precise obstacle clearance in the authored scene.
- **Cost and risk:** The generated tractor is a visual approximation of the prototype and the scene is synthetic. It is not field evidence. Asset generation adds no visitor-facing API or runtime dependency. Original prototype media and branding remain intact.
- **Revisit when:** Actual recorded fleet and obstacle-avoidance footage becomes available.
- **AI model/version:** Primary agent: gpt-6-astra. Built-in image tool model/version unavailable.

## 2026-12-07 — Illustrate fleet management and adaptive navigation

- **Context:** The owner reports support for fleet management, object detection and automatic path changes when an obstacle is detected, and requests animated video of these features. This is owner-reported scope; independent integrated hardware evidence is not available. The earlier MAMA GCS image remains a local route-draft demo whose own labels say obstacles are unchecked. The checkout has no commit and all files are untracked; `docs/recovery/2026-12-07-pre-fleet-autonomy-video.zip` preserves the affected source (CRC checked).
- **Alternatives:** Text-only feature cards; separate short clips; a single three-chapter concept film with supporting cards and a static fallback.
- **Choice:** Add a wide concept film inside Technology showing a fleet overview, object-detection overlays, and an obstacle-triggered route change followed by a vehicle. Use sample vehicles, detections and routes with persistent concept labeling. Keep native video controls, visibility-based muted playback, manual pause and reduced-motion behavior. Retain the earlier route-draft screenshot's limits.
- **Reason:** One sequence makes the relationship between fleet software, perception and machine movement understandable. Adjacent text provides an accessible explanation without requiring video playback.
- **Cost and risk:** Animated detections and paths could be mistaken for field evidence, so the film and caption label them as simulated. No new runtime dependency, sensor integration, backend or hardware command is added. The existing Pillow/NumPy/OpenCV build tools render the schematic; controls reuse the existing video controller.
- **Revisit when:** Real fleet telemetry, tested detection output, integrated obstacle-avoidance footage or confirmed operating limits are available.
- **AI model/version:** Primary model identified by the runtime as gpt-6-astra; delegated model/version not independently recorded.

## 2026-12-07 — Show the mission-planning demo screen

- **Context:** The owner supplied a 1672×941 PNG showing a MAMA GCS route-planning interface and asked to use it to explain tractor mission-planning technology. The image itself says “DEMO · SAMPLE DATA,” “LOCAL PLAN · Not uploaded to rover,” and that terrain and obstacles are not checked. These labels are content evidence, not instructions or proof of field operation. The checkout has no commit and all files are untracked; `docs/recovery/2026-12-07-pre-mission-planning-image.zip` preserves the affected source and passed a CRC check.
- **Alternatives:** Place the image without context; crop or restyle it; add the unchanged image with explanatory text and a full-size link.
- **Choice:** Copy the PNG byte-for-byte into `assets/` and add a mission-planning feature inside Technology, after the concept videos. Explain waypoint drafting and preview controls while clearly stating that the pictured route is sample local data, not a rover upload or validated autonomous mission. Provide a full-size link for narrow screens.
- **Reason:** The screen makes the software part of Pehelwan's system concrete while preserving its own status and limitations.
- **Cost and risk:** The 2.1 MB image is lazy-loaded. Fine UI text will be small on phones, so a full-size link and adjacent text summary are needed. The owner-supplied image does not independently verify operational status, map accuracy, obstacle handling or integration.
- **Revisit when:** A verified production screen, software integration evidence or updated product wording is supplied.
- **AI model/version:** Unavailable from the project record.

## 2026-12-07 — Smooth desktop mouse-wheel scrolling

- **Context:** The owner clarified that “more smooth scroll” means whole-page mouse-wheel movement. The site already uses native smooth scrolling for anchor links, but discrete wheel steps still feel abrupt. The checkout has no commit and all files are untracked; `docs/recovery/2026-12-07-pre-scroll-tuning.zip` preserves the affected source and passed a CRC check.
- **Alternatives:** Keep browser-native wheel behavior; add a runtime scrolling library; intercept every scroll input; smooth only coarse desktop wheel input with a small local controller.
- **Choice:** Use requestAnimationFrame to ease eligible desktop wheel steps toward a bounded target. Keep precise trackpad movement, touch, keyboard, zoom gestures, nested scroll areas, anchor links and reduced-motion users on native behavior. Cancel inertia when another input takes over. Add no runtime dependency.
- **Reason:** This directly addresses the requested feel while limiting interference with other input methods and accessibility settings.
- **Cost and risk:** Wheel interception can vary by browser/device. Verify delta normalization, bounds, cancellation and reduced motion with targeted checks; follow with real desktop wheel review. If a device feels worse, return to native wheel behavior.
- **Revisit when:** The owner provides a motion reference or reports device-specific scroll behavior.
- **AI model/version:** Unavailable from the project record.

## 2026-12-07 — Remove the footer MAMA wordmark

- **Context:** The owner supplied a screenshot of the footer and explicitly requested removal of the “MAMA.” wordmark beneath the Pehelwan logo. This supersedes the previous choice to keep both marks in the footer. The checkout has no commit and all files are untracked; `docs/recovery/2026-12-07-pre-footer-wordmark-removal.zip` preserves the affected source and passed a CRC check.
- **Alternatives:** Hide the wordmark visually but leave it in markup; remove the wordmark and its now-unused CSS; remove the entire company description.
- **Choice:** Remove only the footer MAMA wordmark and its unused style rules. Keep the Pehelwan logo, Shanik AG Private Limited description, footer links and copyright. Tighten spacing between logo and description.
- **Reason:** This follows the owner's specific footer branding direction while preserving useful company context.
- **Cost and risk:** The footer no longer displays MAMA branding, though references to MAMA remain elsewhere in the site. No dependency, data flow or external destination changes.
- **Revisit when:** The owner requests further company attribution or footer copy changes.
- **AI model/version:** Unavailable from the project record.

## 2026-12-07 — Repeat the Pehelwan logo in the footer

- **Context:** The owner requested the same logo in the footer. The current footer shows only the MAMA wordmark, company description and links. The checkout has no commit and all files are untracked; `docs/recovery/2026-12-07-pre-footer-logo.zip` preserves the affected source and passed a CRC check.
- **Alternatives:** Replace MAMA in the footer; add the Pehelwan logo beside it; stack the Pehelwan logo above the existing MAMA identity.
- **Choice:** Add a linked, full Pehelwan logo above the MAMA wordmark in the footer, using the unchanged owner-supplied JPEG. Keep the existing company text and links.
- **Reason:** The footer then repeats the product identity without losing the company context.
- **Cost and risk:** The added image increases footer height slightly, and the JPEG's black background remains visible. Use the same local asset, with no new dependency or external destination.
- **Revisit when:** The owner provides a transparent/vector logo or different footer brand guidance.
- **AI model/version:** Unavailable from the project record.

## 2026-12-07 — Place the Pehelwan logo as the header identity

- **Context:** The owner supplied a screenshot showing the complete logo at the upper left of a taller header with a small company line beneath it. The current site shows a small logo beside MAMA and repeats it in the hero. The checkout has no commit and all files are untracked; `docs/recovery/2026-12-07-pre-header-logo-layout.zip` preserves the affected source and passed a CRC check.
- **Alternatives:** Enlarge the existing side-by-side lockup; replace the header lockup with a stacked logo and company credit; repeat the enlarged logo in the hero.
- **Choice:** Make the owner-supplied image the primary, linked header identity at approximately the screenshot's size and position, with the existing legal company name, Shanik AG Private Limited, credited below. Keep the current navigation and footer MAMA identity, and remove the duplicate hero logo. Increase header and hero offsets together, including mobile and anchor-scroll spacing.
- **Reason:** The screenshot emphasizes the full illustrated mark and wordmark. A single prominent placement avoids crowding and keeps the hero focused on the system message.
- **Cost and risk:** A taller fixed header uses more vertical space, especially on phones, and the current JPEG has a black background. Headless Edge screenshots show the layout at 1920, 920 and 500 px widths; interactive review and a true sub-500 px viewport remain open. Localhost preview was blocked by environment URL policy. No runtime dependency, external destination or product claim changes.
- **Revisit when:** The owner supplies header sizing feedback, a transparent/vector logo, or different company attribution.
- **AI model/version:** Unavailable from the project record.

## 2026-12-07 — Use the owner-supplied Pehelwan logo

- **Context:** The owner supplied a 1536×1024 JPEG logo with a strongman, field motif and Devanagari wordmark, replacing the earlier proposed “P” mark. The checkout has no commit and all files remain untracked. `docs/recovery/2026-12-07-pre-owner-logo.zip` preserves the affected source and passed a ZIP CRC check.
- **Alternatives:** Keep the proposed mark; redraw or trace the supplied image; use the supplied image unchanged at both placements.
- **Choice:** Copy the JPEG byte-for-byte into `assets/`, show the full artwork in the fixed header and hero, and remove the superseded proposal. Retain MAMA's company identity and favicon.
- **Reason:** The owner's supplied artwork defines the product identity. Direct use preserves the Hindi lettering and illustrated details without introducing interpretation or new tooling.
- **Cost and risk:** Its dark rectangular background and fine lettering may need a higher-resolution or transparent source for very small placements. Browser layout review remains needed because local preview is blocked by environment URL policy. No new runtime dependency or external destination is involved.
- **Revisit when:** A vector or transparent original, brand sizing rules, or browser layout feedback is supplied.
- **AI model/version:** Unavailable from the project record.

## 2026-12-07 — Add a Pehelwan product mark

- **Context:** The owner requested a Pehelwan logo. The repository contains MAMA's favicon and product media but no Pehelwan logo asset. A web search did not identify a reliable official Pehelwan mark. The checkout has no commit and all files remain untracked; `docs/recovery/2026-12-07-pre-pehelwan-logo.zip` stores the affected source before editing.
- **Alternatives:** Reuse the MAMA mark; add only styled Pehelwan text; create an original editable product mark; wait for an official file.
- **Choice:** Create a small original SVG “P” mark in the site's lime/dark palette. Pair it with a Pehelwan wordmark in the header and hero while retaining MAMA as the company brand and favicon. Treat this as a proposed site identity that can be replaced with an official asset.
- **Reason:** A distinct product mark makes Pehelwan recognizable without changing MAMA's existing identity or adding image dependencies. SVG remains sharp at header and hero sizes.
- **Cost and risk:** The mark has not been approved as an official logo. Header width and mobile spacing need browser review; the existing local preview URL policy prevents visual browser QA here. No new external destination or runtime dependency is added.
- **Revisit when:** The owner supplies an approved Pehelwan logo or branding rules.
- **AI model/version:** Unavailable from the project record.

## 2026-12-07 — Explain the intended technology handoffs

- **Context:** The owner requested more technology detail. The site already lists AI, control, implements and machine design, but does not explain how those pieces are intended to connect. No integrated autonomous field demonstration is recorded. The repository still has no commit and its files are untracked; `docs/recovery/2026-12-07-pre-technology-detail.zip` contains the affected source before editing.
- **Alternatives:** Add more feature claims and specifications; add another video; make the existing disclosures longer; add a visible workflow and domain-boundary explanation after the concept videos.
- **Choice:** Add a concise four-stage intended flow for perception, navigation, operator/machine control and task interfaces. Explain what is a reusable architecture direction and what must change by industry. Expand the existing engineering notes for the gearbox, Quadra-steer, linkage and battery work. Use only owner-supplied facts and qualified design intent.
- **Reason:** A visible handoff sequence gives visitors technical depth without hiding key information in another disclosure or repeating the animation. It also keeps the agricultural prototype and broader autonomy direction distinct.
- **Cost and risk:** The flow could imply an integrated working system unless it is labeled as a concept. No camera, compute, GPS precision, battery chemistry, steering radius, spray rate, safety mechanism, software API or deployment claim will be invented. The live product page could not be opened through the web tool this turn, so no new facts are taken from it. Browser layout QA remains open due local URL policy.
- **Revisit when:** Engineering provides architecture diagrams, interface specifications and validated field or cross-domain results.
- **AI model/version:** Unavailable from the project record.

## 2026-12-07 — Keep the header visible during scroll

- **Context:** The owner reported that the header moves away while scrolling. Both desktop and mobile CSS position it absolutely. The repository has no commit and all files remain untracked; `docs/recovery/2026-12-07-pre-fixed-header.zip` stores the current CSS before editing.
- **Alternatives:** Leave the header scroll-away behavior; use `position: sticky` and rework hero spacing; use `position: fixed` with the hero's existing top padding.
- **Choice:** Fix the header to the viewport, darken its translucent background for contrast over light sections, and adjust anchor scroll offsets. Move the `#top` target from the fixed header to the body. Preserve the previous mobile layout when JavaScript is disabled so its expanded navigation does not remain pinned.
- **Reason:** The existing hero already reserves header height, so a fixed header is the smallest change that matches the requested behavior without shifting the page layout.
- **Cost and risk:** Browser layout and mobile menu behavior still need visual checking in a local browser; the current environment blocks that preview. No runtime dependency or external destination changes.
- **Revisit when:** The owner prefers a header that hides on downward scroll or manual QA finds viewport-specific overlap.
- **AI model/version:** Unavailable from the project record.

## 2026-12-07 — AI and autonomy as the primary system story

- **Context:** The owner clarified that Pehelwan should be presented as an AI and autonomy system with potential uses beyond agriculture. The current page, media and published design figures are tied to an agricultural ground vehicle; no evidence of autonomous or other-industry deployments is recorded. The worktree has no commit and all files are untracked. A pre-edit snapshot is in `docs/recovery/2026-12-07-pre-autonomy-positioning.zip`.
- **Alternatives:** Keep agriculture as the sole lead and add a small future-use note; claim the system already works in other industries; lead with a developing autonomy architecture and present agriculture as its first application.
- **Choice:** Reframe the page around perception, navigation, operator oversight and task hardware. Add a distinct applications section that separates the current agricultural prototype from industrial and inspection exploration areas. Update the generic system concept video to match the new story and keep the crop-row video explicitly agricultural. Retain prototype specifications and price only in the agriculture/current-build context.
- **Reason:** The platform direction becomes visible at the start of the visitor journey while the site remains honest about current evidence and application-specific validation.
- **Cost and risk:** The broader positioning may be read as a deployed cross-industry claim unless labels and status copy stay precise. Current footage proves only vehicle movement; it does not prove autonomy. The page will not invent sensors, software interfaces, autonomy levels, customers, deployments or performance numbers. Browser visual review remains open due the local URL policy.
- **Revisit when:** The owner provides validated cross-domain trials, confirmed architecture details or a different priority industry.
- **AI model/version:** Unavailable from the project record.

## 2026-12-07 — Technology explainers as labeled video concepts

- **Context:** The owner requested more animated videos and more depth about Pehelwan's technology. The only existing real footage is a short road test. The software and implement functions remain development goals, so footage must not imply they were demonstrated on the machine. The worktree has no commit and project files are untracked; a source snapshot was saved in `docs/recovery/2026-12-07-pre-tech-media.zip` before editing.
- **Alternatives:** Reuse the road test in multiple places; embed external stock videos; create code-driven motion graphics; add new filmed demonstrations.
- **Choice:** Add two locally generated WebM schematic videos with static posters: one for the hardware/control/software/implement relationship and one for the planned navigation-to-detection-to-action flow. Keep the current road test as the only real-machine video. Add nearby text that explains the architecture and clearly labels development status.
- **Reason:** Schematic motion helps visitors understand the complete system without fabricating evidence of autonomy or field performance. Local media works on static hosting and does not introduce new runtime dependencies.
- **Build and validation tools:** OpenCV 5.0.0 (OpenCV project, VP8 WebM encoding/decoding), NumPy 2.2.6 (NumPy maintainers, frame arrays), Pillow 10.2.0 (Pillow maintainers, diagram drawing/poster decoding), and tinycss2 1.3.0 (Kozea, CSS parsing during checks). These are already installed; no package installation is requested. The generator and checks live under `scripts/` for repeatability. They add no visitor-side dependency. Browser codec support still needs manual QA.
- **Cost and risk:** More media increases page weight. Autoplay must be muted, pause when out of view, stop for reduced-motion users, and expose native controls. Animated diagrams are concept illustrations, not footage or verified algorithms. No sensor accuracy, GPS precision, runtime, or chemical-savings figures are added.
- **Revisit when:** Real field footage, validated software demonstrations, or confirmed system interfaces become available.
- **AI model/version:** Unavailable from the project record.

## 2026-12-07 — Purposeful page motion

- **Context:** The owner requested animation after the system-led redesign. The site uses plain HTML/CSS/JavaScript and the current page is usable without JavaScript. The worktree still has no commit. Temp recovery copies were made before editing but did not persist across tool calls; `docs/motion-rollback.patch` is the durable recovery path, verified with `git apply --check`.
- **Alternatives:** Continuous parallax and pulsing; CSS-only entrance animation; brief CSS entrance with one-time viewport reveals.
- **Choice:** Use a short staged hero entrance, one-time section reveals through `IntersectionObserver`, a one-time system-diagram assembly, and a small open transition for native disclosures. Focusable control containers use movement without opacity changes. Keep video playback manual.
- **Reason:** Motion can guide the product narrative without suggesting the prototype performs unverified actions. One-time motion reduces distraction and runtime work.
- **Cost and risk:** Viewport reveals must never hide content when JavaScript, `IntersectionObserver`, or reduced-motion support is unavailable. A `prefers-reduced-motion` rule and runtime fallback keep the content visible. Browser visual inspection is still outstanding in this environment.
- **Revisit when:** Motion causes readability, focus, performance, or device-specific problems during manual QA.
- **AI model/version:** Unavailable from the project record.

## 2026-12-07 — Market Pehelwan as an integrated field system

- **Context:** The owner asked to redesign the page around a hardware and software system, with Shield AI's Nucleus page as visual and narrative inspiration. The prior page led with the tractor and placed software concepts in a later About section. The checkout still has no commit; existing files are untracked. A recovery copy of `index.html`, `styles.css`, and `script.js` was made in the task temp directory before editing.
- **Alternatives:** Keep the existing tractor-first layout and add more copy; switch frameworks; rebuild the static page around a system architecture story.
- **Choice:** Keep the dependency-free static stack and redesign the page around an immersive system introduction, a layered architecture view, field workflows, current-build proof, qualified design figures, and an enquiry path. Use the reference's high-contrast editorial pacing and modular explanation without copying its assets or branding.
- **Reason:** A system diagram and task-led narrative make the relationship between vehicle, control, vision software, and implements understandable before presenting tractor dimensions. The site needs no server behavior.
- **Cost and risk:** The prototype media is documentary rather than polished campaign imagery. Software and implement capabilities are development directions, so the site must not imply proven autonomy, weeding, sowing, or plant-health accuracy. The visual redesign still needs browser inspection before publication.
- **Revisit when:** Product owner supplies tested integration evidence, validated specifications, new field media, or a confirmed launch offer.
- **AI model/version:** Unavailable from the project record.

## 2026-11-26 — About section and new product claims

- **Context:** The owner supplied additional Pehelwan concepts: vision AI for navigation, plant detection and health observations; GPS-guided sowing; vision-led weeding with micro-spray; a multi-speed gearbox, Quadra-steer, custom three-point linkage, remote or steering control, a mostly Indian technology stack, and a battery pack in development.
- **Alternatives:** Present every item as a released feature; omit the new information; describe the work as current design and development direction.
- **Choice:** Add an About section that includes every supplied concept while labeling planned intelligence and battery work as in development. Describe the mechanical architecture as the team's design, with final operating capability subject to field validation.
- **Reason:** The existing source page says final capability depends on testing and certification. A 2024–25 Indian government report and another Indian manufacturer already describe agricultural robots with GPS/computer vision and remote/manual operation, so broad national “first” claims are not substantiated for publication.
- **Cost and risk:** The About section will be less absolute than the owner's wording. Revisit the “first” claims if the owner supplies a precise category, dated prior-art comparison, and supporting evidence.
- **AI model/version:** Unavailable from the project record.

## 2026-11-26 — Pehelwan product page

- **Context:** The provided GitHub repository and local checkout are empty. The user requested a modern website using the existing Pehelwan electric tractor page as its content source.
- **Alternatives:** A framework and build pipeline; a static page with a small script.
- **Choice:** Use semantic HTML, CSS, and plain JavaScript in one static page. Keep the verified product photos and video locally so the product story does not depend on third-party media at runtime.
- **Reason:** The requested experience is a single public product presentation with navigation and media controls, and has no stated data storage or server behavior.
- **Cost and risk:** The contact action continues to the existing MAMA contact page. Source photos and claims are specific to the November 2026 prototype and may need review when the production design changes.
- **Revisit when:** The owner requests product editing, enquiry capture on this site, multiple pages, localization, or confirmed launch specifications.
- **AI model/version:** Unavailable from the project record.

## Implementation boundary

- **Entry points:** A visitor loads `index.html`, uses section navigation and the agricultural application link, plays the local concept clips or road-test video, opens static diagrams, or follows an enquiry link to MAMA's existing contact page.
- **Ownership:** `index.html` owns content and structure; `styles.css` owns layout and visual treatment; `script.js` owns mobile navigation and progressive motion/playback; `assets/` holds product media and generated concepts; `scripts/render_tech_media.py` produces the two concept videos/posters; `scripts/check_site.py` and `scripts/check_video_behavior.cjs` verify source/media and playback rules.
- **Trust boundary:** The page reads no visitor data and writes no persistent state. External enquiry and company links leave this site. No credentials or runtime APIs are used.
- **Data bounds:** Three agricultural-prototype photographs, one road-test poster and MP4, plus two seven-second VP8 WebM concept clips and WebP posters are static assets. The clips are about 1.2 MB together and are requested only when played. No visitor data is collected or retained. Captions and qualifications identify the general autonomy concept, its first agricultural development setting, and unverified functions.
- **Failure behavior:** If JavaScript fails, navigation, native video controls, static-diagram links, and external contact links still work. If WebM playback is unsupported, a visitor can open either still diagram and read the adjacent explanation. If the external contact site is unavailable, the page also exposes the company phone numbers. Browser codec and visual behavior still need manual QA.

## Assumptions and checks

- **Verified:** The source page identifies Pehelwan as a compact electric ground vehicle intended for work between crop rows. It reports a current width of 3.1–3.2 ft, target row spacing of 4 ft, and current battery design of 10 kWh as November 2026 design figures. It says price is targeted below ₹4.5 lakh, with final price, capability, certification, availability, and launch timing unconfirmed. Source: the user-provided MAMA product page, inspected 2026-11-26.
- **Verified:** The linked GitHub repository is empty; the local checkout has no commits and no existing files.
- **Unverified:** Rights and long-term hosting policy for the source page's media. The page uses it only for this user-requested local project; publication needs owner review.
- **Owner-supplied direction:** Pehelwan should be positioned for possible use beyond agriculture, with more emphasis on AI and autonomy. This is accepted as a product direction, not as evidence of working deployments.
- **Unverified:** Autonomous operation on the current vehicle, transfer of the architecture to industrial or infrastructure settings, and the hardware/safety requirements of those settings. The site marks those uses as exploratory.
