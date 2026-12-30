# Existing Companion Animal Monitoring Systems Comparison

## Purpose

Compare selected products and research tools by input, storage and review workflow. Product features depend on device, subscription and region. The source notes below record the scope of each claim.

| System | Input | Storage and review | Scope and limitations |
| --- | --- | --- | --- |
| Fi [1] | Collar and activity tracking | Fi app shows activity and rest trends | Available behaviour insights depend on device. This is a wearable workflow. |
| Whistle [2] | Historical GPS tracker | Life360 reports that former devices cannot be reactivated | Historical comparison only. |
| PetPace [3] | Collar sensors and GPS | Vendor describes app and browser access for veterinary users | Subscription includes cellular services. Health claims are vendor descriptions. |
| Furbo [4] | Camera video and sound | Vendor offers subscription alerts and cloud recording | Camera placement limits the visible scene. |
| Petcube [5] | Camera video and sound | Care subscription offers cloud clips and alerts | Live streaming is available without Care on the documented model. |
| DeepLabCut [6] | Images or video | Research workflow for labelling, training and pose prediction | Users configure landmarks and evaluate their model. |
| SLEAP [7] | Recorded video | Research tools for pose tracking and proofreading | Users review tracks and manage model setup. |
| Companion Welfare AI | Locally selected video | SQLite records and local video copies after consent | Desktop review and manual events are implemented. The default behaviour classifier returns UNCERTAIN. |

## Project scope

The desktop interface accepts a local clip after consent and allows manual event annotations and report export. The UI supplies the ONNX pose adapter to the service. The adapter currently uses the full frame when no dog crop is supplied. The default service without an injected adapter uses a brightness stub. The behaviour classifier returns UNCERTAIN pending validation. No measured behaviour accuracy or superiority over the products above is established.

## Sources

Accessed 30 December 2026. Product descriptions are vendor statements.

1. [Fi Health Tab](https://support.tryfi.com/hc/en-us/articles/40989427920659-Health-Tab)
2. [Life360 on Whistle](https://www.life360.com/blog/whistle-vs-life360-pet)
3. [PetPace collar](https://petpace.com/product/collar-v3/)
4. [Furbo](https://shopus.furbo.com/)
5. [Petcube Care guide](https://petcube.com/support/cam-360/user-guide/)
6. [DeepLabCut workflow](https://github.com/DeepLabCut/DeepLabCut/blob/main/docs/quick-start/single_animal_quick_guide.md)
7. [SLEAP overview](https://docs.sleap.ai/v1.5.0/overview/)

See [CWA-17 evidence](evidence/CWA-17-comparison-verification.md) for implementation boundaries.
