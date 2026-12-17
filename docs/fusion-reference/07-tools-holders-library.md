# Tools, holders and the tool library (TL-)

### TL-01 Supported tool types
Milling: ball, bull nose, flat, face mill, tapered mill, radius mill, engrave/chamfer mill, dovetail mill, lollipop mill, slot mill, thread mill, circle-segment barrel / lens / oval / taper. Hole making: boring bar, counterbore, drill, centre drill, spot drill, reamer, countersink, tap LH/RH. Also turning, cutting (waterjet/laser/plasma), probe, holder, depositing types. The help page does not publish a tool-type × toolpath compatibility matrix. `[SRC-44 DOC]`

### TL-02 Known tool-type ↔ toolpath constraints (assembled)
| Tool / toolpath | Documented behaviour | Source |
|---|---|---|
| 2D Chamfer | Requires a tapered tool | `[SRC-07 DOC]` |
| 2D Contour chamfer fields | Only appear with a chamfer tool | `[SRC-02 DOC] [SRC-91 STAFF]` |
| Engrave | V-shaped chamfer tool | `[SRC-08 DOC]` |
| Trace | Chamfer/engrave mills best; accepts form tools | `[SRC-06 DOC] [SRC-91 STAFF]` |
| Circular | Does not accept form tools | `[SRC-91 STAFF]` |
| Slot | Tool ≤ slot width | `[SRC-05 DOC]` |
| Swarf | Flat, bull or ball with enough flute length | `[SRC-26 DOC]` |
| Steep & Shallow undercuts | Lollipop, disc, barrel, dovetail (3-axis); ball (5-axis) | `[SRC-18 DOC]` |
| Blend undercuts | Lollipop, dovetail or slot tool | `[SRC-29 DOC]` |
| Deburr | Ball, lollipop, flat, chamfer, tapered, spot drill | `[SRC-73 BLOG]` |
| 3D Adaptive / Parallel | Chamfer mill or spot drill with a **0 tip** is rejected ("Invalid tool type for milling"); any tip > 0 (e.g. 0.025 mm) works | `[SRC-93 STAFF]` |
| Form mill | Most 2D and 3D strategies; not most multi-axis; 3D paths use an approximated end mill | `[SRC-47 DOC]` |
| Hole Recognition counterbore | Uses flat end mills | `[SRC-13 DOC]` |

Unknown cells must be established by trying the tool in Fusion (`compatibleStrategies` / generation errors) and recorded here.

### TL-03 Library locations
Documents library; Standard (Fusion Library, Vendor libraries); Personal (Hub Libraries, which are replacing the Cloud library, and Local). Custom tools can only be created in Documents, Local, Hub and Cloud libraries. `[SRC-43 DOC]`

### TL-04 Cutting data presets
Each tool can hold several presets (feeds and speeds for different materials, machines or rough/finish). New presets copy the default/selected one. Use Surface speed and Use feed per revolution to calculate values. Presets can be copied to tools of the same type; expression-based values re-evaluate for the target tool. Only Documents/Local/Cloud tools are editable. `[SRC-45 DOC]`

### TL-05 Tool library expressions
Fields accept expressions using tool parameter names (Shift-hover or type to see names), e.g. Length below holder = `tool_overallLength*.70`, Stepover = `tool_diameter*.10`. Only listed names are accepted. Forum caveat: expressions on Cutter/Shaft fields became hard-coded after the tool was saved and re-edited or copied. `[SRC-46 DOC] [SRC-90 COMM]`

### TL-06 Form mill tools
Sketch (or import) a closed half profile; Fusion revolves it. Compensation point set manually or automatically (tip level, widest diameter); change cutting height with Tip Offset. Most 2D/3D strategies; not most multi-axis; not recommended for 3D shapes because toolpaths use an approximated end mill while simulation shows the form. `[SRC-47 DOC]`

### TL-07 Holders and shank geometry
Holders can be created and copied; Sep 2026 added creating milling holders from **imported solid geometry**. The Shaft tab defines stepped shank sections between cutter and holder — needed for slot/keyseat/keyhole tools whose neck is smaller than the shank. `[SRC-43 DOC] [SRC-52 DOC] [SRC-90 STAFF] [SRC-95 COMM]`

### TL-08 Tool axis is always Z in the library
Library and form-mill tools always have their axis on Z; you cannot define a tool whose shaft lies in the blade plane. Present such tools at an angle with Tool Orientation, and angle heads usually need post-processor work. `[SRC-92 STAFF]`

### TL-09 Vendor libraries in 2026
Added/improved in 2026: Haas Tooling and Haas Holders, Schunk holders, Mitsubishi Materials solid end mills, M.A. Ford, Bitsbits, Boss Beaver. `[SRC-52 DOC]`
