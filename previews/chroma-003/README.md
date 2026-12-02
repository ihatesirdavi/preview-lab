# CHROMA-003 / Access Terminal

Standalone, offline public-preview candidate. The public codename is provisional; no private project identities, source mappings, infrastructure, device inventory or credentials are included.

## First vertical slice

Open `docs/chroma-003/index.html` directly. The original terminal-inspired interface has three sequential checks (Observe, Validate, Respond), three visually differentiated responsibilities, feedback, a bounded local transcript and reset. A wrong answer never advances the lesson. The event records are fictional.

This preview demonstrates a learning loop, not a live security lab. There are no real targets, shell commands, network operations, virtual-machine controls or model calls. No external assets or dependencies are required.

## Proposed learning and evaluation architecture

| Lane | Responsibility |
| --- | --- |
| Red | Predefined, inert adversarial scenario events and known-answer challenge fixtures |
| Blue | Read-only evidence review, event classification, defensive reasoning and scoped response selection |
| Green | Scenario manifests, resource and action admission, deterministic replay, containment verification, evidence, scoring and reset |

Start with a browser simulation. Later, a separately approved isolated lab may execute safe defensive inspection and synthetic-event replay in disposable guests. Default-deny guest networking; no bridged host LAN, shared secrets, host mounts, shared clipboard or unrestricted shell. Verify actual containment, guest identity, resource limits, stop and reset before any guest activity. The policy and evidence gate must be outside the learner guests. Guest isolation must be verified, not inferred from the existence of two virtual machines.

A remote inference service is a separate trust boundary. Models should consume scoped observations and return structured classifications, hypotheses or bounded action requests. A deterministic policy broker admits only explicitly registered safe operations on authorized specimens. No model-generated arbitrary commands, autonomous exploitation, external target discovery or persistence. Human review remains necessary for consequential actions. Test denial and stop paths as well as success.

## Curriculum backlog (proposed, not implemented)

1. Fundamentals: bytes, hashes, encodings, executable formats and reproducible evidence.
2. Static inspection: original code, generated binary specimens, known-answer controls, limits of inference.
3. Event review: synthetic logs, correlation, timeline reconstruction, false positives.
4. Defensive response: scoped containment decisions, evidence preservation, recovery and replay.
5. Model evaluation: frozen synthetic fixtures, held-out cases, false-positive/negative measurements, calibration and policy-violation rates.

Keep training, validation and holdout data disjoint; retain source and license provenance. No private datasets or toolchains in this public partition.

## Acceptance

- Source/catalog validation and isolated browser verification (including incorrect answer, gated progression, completion and reset).
- Responsive keyboard-operable interface, visible focus, reduced motion, text status independent of color.
- No external calls or executable inputs; original sample content only.
- Owner visual acceptance, rights review and packaging remain independent gates.

No release tag, deployment or owner approval is implied by a draft branch. Any future runtime integration requires a separate authorized scope and evidence.
