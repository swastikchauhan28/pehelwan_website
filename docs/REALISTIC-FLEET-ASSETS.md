# Realistic fleet artwork

## 2026-12-10 — Red-and-green vehicle and tree revision

The owner supplied `Compact red-green electric farm utility vehicle.png` as the new vehicle design reference. It is an angled studio image, so it is preserved unchanged at [assets/fleet-utility-vehicle-reference.png](../assets/fleet-utility-vehicle-reference.png) (1672×941 RGB, SHA-256 `83f0f544b1e90c53ab6f363ed1ec90804527c7050762f8256d470f692d8cb2eb`) and is **not** pasted into the overhead field. Its original location was `C:/Users/swastik/Downloads/Compact red-green electric farm utility vehicle.png`; the source and project copy hashes matched. The image's exact hardware identity and field performance are not established by this artwork.

The built-in image-generation tool produced two separate transparent cutouts. Tool model/version unavailable; no API key or CLI fallback was used. The selected files were copied unchanged into the project:

- [assets/pehelwan-overhead-red-green-utility.png](../assets/pehelwan-overhead-red-green-utility.png): 1774×887 RGBA, SHA-256 `39529e40dae61acec576af92ac83c36868dde052ac0057f237f6eb71bcb779a1`; generated original `C:/Users/swastik/.codex/generated_images/01a21648-c9c2-7341-b1f0-49226f982db3/exec-8571691d-97cb-49bb-9947-098183f6761e.png`.
- [assets/fleet-tree-overhead.png](../assets/fleet-tree-overhead.png): 1261×1247 RGBA, SHA-256 `e3aa763913d39c40d20621f455aa75a429320cfed359ab25da92d9110487ee62`; generated original `C:/Users/swastik/.codex/generated_images/01a21648-c9c2-7341-b1f0-49226f982db3/exec-ddd26ddf-7688-4309-92a2-df8aabd60796.png`.

Vehicle prompt:

> Use case: product-mockup. Asset type: transparent overhead vehicle sprite for a photoreal aerial fleet animation. Input image: the attached red-and-green compact electric farm utility vehicle is the design reference, not a scene to preserve. Create ONE complete compact vehicle viewed from exactly 90 degrees overhead, orthographic straight-down, with its FRONT FACING RIGHT and cargo rear facing left. Preserve the recognizable design: vivid red angular roof over the front operator station with two small amber beacons, green tubular frame, open silver galvanized cargo hopper occupying the rear half, red lower chassis, four chunky black agricultural tires. Realistic materials and daylight. Keep realistic compact proportions and visible separation between the four wheels. Center the vehicle with transparent padding around every edge. Genuine transparent alpha background; no gray studio floor, no cast ground shadow, no driver, no second vehicle, no text, no logo, no watermark, no crate or tree. Make it visually convincing when scaled down and rotated over a top-down farm field.

Tree prompt:

> Use case: photorealistic-natural. Asset type: isolated obstacle sprite for a straight-down aerial agricultural animation. Create ONE small young tree viewed from exactly 90 degrees overhead, orthographic top-down. Its irregular round leafy green canopy is compact and natural, with subtle sunlit leaf texture and a little trunk visible at the center. Genuine transparent alpha background around the entire tree. No ground, no soil patch, no pot, no wooden box or crate, no cast ground shadow, no labels, no text, no watermark, no second tree. It will be scaled to about 60 pixels wide on a 1280-pixel aerial field, so the silhouette must remain legible.

The renderer keeps the original field PNG, former vehicle PNG and former film unchanged as unreferenced source assets. At render time it blends a bounded patch of clear soil from the same lane over the baked crate, composites the tree at the original obstacle position, and uses the new overhead vehicle for all three illustrated machines. The detour center moves two artwork pixels to clear the new sprite's measured 2D footprint; this is visual geometry, not a physical safety margin. Only the new versioned `pehelwan-fleet-tree-utility-refined-concept` WebM (27,742,401 bytes) and poster (452,602 bytes) are referenced by the site. The film remains a concept with authored route, detections and sample fleet states.

Date: 2026-12-08

Mode: built-in `image_gen.imagegen`; two separate generation calls. Tool model/version unavailable. No CLI fallback or API key was used. These are synthetic illustration assets, not photographs of a tested fleet. The tractor is an approximate overhead interpretation of the supplied prototype design, not a mechanical drawing.

The selected PNGs were copied unchanged into the project, preserving the tractor's alpha channel. The source prototype photo and original generated files remain intact. The video compositor resizes and rotates the artwork at render time; it does not repaint the source files. Only the finished WebM/poster are loaded by the website.

## Aerial field

- Saved project asset: [assets/fleet-field-aerial.png](../assets/fleet-field-aerial.png)
- Original generated file: `C:/Users/swastik/.codex/generated_images/01a21648-c9c2-7341-b1f0-49226f982db3/exec-59c5a90e-fcc8-40da-95e7-f8d56c1b76e1.png`
- Transparent background: `false`
- Dimensions / bytes: 1672×941 RGB / 3,827,736.
- SHA-256: `78bf6899abe3f8afd3920bf992a0e233be53ac71faba04cd33a525d5e63766b2` (matches original generated file).

Prompt:

> Use case: photorealistic-natural. Create one wide 16:9 high-resolution straight-down drone photograph of an Indian agricultural test field for a tractor autonomy animation. The camera looks vertically downward, perfectly orthographic-like, no horizon and no tilted perspective. Natural green crop rows, rich brown soil, realistic wheel tracks, afternoon sunlight. Composition is essential for animation: a broad straight horizontal tan dirt work lane spans left to right through the center at 55 percent of image height, taking about 24 percent of total image height. Around the middle of that lane at 53 percent image width and 55 percent height place exactly one small realistic dark wooden cargo crate as the obstacle, about 5 percent of image width, clearly visible from above. There is ample flat open dirt around it, especially above it up to 35 percent of image height, for a tractor detour. Include two additional parallel horizontal working lanes at 24 percent and 82 percent image height separated by crop strips, where two other animated tractors can move. No vehicles, no people, no labels, no UI, no route lines, no text, no watermark. Detailed soil and crop textures, consistent natural overhead lighting, suitable as a realistic continuous aerial scene, not a diagram.

## Overhead tractor

- Saved project asset: [assets/pehelwan-overhead-tractor.png](../assets/pehelwan-overhead-tractor.png)
- Original generated file: `C:/Users/swastik/.codex/generated_images/01a21648-c9c2-7341-b1f0-49226f982db3/exec-a4842bc3-bf27-4e35-a061-9b26a8992c4b.png`
- Transparent background: `true`
- Dimensions / bytes: 1774×887 RGBA / 1,539,717; alpha range 0–255.
- SHA-256: `3a9e89bf2ca3004761c1f29fed991d30f39cf326979138c729c66d1b20d182a7` (matches original generated file).
- Reference: `assets/pehelwan-prototype.webp` (existing prototype photo, inspected before generation).

Prompt:

> Use case: product-mockup. Reference image is the Pehelwan electric agricultural prototype. Generate one photorealistic clean tractor cutout on a genuinely transparent background for overhead animation. Show the entire same compact open-frame electric tractor, camera looking exactly vertically down from above (no side perspective), with the front facing RIGHT and rear facing LEFT. Preserve recognizable design: grey rectangular exposed steel chassis, four heavy black agricultural tires, rear pair slightly larger, black rectangular battery/control boxes, visible colored cables and compact electric machinery, open unmanned design, no enclosed cab, no driver. Accurately spaced four wheels, believable mechanical geometry, realistic rubber treads, steel texture, soft sunlight from upper left. Vehicle fills the central 80 percent of the canvas, with transparent padding around all edges. No ground, no cast ground shadow, no labels, no text, no logos, no added roof, no tractor hood covering the open chassis. Only one complete tractor. Isolated asset for moving/rotating over an aerial field.

## Boundaries

The generated scene contains one wooden crate. Detection boxes, fleet states and route changes are authored animation, not outputs from a perception system or fleet service. No real telemetry, object-confidence values, location coordinates or hardware commands are used. The scene retains a persistent concept label; actual operating capability requires separate field evidence.
