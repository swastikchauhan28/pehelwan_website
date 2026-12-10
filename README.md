# Pehelwan AI and autonomy website

A responsive, static website for MAMA Agricultural Robotics' developing Pehelwan AI and autonomy system. It presents perception, navigation, operator control and task hardware as a connected architecture. The current agricultural ground vehicle is the first development platform; defence support, municipal services, industrial sites and infrastructure inspection are presented as potential applications. Current-build media and baseline vehicle figures came from the [MAMA electric tractor page](https://www.mamaapp.live/electric-tractor); system concepts were supplied by the owner. The story takes inspiration from [Shield AI's Nucleus page](https://shield.ai/aechelon/nucleus/) and the spacious platform-led pacing of [Pixxel](https://www.pixxel.space/) without using either site's assets or branding.

## Stack

Semantic HTML, CSS, and plain JavaScript. There are no runtime packages, API keys, or site-owned data store. A dependency-free Node packaging step prepares the production files. The System section pairs scroll-driven text with the animated autonomy architecture concept. The cinematic hero background, cross-domain concept film, road-test video, three technology-concept videos, an owner-supplied depth/navigation simulation, a mission-planning demo screen, and product photographs are local assets. The homepage's use-case action goes to an internal discussion section with a written registration form and the company's published phone contacts.

The owner-supplied Pehelwan logo appears in the fixed header and footer, with Shanik AG Private Limited credited under the header logo. The footer uses the Pehelwan logo above the company description. The browser-tab icon uses a self-contained square crop of the same unchanged JPEG at `assets/pehelwan-favicon.svg`; its new filename replaces the cached M icon. A vector or transparent source would improve small-size rendering if one becomes available.

The footer's “About us” link opens a brief About section on the homepage. “Discuss a use case,” “Register system interest” and footer Contact lead to the internal discussion section. The form asks for name, email and use-case details, with organization optional. The owner chose `updates@mamaapp.live` for FormSubmit delivery after the original `info@mamaapp.live` inbox proved inaccessible. The site keeps no copy of submissions, and the two call links remain available if delivery fails. Automated browser checks mock the provider response; after activation, a controlled browser submission succeeded and the owner reported that its email arrived.

The page tells one story in six chapters: the idea, the physical build, the connected system, technology, applications, and the development work ahead. The compact fixed header uses unnumbered labels, highlights the current chapter in either scroll direction and shows overall reading progress. Section labels, transition links, fleet steps and milestone labels also omit decorative number prefixes; internal chapter identifiers still drive navigation. On phones, the current chapter remains visible beside the menu. The technical examples follow mission planning, depth/navigation simulation, then fleet coordination and obstacle response. Vision AI, GPS guidance, mission/fleet tools and electric hardware are explained using the supplied development context.

The System chapter shows Perception & AI, Navigation, Operator control and Task hardware one at a time on the left, advancing and reversing with page scroll. The architecture animation stays alongside on desktop and appears before the text on phones. Its “Concept only” caption and static-diagram link remain. The shared `[data-feature-story]` controller owns independent, in-memory state for each four-panel sequence; it reads authored DOM labels and viewport position, with no persistence or network input. Reduced motion, disabled JavaScript, print and short viewports show the complete readable list. The duplicate architecture article remains removed from Technology; the crop-row vision slide is retained.

Motion includes eased desktop mouse-wheel steps, viewport reveals, scroll-driven feature text and six muted showcase clips. Precise trackpad, touch, keyboard and reduced-motion scrolling remain native. All seven videos loop silently when visible with no playback controls. Reduced-motion viewers see posters. Content remains readable without JavaScript; browser autoplay policy can still prevent playback.

Engineering uses one sticky feature card at a time. Native scrolling advances Geometry, Drivetrain, Interface and Power; scrolling upward returns to earlier features. Previous/Next controls reach the same positions. The rover image stays beside the card on desktop; phones scroll past the image and intro before the card sequence. Reduced motion, JavaScript-off, print and viewports too short for the card retain the complete readable list.

The opening hero uses the owner's unchanged 10.125-second MP4 as a silent, looping visual background. It plays while the hero is visible and motion is permitted; reduced-motion users and browsers that block playback see a decoded poster frame. The hero uses the film across its full width without a separate tractor photo panel. Its former background-film label has been removed at the owner's request. The new owner-supplied shaded-yard rover image is used for the social preview.

Directly below the hero, the owner-supplied 10.125-second Hailuo film covers the full section, with the broader-ambition text overlaid on the right. On phones the copy sits lower over the same scene. Directional dark gradients protect readability, and the section can grow to fit text on short screens. The existing autoplay/visibility behavior remains; reduced motion shows the matching full-cover poster. The source MP4 remains unchanged at `assets/defence-logistics-cinematic-concept.mp4` (18,107,088 bytes). The Defence logistics / Exploration caption remains; the AI-generated label and adjacent explanatory note were removed at the owner's request. Asset provenance is retained in the content notes below.

The road demo uses equal video and text columns on desktop and stacks on phones. The owner-supplied `assets/pehelwan-rover-yard.png` (1212×1298, 4,159,762 bytes) is the only standalone rover photograph displayed, in Engineering; the previous duplicate gallery is removed. Older photo files are retained locally for recovery, while video posters remain matched to their footage. A shared responsive type scale gives section headings, feature headings, cards, paragraphs and labels consistent sizes, weights and line spacing.

Applications uses four image cards in a vertical sequence at every width: Defence, Municipal services, Industrial sites and Infrastructure inspection. Decorative local backgrounds load lazily beneath dark text overlays: the owner's defence-concept poster and three generated environment illustrations. These are application concepts, not deployment evidence. Asset provenance and prompts are recorded in [docs/APPLICATION-IMAGE-ASSETS.md](docs/APPLICATION-IMAGE-ASSETS.md).

The agricultural field-work cards use three original inline SVG illustrations: a mapped sowing route between crop rows, plant observation with a scanning line, and a nozzle targeting a weed between crops. Their local CSS animations pause offscreen and in hidden tabs; reduced-motion and JavaScript-off views keep static diagrams. Three desktop columns become scene-and-text rows on tablets and stacked cards on phones. The diagrams show concepts, without measured detection data or field-performance claims.

## Run locally

The editable redesign lives at the repository root. The earlier bilingual pages in `public/` and their `scripts/build.mjs` generator are preserved. That older generator does not build the redesigned homepage. Prior repository README, handover and decision records are in `docs/legacy/`.

Recovery ZIPs, review screenshots/diffs and generated review JSON files remain local and are ignored by Git. Historical record references to those files describe evidence in the original working folder, not files included in a fresh clone. The checking scripts can regenerate browser review evidence.

From the project directory:

```powershell
python -m http.server 8000
```

Open `http://localhost:8000/`.

For the production package, run `node scripts/build-release.mjs` and `node scripts/check-release.mjs`, then preview with `python -m http.server 8000 --bind 127.0.0.1 --directory dist`. Packaging copies legacy public routes into ignored `dist/`, overlays the new homepage/CSS/JS and copies its referenced assets under `redesign-assets/`. The separate asset namespace avoids legacy filename collisions. Only `dist/` is public; source scripts, records and recovery files are excluded.

`vercel.json` runs packaging and release checks and serves `dist/`. The existing Vercel Git integration publishes main to `https://pehelwan.live/` and `https://pehelwanwebsite.vercel.app/`; branch pushes create previews. Do not use the older generator alone as the deployment command. Existing deeper English/Marathi routes stay accessible. There is no DNS change in this release. See the current release record before any future production update or rollback.

The concept WebM files and WebP posters are already included. To regenerate them, run `python scripts/render_tech_media.py` for the original two clips and `python scripts/render_fleet_media.py` for the fleet/autonomy film, with OpenCV, NumPy, and Pillow installed. The fleet renderer reads the preserved `assets/fleet-field-aerial.png`, retouches its old crate area, composites `assets/fleet-tree-overhead.png`, and moves the new `assets/pehelwan-overhead-red-green-utility.png` cutout based on the owner's `assets/fleet-utility-vehicle-reference.png`. The former overhead tractor and film remain as unreferenced source assets for recovery. Generation prompts and provenance are recorded in [docs/REALISTIC-FLEET-ASSETS.md](docs/REALISTIC-FLEET-ASSETS.md). These generators are build-time tools; visitors do not need Python or these packages. The videos illustrate feature workflows using sample data, not recorded machine behavior.

The current 69-second depth/navigation simulation was copied unchanged from the owner's supplied replacement WebM. It loops silently when visible without playback controls; its poster is a decoded frame from the same file. The recording shows a depth view and local navigation map with a Follow-state HUD, and is labeled as simulation output rather than field footage. The prior 75-second clip was removed from the live assets after being preserved in a recovery ZIP.

For source checks, run `node --check script.js`, `node scripts/check_scroll_behavior.cjs`, `node scripts/check_video_behavior.cjs`, and `python scripts/check_site.py`. The Python check also uses `tinycss2` to parse the stylesheet and OpenCV/Pillow to decode the generated media.

For an optional Windows Edge browser review, run `python scripts/check_story_browser.py` and `python scripts/check_story_browser.py --small --reduced`. This uses the environment's existing `websocket-client` package, opens a temporary headless Edge profile, checks chapter transitions and mobile navigation, and saves screenshots/results in `docs/`. It adds no website dependency.

Add `--engineering` to either command to check the single-feature sequence in both scroll directions, controls, live motion-preference changes and readable content with JavaScript disabled. Evidence is saved under `docs/review-engineering-single-*`.

Use `--system` to verify all four System text panels in both scroll directions, controls, chapter transitions, responsive animation placement/playback, reduced-motion and JavaScript-off fallback, and the retained crop-row slide. Combine with `--engineering` for the shared-controller regression check, or `--tablet`, `--small`, `--short` and `--reduced` for viewport/motion variants. Evidence is saved under `docs/review-system-story-*`.

Use `--applications` to check the four image cards, background decoding, text bounds and responsive grid. Evidence is saved under `docs/review-applications-media-*`.

Use `--field-visuals` (also with `--tablet`, `--small` or `--small --reduced`) to check the field-work illustrations, responsive fit, visible/paused animation timelines and JavaScript-off fallback. Evidence is saved under `docs/review-field-visuals-*`.

## Content and release notes

- Price, width, row spacing, and battery capacity apply to the agricultural vehicle and are qualified as current or target design figures. Product availability, certification, launch timing, operating time, and final price are unconfirmed in the source material.
- Vision AI, autonomous navigation, plant detection and health data, GPS-guided sowing, targeted weeding, dual control and the custom battery pack are development directions. Cross-domain uses are explorations that would need new hardware, safety and field validation. The website does not claim validated autonomy, other-industry deployments or production availability.
- The owner-supplied MAMA GCS image is labeled demo/sample data and local-only. It illustrates route drafting, not a rover upload, obstacle-checked path or validated autonomous mission. Visitors can open the original PNG at full size from the Technology section.
- Fleet management, object detection and automatic obstacle-triggered path changes are owner-reported system features. The new film illustrates that workflow; no recorded fleet telemetry or integrated obstacle-avoidance field test is supplied. The local-only mission-planning screenshot retains its own stated limits.
- The owner-supplied depth/navigation clip is a simulation recording. Its HUD values and route trace do not establish sensor accuracy, vehicle integration or field performance.
- The owner-supplied hero film is a cinematic visual concept covering electronics, agriculture, heavy equipment and an urban machine. These scenes are not evidence of Pehelwan operation or deployment. Its 17.9 MB size should be reviewed against target network performance before publication.
- The owner-supplied defence-logistics film is an AI-generated illustration of an imagined vehicle. It is not evidence of Pehelwan hardware, autonomy performance or a defence deployment. Its 18.1 MB size adds substantial possible transfer and needs target-device review before publication.
- The real-machine media came from the supplied MAMA page. Two diagram videos and the realistic fleet simulation were composed locally; the latter uses AI-generated artwork based on the prototype photo. The owner should confirm source-media usage rights and current claims before publication.
- No analytics, cookies, or site-owned visitor data storage is included. The written registration form sends visitor-provided contact and use-case details to FormSubmit; see the current privacy note in the Discuss section and the release review in [docs/RELEASE.md](docs/RELEASE.md).
- See [docs/DECISIONS.md](docs/DECISIONS.md) for design and trust boundaries, and [docs/HANDOVER.md](docs/HANDOVER.md) for current status.
