# Simulation, collision and verification (SIM-)

### SIM-01 Shaft and holder modes (toolpath calculation)
Modes: **Disabled**, **Pull away** (toolpath pulls back to keep the safe distance), **Trimmed** (violating cuts removed), **Detect tool length** (extends stick-out, logs how far), **Fail on collision** (calculation stops with an error). Clearances: Shaft, Holder, Machine Spindle (with Check Machine Spindle), Machine Table (with Check Machine Table). Some 3D strategies expose Use Shaft / Use Holder checkboxes with equivalent behaviour. Shaft and holder checking increases calculation time on large projects. `[SRC-34 DOC] [SRC-14 DOC]`

### SIM-02 Machine-aware toolpath calculation (Nov 2026)
Machine Builder spindle and table components can be defined in a machine configuration and are considered **during toolpath calculation** (v.2707.1.23). Since Jul 2026, all simulation-ready machines have dedicated table and spindle components. `[SRC-52 DOC] [SRC-78 BLOG]`

### SIM-03 Surface Manager (formerly Avoid/Machine Surfaces)
Per-operation surface groups with actions **Avoid** (keep clearance), **Machine** (cut to stock to leave), **Ignore** (may cut through), **Fixture** (keep fixture clearance and generate safer links). Confines the toolpath in 3D, unlike a 2D machining boundary. Total clearance = group value + global (Passes stock-to-leave or Setup fixture clearance). Fixture clearances protect shaft/holder only if Shaft & Holder is on. Lower rows win when a surface is in two groups. Machine Over Holes/Pockets patches fully surrounded openings. Saved selection sets `[EXT]`. `[SRC-35 DOC]`

### SIM-04 Simulate vs Simulate with Machine
Animation shows tool motion and stock removal; verification runs background checks. **Simulate with Machine** (milling setups on a CNC) uses the machine definition kinematics and post; plain Simulate (milling, turning, cutting) is faster but less accurate. Checked: collisions machine↔stock/fixtures/internal machine parts, **axis overtravel**, retract-and-reconfigure, and **rapid moves into stock**. Collision detection is skipped during animation unless you clear *Skip Collision Detection for Visual Stock Simulation* (Preferences > General > Manufacture > Optional Features). `[SRC-41 DOC]`

### SIM-05 Reading issues
Select setup/operations → Actions > Simulate (with Machine). Timeline red = error, orange = warning; Information > Issues lists them chronologically; click to jump to the machine position; Process Issues tab for simulation-engine problems; Settings tab can stop playback on error/warning. Collision pairs are configured on the machine's Kinematics tab (excluded pairs are not reported; more pairs = slower). Without a machine, enable *Stock Simulation Improvements*. `[SRC-42 DOC]`

### SIM-06 What machine simulation checks
Machine configuration, model components, in-process stock, tool, holder and fixtures; available for supported milling machines and lathes. Zoom the timeline to isolate collisions; hover for details. Jul 2026 fixed GPU simulation missing tool-to-fixture collisions. `[SRC-71 BLOG] [SRC-52 DOC]`

### SIM-07 Stock vs model comparison
Simulation can show the shortest distance between stock and model (linked page); a detailed colour-comparison reference was not found in the pages read. Treat gouge/excess-stock checking as a gap to fill from the "measure distances" help page. `[SRC-41 DOC]`

### SIM-08 Interference vs collision naming
The May 2026 release notes list, under Manufacturing, "Collision Detection renamed Interference Analysis" next to additive items; it is probably the additive arrangement check, not CAM simulation (unconfirmed). CAM simulation still reports "collisions". `[SRC-52 DOC]`
