# Realistic fleet artwork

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
