# Setups, stock and heights (SET-, STK-, HGT-)

## Setup and WCS

### SET-01 Tool orientation and origin per operation
Most toolpaths have a Tool Orientation group: orientation = Setup WCS, Model, Select Z axis/plane & X axis, Select Z axis/plane & Y axis, Select X & Y axes, Select coordinate system (axes can be flipped). Origin = Setup WCS origin, Model origin, Selected point, Stock box point, Model box point. If the model lacks a suitable point/plane, create a user coordinate system. Apr 2026 added tool orientation options to 2D toolpaths. `[SRC-01 DOC] [SRC-10 DOC] [SRC-52 DOC]`

### SET-02 Model design origin is not the setup WCS
The model design origin may differ from the Setup WCS origin; turn on its visibility under Models in the Browser to see it. `[SRC-37 DOC]`

### SET-03 Fixtures belong to the setup
Add vise/clamp bodies to the Setup's **Fixture** selection so every toolpath in the setup considers them. Patch surfaces only affect operations where they are added as Model surfaces (or in the Setup's Model group). `[SRC-40 DOC]`

### SET-04 Second-side setups
For the other side of a part: new setup, select the same **component** (Browser pick = component; canvas pick = body), flip the WCS (usually Z) to match the mounting, Stock mode **From preceding setup**, check **Continue rest machining**. Requires milling setups, one component as the model, and preceding operations that remove stock. `[SRC-38 DOC] [SRC-70 BLOG]`

## Stock

### STK-01 Stock modes
Fixed size box; Relative size box; Fixed/Relative size cylinder; Fixed/Relative size tube; From solid (e.g. a forging or casting body); From bounding solid; From preceding setup. Accurate stock gives better toolpaths and is used by simulation and some strategies. `[SRC-37 DOC]`

### STK-02 Box stock options
Fixed box: X/Y/Z sizes; "Ground stock at model origin" + signed offsets, or Model Position per axis (offset from left/center/right/design origin, etc.); Round up to nearest. Relative box: offset modes = none, sides + top/bottom, or each side; round up. Use Fixed box for bar stock of known size. `[SRC-37 DOC]`

### STK-03 Cylinder/tube stock options
Diameter (and inner diameter for tube), length, model position (front/center/back). Relative: radial offset, frontside and backside offsets. `[SRC-37 DOC]`

### STK-04 Rest machining sources inside one setup
3D strategies can rest-machine from: previous operation(s), a rest-material file, bodies, setup stock (and, in Scallop, a reference tool). "Ignore stock less than" / Detection Limit skip thin rest (must exceed the toolpath tolerance). 2D toolpaths instead ask for the previous tool's diameter/corner radius (2D Adaptive also taper angle and shoulder length). `[SRC-14 DOC] [SRC-19 DOC] [SRC-22 DOC] [SRC-01 DOC] [SRC-03 DOC]`

### STK-05 GPU in-process stock (2026)
Mar 2026: optional GPU-accelerated in-process stock and Remaining Stock. Jul 2026: In Process Stock undo/redo improved. Known fixes in 2026 include rest machining cutting air with ball cutters and with angled WCS. `[SRC-52 DOC]`

## Heights

### HGT-01 Five heights
Clearance, Retract, Feed (control retracts); Top, Bottom (define the cut depth range). Each can be relative to another height or absolute (from the operation origin, default setup WCS). All are associative and update with model/stock changes. Canvas colours: clearance orange, retract olive, feed green, top light blue, bottom dark blue; planes can be dragged. `[SRC-36 DOC]`

### HGT-02 Selection-derived heights
Bore, Circular and Thread derive heights and depths automatically from the selected cylindrical face. `[SRC-10 DOC] [SRC-11 DOC] [SRC-09 DOC]`

### HGT-03 Clearance geometry for multi-axis
In 4-axis mode the Heights tab's Clearance Geometry can be Plane (default), Cylinder or Sphere. `[SRC-32 DOC]`

### HGT-04 Ramp clearance height costs air time
2D Adaptive's default ramp clearance height sits about 0.1 in above top height; lowering it reduces slow air ramping. `[SRC-75 BLOG]`
