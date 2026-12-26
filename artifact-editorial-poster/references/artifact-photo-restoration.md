# Artifact Photo Restoration

## Contents

1. Restoration objective
2. Diagnostic card
3. Permitted corrections
4. Protected evidence
5. Material-specific cautions
6. Failure handling

## Restoration Objective

Improve the conditions of observation, not the historical object. Aim for a plausible view under controlled museum lighting while preserving all evidentiary features. Distinguish global corrections, local corrections, and generative reconstruction. Use the least invasive method that solves the problem.

## Diagnostic Card

Record:

- resolution and crop completeness;
- overall exposure and channel clipping;
- shadow readability and noise;
- white balance and mixed display lighting;
- glare, reflections, haze, display glass, and case edges;
- focus, motion blur, compression, and sharpening artifacts;
- perspective and lens distortion;
- background distractions and contact shadows;
- vulnerable evidence: inscription, ornament, joins, losses, repairs, cracks, corrosion, glaze, fibers, tool marks;
- regions that are recoverable, ambiguous, or irrecoverable.

Run `scripts/inspect_image.py IMAGE` for objective image dimensions and clipping estimates. Interpret its output alongside visual inspection.

## Permitted Corrections

- modest global exposure and tone balancing;
- highlight recovery where channel data exists;
- restrained shadow lift without flattening relief;
- neutralization of obvious case-light color cast while respecting the artifact's native color;
- mild noise reduction followed by restrained edge-aware sharpening;
- lens and perspective correction that preserves object proportions;
- local contrast to reveal existing relief, weave, grain, or incision;
- reduction of reflections only where underlying evidence remains supported;
- removal of unrelated, non-overlapping background distractions;
- careful isolation when the whole artifact boundary is visible and unambiguous.

Preserve a natural tonal range. Compare the result with the original at equal scale.

## Protected Evidence

Never add, remove, mirror, complete, regularize, or beautify:

- inscriptions, seals, signatures, marks, and inventory labels;
- ornament, repeated patterns, iconography, and facial features;
- chips, losses, cracks, repairs, fills, joins, corrosion, patina, abrasion, and staining;
- tool marks, casting seams, glaze pooling, craquelure, textile irregularity, and wood grain;
- silhouette, thickness, openings, handles, feet, base, mount, and proportions.

Do not infer what lies behind glare, obstruction, or clipped highlights. If restoration would require invention, keep the area, crop around it, lower its visual priority, or disclose the limitation.

## Material-Specific Cautions

- **Bronze and metal:** preserve corrosion and patina variation; do not turn aged surfaces into polished gold or chrome.
- **Ceramic and glass:** preserve glaze depth, firing variation, translucency, and real reflections; avoid plastic gloss and invented painted motifs.
- **Jade and stone:** preserve inclusions, veins, weathering, and edge softness; avoid luminous fantasy translucency.
- **Textile and paper:** preserve fiber direction, fading, losses, stains, and planar deformation; avoid texture synthesis that invents weave or writing.
- **Wood and lacquer:** preserve grain, lacquer cracks, wear, joins, and restrained sheen; avoid furniture-advertising polish.
- **Sculpture and painted surfaces:** protect facial form and surviving pigment; avoid beauty retouching, anatomical correction, or repainting losses.

## Generative Editing Prompt Requirements

When generative editing is necessary, state:

1. exact permitted correction;
2. exact protected invariants;
3. regions that must remain unchanged;
4. no invented detail, reconstruction, or symmetry;
5. natural museum-documentation color and material;
6. no commercial relighting, cinematic depth, or new background contact geometry.

Use the source as a reference image. Inspect the result against the original before using it in the poster.

## Failure Handling

- **Clipped highlight:** disclose; do not paint detail into it.
- **Motion blur or missed focus:** use the image at a smaller scale or select another view; do not claim recovered fine detail.
- **Reflection over key evidence:** preserve or de-emphasize; request another angle when identity depends on it.
- **Incomplete silhouette:** use an honest crop or embedded photographic frame; do not synthesize the missing side.
- **Severe color uncertainty:** retain a neutral documentary treatment and avoid claims about exact color.
- **Model-altered artifact:** discard the edit and return to the source or conventional adjustments.
