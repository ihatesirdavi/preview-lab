# Preview Lab

“I code sometimes…”

**A small public window into function, design, visual behavior and verification.**

This is an **original standalone visual preview**, not a source mirror or official release of any private project. Public entries use **codenames** until the owner authorizes an external project name and release. No public mapping to private projects, internal CIDs, branches, services, or source locations is provided.

## SIGNAL-001 / Signal Field

The first [source-backed preview](docs/index.html) contains three procedural interpretations of one abstract field: Orbit, Wave, and Signal.

![Real headless Chrome capture of the first public preview](docs/preview-still.png)

The real Chrome capture confirms browser startup; the reproducible native Chrome control smoke also checks mode switching, accessibility selection, Play, immediate Pause/Resume, Stop and reset. Full accessibility auditing and human visual acceptance are separate review gates.

- Pure checked-in HTML, CSS and JavaScript. No runtime dependencies, network calls, analytics, external fonts or private source.
- Playback requires an explicit click, lasts at most **12 seconds**, and is limited to about **30 frames per second**. Pause, Resume and Stop controls work locally. Background tabs pause automatically.
- Reduced-motion settings are respected by showing a static field until the user explicitly requests playback.
- This is a visual interaction prototype, not an application release, hardware benchmark, or statement about any private project.

## DYNAMICS-002 / Three-body study

[Open the original interactive study](docs/dynamics.html). The standalone planar solver models three unit masses with softened Newtonian gravity (G=1), fixed timestep 0.002 and velocity Verlet integration.

![Real headless Chrome capture of DYNAMICS-002](docs/dynamics-still.png)

- **Two deliberately different rendering budgets:** 60 FPS target / up to 2x device pixels for visual quality and 30 FPS target / up to 1x pixels for reduced load. Both use the same deterministic physics step, not different simulations.
- **Bounded runtime:** 12 wall-clock seconds, no autoplay, explicit Replay / Pause / Resume / Reset, and automatic pause when hidden.
- **Native model verification:** eight Node.js tests cover initial symmetry, momentum, pairwise forces, determinism, energy conservation over 3,000 steps, error handling and finite close approaches. The measured relative energy drift for that sample is 0.000139%. This is a numerical observation for this initial condition, not an astronomical accuracy or benchmark claim.
- **Browser verification:** the shared isolated Chrome smoke checks both studies, including mode changes and immediate pause/resume. Owner visual acceptance and packaging remain separate.
- **Provenance:** independently authored educational preview; no connection or source mapping to any private application.

## WRAPPER-003 / Harness Window

[Open the standalone mock](docs/wrapper.html). A static mock of a Windows desktop wrapper around a browser-based coding harness: a first-launch profile picker (web / experiment / headless labels) and a connected window with a tray status strip.

- **Mock data only:** every profile name, path, and status on the page is invented. No live harness, private route, credential, or beta download is linked or shown.
- **Browser verification:** the mock page loads in isolated headless Chrome (title, picker, and connected-window sections render). The packaged Windows build's own test receipts are kept privately and are separate from this asset.
- **Boundary:** codename WRAPPER-003 until the owner authorizes an external name; no mapping to any private repository, machine, or service.

## Transition and release evidence

The [public preview catalog](previews/index.json) is validated by the [source validator](scripts/validate_preview.py). Every entry names a codename, local asset, visibility classification, maturity stage and evidence states for source, browser, owner review and packaging.

Current status: **two public prototypes** (SIGNAL-001 and DYNAMICS-002). Source checks, physics regression tests and an isolated Chrome control smoke are tested. [Reproduce the browser smoke](scripts/browser_smoke.py); it checks interaction in an isolated browser and does not substitute for owner visual acceptance. Owner review/acceptance remains **pending**. Packaging is **not packaged**.

A green source test does not make a demo installed, browser-tested, packaged, operational or owner-accepted. Promotion requires separate, attributable receipts and owner authorization.

## Workflow

1. Develop a standalone, expressly public visual or functional demonstration. No private source mirrors.
2. Register it under a temporary **codename only**.
3. Write reproducible tests for changes, verify native behavior where applicable, and capture material browser/display results.
4. Keep review receipts and objective scope distinct. The owner personally double-checks the work and factual claims, with agent assistance for development and review.
5. Promote a candidate or release only after explicit owner acceptance, even if CI passes.

Reproduce validation locally:

    python -m unittest discover -s tests -v
    python scripts/validate_preview.py
    python scripts/browser_smoke.py

To run the static page without background infrastructure, start a temporary local server:

    python -m http.server 8000 --directory docs

Then browse to http://127.0.0.1:8000 and stop the server afterward.

## Public boundary

No internal endpoints, credentials, device inventory, private code, actual private project name mappings, owner coordination receipts, operational screenshots, protected ports or release-sensitive artifacts are permitted here.

**Attribution:** agent-assisted research, implementation, testing and review with personal human oversight and fact-checking by the owner. External review and release gates remain separate.