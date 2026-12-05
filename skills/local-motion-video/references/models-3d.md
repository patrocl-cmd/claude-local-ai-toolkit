# Ready-made 3D models and putting them in a scene

For a personal task you may pick and download suitable ready-made free models within the current request. Prefer GLB/glTF when it suits the chosen renderer and export. Check the specific object and its terms; "free" does not mean any rights. Do not introduce a blanket ban on downloading because of hypothetical future commercial use or sharing of sources, and do not forbid the user from showing devices in a video.

Use a source that is actually available and an ordinary permitted download. Do not bypass access restrictions and do not pass off missing access as a received model. Do not turn selection into registering on your own initiative or installing integrations. Select from the [registry of 3D sources](3d-sources.md); do not invent unknown services, terms and plans.

## Before the scene

1. Check the exact model/variant, the format and the completeness: mesh, UV, textures, materials, rig/animations and external dependencies. Open/render the actual file, not just the page preview.
2. Normalize units and scale, axes, position, orientation, origin/pivot. Check normals, edges, thickness, topology, transparency, roughness/metalness, the color space of textures and compatibility with the renderer. Do not substitute the properties of a plain WebGL material for those of WebGPU/TSL.
3. Check that textures are available after loading, their sizes, paths and the correctness of alpha. Make sure the model does not fall apart at the chosen framing scale. Reduce heavy meshes/textures while keeping the silhouette and the needed details; check the real render speed and the export path.
4. Set up light, environment, exposure, camera, shadows and contact for the chosen material. Plastic, metal and glass must differ in surface behavior. A bright highlight and a general gradient do not fix a wrong shape.
5. For a laptop check the lid and the base separately and the hinge axis. Opening is the relative rotation of the lid around the hinge, not a rotation of the whole body. Check the closed/open states, the screen, the original orientation and the absence of an accidental bottom in the staging.

The needed hiding/reveal, labels and camera are subordinate to one spatial scene. On a close pass keep the hero in focus and at the right scale, and do not cross the near-plane surface. When a model is replaced, re-check orientation, pivot, light, contact and animation.

## Short notes at the end of the result

List the sites/pages and the specific files actually used: author/title, link, format, the stated license or terms with the date checked, the significant attribution and the changes. Rights to code, model, textures, font and music can differ. If the needed scope of use is really restricted, say so precisely and pick a permitted alternative; do not turn an ordinary personal download into a legal barrier. Do not call a right to view/download a right to resell or distribute the asset.
