# Landing page design record

## 2026-12-10 dark badge brand mark

- **Current owner choice:** Use the supplied dark badge with ivory glyph and thin ring in the header, footer and favicon. It supersedes the previous uncommitted circular PNG.
- **Tokens/layout retained:** Existing typeface, `--night` surface, cream/lime palette, spacing, logo box dimensions and button styles. `object-fit: contain` keeps the full ring visible without changing header height.
- **Rejected:** Cropping/stretching the badge, recoloring the owner asset, or adding an extra decorative treatment. No new font, color or animation.

## 2026-12-10 circular brand mark

- **Approved asset:** The owner's circular ivory Devanagari PNG replaces the older JPEG in the homepage header, footer and tab. It is copied unchanged and contained in the existing boxes; the logo's own transparency supplies the circular edge.
- **Tokens retained:** Existing font, `--night` background, cream/lime palette, header/footer spacing and button styles. No new color, font, gradient, card or animation.
- **Rejected:** Cropping the circle, stretching the image, or changing the header height to fit the square file. The older JPEG remains only as a recovery asset.

## 2026-12-10 machine-to-field story pass

- **Approved direction used:** Long-form first-party story; a real machine before software proof; the existing dark-green canvas, cream copy and lime emphasis. The existing site font remains in use. The main action is still the internal discussion form; the roadmap button now says “Talk to the team.”
- **Tokens retained:** `--night` `#0b120e`, `--cream` `#efefe8`, `--lime` `#d8ef65`, `--hair` borders, the established `--type-*` scale, existing section spacing and lime primary button. New chips and proof legend reuse those tokens; no new font, background color or gradient was introduced.
- **Rejected choices retained:** No generic testimonial/statistic blocks, fabricated deployment media or invented roadmap quarters. The owner explicitly chose to omit quarters for now. The owner later removed the engineering status tags; the Real/Simulated/Concept legend remains to distinguish the media types.
- **Review note:** The supplied owner copy guides headings and phase labels. Four application backgrounds remain in a vertical sequence; the defence film moves after the Later card. Review the visible wording and real-world claims before any release.

## 2026-12-10 written interest form in the Discuss section

- **Scope:** The owner asked for a written registration path after the internal About/Discuss sections were built. Add the form only to Discuss and preserve the short About copy, chapter flow and two call options.
- **Design:** Keep the established `--night` surface, `--cream` text, `--lime` primary action, hairline borders, named body/label/note type sizes and section spacing. Use labels above open underline fields, two columns within the desktop form and one column on phones. Hold the Discuss heading in view beside the longer form on desktop. Avoid a generic card, decorative gradient, new font or invented statistic.
- **Outcome:** Inspected 1600 px and 390 px form and submit captures. The form, result line and call fallback fit without horizontal overflow. The phone form scrolls naturally through fields to the full-width submit button. Provider/retention disclosure is adjacent to Submit. Real inbox receipt and assistive-technology review remain open.

## 2026-12-10 internal About and use-case destinations — before implementation

- **Context:** The owner wants “About us” and “Discuss a use case” to stay on the Pehelwan website instead of opening MAMA. The modern landing page already has a six-chapter story and published phone contacts; the older `/contact/` route is a different design and has no inquiry method. Clean feature-branch base: `0ae57ddeed3d5e925d98fcc9178d993b84fa673f`.
- **Choice:** Add short About and Discuss sections after the development-status chapter. Point the header discussion action, the closing system-interest action, and footer About/Contact links to those internal anchors. The Discuss section will offer the two phone numbers already published in the footer. Use the established night surface, cream text, lime emphasis, section type scale, spacing and button styles.
- **Alternatives and trade-off:** New pages would interrupt the existing scroll story and require additional route/build work. A contact form would need a trustworthy receiver and data-handling design; no email or form endpoint is known. Phone contact keeps this static change small but does not capture a written inquiry on the site. Do not present a call as a completed registration.
- **Scope/verification:** Homepage markup and scoped CSS, plus README and handover/release records. Check every changed link, desktop and phone layout, keyboard access, source and packaged references. No new dependency, visitor storage, external destination, secret or machine command. A normal reviewed revert to the base restores the previous destinations. Model: GPT-6-based Codex; exact version unavailable.

### Outcome

- Added About and Discuss in normal page flow after the development-status chapter. The header, closing CTA and footer routes now remain on Pehelwan; call actions use the two existing numbers. A small location line uses the already published company location and keeps the discussion target visible above the footer at desktop height.
- Reused `--night`, `--cream`, `--lime`, `--hair`, the named section/body/note type scale, existing responsive section spacing, and the lime primary and underlined text-link styles. Added no font, color, gradient, image or generic card. Desktop and 390 px screenshots were inspected; anchor navigation, phone targets and overflow passed. The links remain native keyboard-focusable anchors, but this pass did not run an independent screen-reader or physical keyboard audit.

## 2026-12-10 hero message and actions — before implementation

- **Context:** The owner supplied exact new eyebrow, heading, supporting copy, two CTA labels and a prototype status line. The clean copy-removal branch is at `cf33002`; the separate experimental hero film remains unfinished in another checkout.
- **Choice:** Apply the owner's words to the existing hero only. Link “Watch it work” to the actual road-demo section (`#current-build`) and “See the autonomy stack” to the four-layer System section (`#system`). Use the existing lime primary and outline secondary button styles, 60/60 desktop and 36/40 phone heading scale, 16/24 supporting copy, 12/16 status scale and established spacing. The two CTA request supersedes the earlier single hero-button decision. Keep the existing film, header contact action and story rail.
- **Trade-off and check:** “Watch it work” leads to prototype footage, not a claim of autonomous operation; the visible prototype-stage line sets the current status. Two buttons require a phone-width and keyboard-order check. No new media, external destination, dependency, visitor data or machine command. Run source/package and desktop/phone/reduced-motion hero checks; revert this scoped hero diff if the copy crowds the first screen. Model: GPT-6-based Codex; exact version unavailable.

### Outcome

- The supplied eyebrow, headline, supporting paragraph, two CTA labels and status line now form one opening sequence. The buttons navigate to the existing road demo and four-layer System section. The header contact action remains available.
- Reused the recorded heading, body, caption, spacing, lime and outline button styles. No font, color token, gradient, card or media was added. The 390×600 first screen shows both CTAs and the status line without overflow; desktop and reduced-motion phone captures were inspected.

## 2026-12-09 sequential Applications cards — before implementation

- **Context:** The owner wants the four image-backed Applications cards to appear one after another instead of in the desktop two-column grid. Clean starting revision: `cc78b408ab17cc6d1f19d73195a5655859a4fa69`.
- **Choice:** Stack Defence, Municipal services, Industrial sites and Infrastructure inspection at every viewport width, keeping the existing order, text, images, dark-green surface and design tokens. Change the layout rule and the existing browser layout check; keep the cards in normal page flow.
- **Alternative/trade-off:** A scroll-snapped or sticky one-at-a-time sequence would add motion and obscure normal reading/navigation. Full-width cards are simpler and accessible but may crop the existing background images more; inspect all four at desktop and phone widths before accepting.
- **Scope/verification:** Applications layout, its current browser expectation and affected project records only. Check image subjects, card text, overflow and keyboard-friendly document order; run source/build and targeted desktop/phone browser checks. No new asset, claim, dependency, destination or machine behavior. Revert the small CSS/check/docs diff to return to the clean revision if needed. Model: GPT-6-based Codex; exact version unavailable.

### Outcome of the sequential Applications pass

- The four cards now form one full-width vertical sequence at desktop and phone sizes. Their DOM order, images, copy, overlays and existing spacing tokens are unchanged; the redundant phone column override was removed.
- Fresh source/CSS/media and package checks passed. The existing Edge Applications check passed at 1600px and 390px with image loading, card order, text bounds and no horizontal overflow. Inspected every desktop card and the first/last phone cards under ignored `docs/review-applications-media-*`. Wider desktop crops retain each scene's subject. Real-device and screen-reader review remain open.

## 2026-12-09 uniform dark-green direction — before implementation

- **Context:** The owner now wants the full website to use the same dark green color. This explicitly replaces the alternating night/cream chapter surfaces below. The current clean, live recovery revision is `77f019dc7f2e9a38f0756afd642f98ed43b84773`.
- **Choice:** Use the existing `--night` (`#0b120e`) for every homepage section, inset field card and sticky Engineering stage. Use the existing `--cream` for main text, existing light muted text colors for supporting copy, `--lime` for headings/labels/links/focus, and `--hair` for boundaries. Keep section order, media, real-world content and current CTA destinations. Image and video colors remain source content, not page surfaces.
- **Alternatives/trade-off:** Using `--night-2` on some full sections would retain visible surface switches; recoloring supplied media would distort evidence. One base makes the scroll continuous, so subtle borders and typography must keep chapter boundaries clear. No new token, gradient, dependency, destination, claim or runtime behavior.
- **Scope/verification:** CSS presentation and the existing design/handover/release records only. Inspect desktop and 390px scenes, card/heading/body/CTA contrast, Engineering's scroll panel, reduced motion and overflow. Run source/CSS, browser and packaged-release checks; review the full diff. Recovery is a normal reviewed revert to the live base. Model: GPT-6-based Codex; exact version unavailable.

### Outcome of the uniform dark pass

- All landing-page section surfaces, field cards, the pinned Engineering panel and the root canvas now use `--night`. Removed the hero's decorative fallback gradient and set browser chrome to dark. Videos, diagrams, photographs and the supplied logo retain their own image colors.
- Converted text and controls that previously relied on cream backgrounds to cream/lime on night. Replaced low-contrast dark borders with the existing hairline token. No content, link, asset, layout sequence or runtime behavior changed.
- Inspected desktop and 390px screenshots of Build, Engineering, field work and Applications. Source/CSS/media, desktop/phone/reduced-motion story checks, phone Engineering and Applications checks, JS syntax and packaged release passed. Real-device and screen-reader acceptance remain open.

## 2026-12-09 chapter palette and story rhythm — before implementation

- **Context:** The owner finds too many colors and wants every section to connect as a scroll story. Clean base `10b55eec7b981f0ec95c9788015d854caa4f2068` is the current main/feature revision. The live layout shifts from dark film to pale evidence to dark prototype to another pale build panel; Applications changes surface halfway through; the full lime closing panel overwhelms the preceding chapters.
- **Choice:** Use the approved `--night` and `--cream` surfaces as chapter backgrounds. Keep Idea (hero, domain film, evidence bridge) dark; Build (road demo, Engineering) cream; System and Technology dark; field work and potential Applications cream; What comes next and footer dark. Apply `--lime` only to dark-surface emphasis and primary actions, and `--green` to light-surface emphasis. Preserve image colors and functional video contrast overlays. Align the hero's story rail with the actual order and remove the redundant System-to-Technology handoff inside the same dark chapter. Keep meaningful transitions between chapter families.
- **Alternatives/trade-off:** Harmonizing the existing pale and dark shades alone would leave a surface flip inside both Build and Applications; making every section dark would flatten the physical proof and application chapters. The grouped palette provides clear phase changes, but changing light/dark surfaces requires a contrast and sticky-stage review. No new tokens, decorative gradients, generic cards, media, claims or destinations.
- **Scope and verification:** Change section CSS and the two small narrative hooks only. Review desktop and 390px chapter boundaries, heading/body/link/button contrast, evidence links, feature stories, reduced motion, focus and overflow. Run source/media, browser, build and package checks; review the full diff for unintended content or release changes. Recovery is a normal reviewed revert to the clean base. No new dependency, visitor data, credential handling, external destination or machine behavior. Model: GPT-6-based Codex; exact version unavailable.

### Outcome of this palette pass

- Grouped Idea on night, Build on cream, System/Technology on night, field and other Applications on cream, and the closing section/footer on night. The approved lime and green accents now follow the dark and light surfaces. Media artwork, evidence labels, claims and links remain intact.
- The hero rail now names the chapters in reading order. Removed the repeated System-to-Technology strip while keeping the chapter handoffs that explain a change in subject.
- Inspected desktop, tablet and 390px screenshots across the changed boundaries. Green on cream is about 5.35:1; lime on night is about 14.86:1. Local browser checks covered chapter order, reverse navigation, phone overflow, reduced motion, Engineering/System feature sequences and application text bounds. The site/media, JS syntax and release-package checks passed. Real-device and screen-reader acceptance remain open.

## 2026-12-09 first-party copy direction — before implementation

- **Context:** The owner says the live copy reads like AI-written third-party commentary and asks for shorter, more forceful first-party language, taking inspiration from SpaceX. Base revision `63a5249c76f154fdfc79bb40085b75f5eea4a18c` is clean and live. SpaceX's current homepage leads with short mission statements and lets each product visual carry a specific story; the wording here will be original to Pehelwan.
- **Choice:** Rewrite visible narrative copy in document order, one section at a time. Use “we built” for the electric agricultural prototype, “we are developing” for software and hardware work, and “we plan” or “we are exploring” for unproven functions and other domains. Shorten headings and supporting text, retain factual media labels, owner-supplied design figures and target-price qualifications. Remove the four-item Technology overview if its detail is already represented by System and the specific technology demos.
- **Alternatives and trade-off:** Pronoun replacement alone would leave long generic explanations; a full page redesign would disturb approved layout and media. A concise copy pass keeps the narrative and conversion path while risking awkward empty space in existing layouts. Review desktop and 390px screens after the rewrite.
- **Boundaries:** Preserve the existing page structure, routes, videos, images, brand colors and CTA destinations. Do not convert concept films, a local planning demo or a simulation into evidence of integrated autonomy; do not imply deployed fleets, defence use, measured horsepower/runtime or an available product. Keep descriptive alt text factual rather than promotional. No new dependency, destination, visitor data or machine command. Verify visible word reduction, static references, text bounds, feature navigation, reduced-motion layout and release package. Recovery is a normal reviewed revert to the base revision. Model: GPT-6-based Codex; exact version unavailable.

### Outcome of this copy pass

- Rewrote the hero, domain film, evidence bridge, physical build, Engineering, System, Technology, field work, Applications, next steps, footer and social descriptions in page order. Removed the repeated four-item Technology overview and its unused styles/reveal selector; every specific capability still has a dedicated section.
- Main-page visible text, excluding SVG/video internals, fell from 1,454 to 1,029 whitespace-delimited words. This is a measure of copy length, not a readability or conversion result.
- A claim review tightened the Engineering description, kept the GCS route explicitly sample data, made application cards potential-use fragments, retained the single-prototype claim and kept concept/simulation labels. No test result or field deployment is inferred from the copy.
- Kept the existing font, color, spacing and button decisions below. No new visual tokens, gradients, testimonial claims, statistics or destinations were added.

## 2026-12-09 audit against the supplied landing-page-design skill

Scope: the current Pehelwan landing page. This is a long-form product story for prospective partners exploring an autonomy system. The working primary action is to discuss a use case through the existing contact destination. This is inferred from the current header and page, not a newly measured conversion goal.

1. **Primary action and hierarchy:** The hero has two similar-weight exploration buttons, “Follow the story” and “See the technology,” while “Discuss a use case” sits in the header. The mobile menu hides that contact action. The first screen does not establish one next step.
2. **Typography:** The page uses Aptos/Segoe UI/Arial fallbacks, several arbitrary responsive sizes, very small uppercase navigation and labels, and heavy button weights. The supplied skill calls for one approved typeface and named scale styles. This needs a site-wide type pass after the hero, not several unrelated font changes in this pass.
3. **Mobile spacing:** At 390px, the hero stacks a large heading, two supporting paragraphs, two full-width buttons and a caveat before the story rail. The useful contact action is absent from the hero, and the first screen can be crowded even though the desktop film has ample space.
4. **Section repetition:** The mission bridge, four-layer System sequence, Technology overview and subsequent capability stories reiterate perception, navigation, control and task hardware. That makes the story longer without always adding new evidence at each step. Consolidation belongs to later, one-section reviews.
5. **Real product evidence:** The opening film conveys ambition, but the supplied physical prototype and actual software views appear later. The page would be clearer if a factual build signal appeared next to the opening claim. The defence film and simulations must not be mistaken for deployed machine evidence.

## Working design decisions

- **Layout:** Preserve the approved long-form story and first agricultural testbed. Improve the hero first; do not rebuild the other sections in this pass.
- **Font:** The supplied skill approves Geist, Manrope and Poppins as primary faces. Manrope is the working choice for a later single-font migration. No font is marked owner-approved or introduced in this pass; the existing site font remains a recorded gap.
- **Colors:** Preserve established Pehelwan tokens `--night` (`#0b120e`), `--cream` (`#efefe8`), `--lime` (`#d8ef65`), and `--green` (`#496949`). The supplied skill's grayscale dark palette and gradient headline would erase this established brand direction, so brand colors take precedence. Existing video contrast overlays serve legibility; no decorative gradient is added.
- **Spacing:** New hero spacing uses only the supplied skill's 8, 12, 16, 24, 32, 48 and 64px steps. Main button padding is 8px vertical by 12px horizontal. Hero text width is capped at the skill's 680px.
- **Type and buttons:** New hero rules use the supplied Heading 1 (60/60), Heading 5 (24/32), Body 3 (16/24), Button-md (16/24), and Caption 3 (12/16) styles. At narrow widths the heading steps down to Heading 3 (36/40). Retain the existing lime primary button color. One primary button in the hero links to the existing contact page; the existing story rail remains a text link.
- **Rejected:** Decorative gradients, new generic cards, invented testimonials or statistics, new destinations, and moving sections outside this pass. Preserve the owner-approved “Task-specific autonomy” wording despite the skill's general no-hyphen copy rule.

## Hero change decision, drafted before implementation

Base revision: `50d60cc0df89d1cc24b0871cfb07ea0982f887d1`; clean worktree. Change only hero markup and hero-scoped presentation, plus this record and the handover. Keep the video, headline, software and hardware message, development qualification, existing contact URL and scroll rail. Use a single contact CTA, place it before detailed copy for phone visibility, and add a plain factual prototype signal. A second hero button or a new proof card would compete with the action or invent visual structure. No dependency, data collection, credential, route, external destination or hardware behavior changes. Verify content order, first-screen CTA visibility, 390px overflow, desktop layout, keyboard focus, reduced motion and the production package. Recovery is a normal reviewed revert to the base revision; it was live before this pass but is not claimed to be a fully tested release. Model: GPT-6-based Codex; exact version unavailable.
