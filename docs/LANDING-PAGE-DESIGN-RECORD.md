# Landing page design record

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
