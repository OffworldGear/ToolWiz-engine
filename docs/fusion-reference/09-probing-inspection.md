# Probing and inspection (PRB-)

### PRB-01 Inspection toolset
Probe WCS (no extension noted), Probe Geometry `[EXT]`, Inspect Surface `[EXT]`, Part alignment `[EXT]`, Live part alignment `[EXT]`, Manual inspection (calipers/micrometers recorded in Fusion). Results arrive by a machine results file or a live connection. `[SRC-49 DOC]`

### PRB-02 Probe WCS
Locates stock or machined features and updates the setup WCS offset. Probe from the Sample Probes library. Feeds: link, lead-in, **measure feed = the machine's calibration feed**. Probe Mode Model or Stock (face selection sets probe type); Approach (default 2× probe diameter); Spacing (for angle from a face); Overtravel (no contact = invalid). Tolerances: position, angle, size upper/lower (asymmetric since Sep 2026; posts convert to symmetric for controls). Heights: clearance, retract, bottom = probe contact depth. **Override Driving WCS**: probe in a WCS override and update the WCS used by later operations. Out of Position / Wrong Size / Askew stop the machine with a message. Print Results / results file; Increment Component. `[SRC-50 DOC] [SRC-52 DOC]`

### PRB-03 Probe Geometry `[EXT]`
Measures holes, bosses, surfaces, walls, channels, corners in process. Probing cycles (machine macros; tolerances on position, angle, size; can **update tool wear** in the controller) or probe paths (fit circles, cylinders, planes in orientations cycles can't reach). Needs a supporting post processor; can stop the machine with a message when out of tolerance. `[SRC-51 DOC]`

### PRB-04 Part alignment `[EXT]`
Uses Inspect Surface results to compute an alignment that compensates for misfixtured or imprecise parts (castings, forgings); live variant receives results in real time. Sep 2026 added a 2-axis method. `[SRC-49 DOC] [SRC-52 DOC]`

### PRB-05 Probing via drill cycles is a fallback
The "Probing" drill cycle just passes parameters to a control cycle with no motion shown; Autodesk recommends the inspection strategies instead. `[SRC-12 DOC]`
