# Machines and post processing (MCH-)

### MCH-01 Machine definition workflow
Pick a definition from the Fusion machine library (or your organisation's), else create one; define kinematics for custom machines; **link a post processor**; for milling, **link a machine model** (often from the manufacturer) so simulation matches real motion and limits; select the machine in the setup, which then uses its post and model. See Machine Builder and "Machine definition tips" pages for axis limits. `[SRC-48 DOC]`

### MCH-02 Simulation-ready machines
Autodesk ships simulation-ready machines (2026 additions include Brother SPEEDIO XU550Xd1, DN Solutions DVF 4000, BFW 5X B600, Huron K2X10 Five / MX20 / PX40, CR Onsrud F148CH75, two Mikron machines); since Jul 2026 they include dedicated table and spindle components used for collision checks. `[SRC-52 DOC]`

### MCH-03 Machine-aware collisions in calculation
See `SIM-02`: spindle/table collisions are now checked during toolpath calculation (Nov 2026). Machine Builder gained playback control in Apr 2026. `[SRC-52 DOC]`

### MCH-04 Post processing via NC Programs
NC programs hold the post, output folder and post properties; posting requires generated toolpaths. API details in `API-10`. Post Processor Utility (VS Code extension) reached 5.0.0 in Mar 2026. Aggregate heads (angle heads) usually need post modification (`TL-08`). `[SRC-60 DOC] [SRC-52 DOC] [SRC-92 STAFF]`

### MCH-05 Control-side cycles depend on the post
Drill/bore/thread/pocket cycles and probing output G-code determined by the post and control; check the machine manual. `[SRC-12 DOC]`
