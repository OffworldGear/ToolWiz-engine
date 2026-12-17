# Holes, drilling and threads (DRL-)

Thread milling and helical boring toolpaths are in `02-toolpaths-2d.md` (`TP2-13` Bore, `TP2-14` Circular, `TP2-15` Thread).

### DRL-01 Drilling cycle catalogue
| Cycle | Code | Use |
|---|---|---|
| Drilling | G81 | Spot drilling or basic drilling, soft materials, depth < 3×D |
| Counterboring | G82 | Dwell at depth for a flat bottom |
| Chip breaking | G73 | Deep holes with stringy chips; small retract between pecks |
| Deep drilling (full retract) | G83 | Deep holes needing full chip evacuation and coolant |
| Guided deep drilling / gun drilling | — | Holes > ~20×D, into a pilot hole; usually TSC; most machines lack a native cycle |
| Tapping (RH/LH, with chip breaking) | G84/G74 | Internal threads; direction can follow the tool library |
| Break through | — | Reduces feed/speed before breakout for brittle materials |
| Reaming | G85 | Feed in, feed out |
| Boring | G89 | Feed, dwell, feed out (flat bottom) |
| Boring with spindle stop | G86 | Stop spindle at depth, rapid out |
| Fine boring | G76 | Orient, shift off wall (Q), rapid out |
| Back boring | G87 | Back-side features; usually manual intervention |
| Circular pocket / Bore milling / Thread milling cycles | control | Pass parameters to a control cycle; Fusion shows no toolpath; Fusion's own 2D Adaptive/Circular/Thread usually cut better |
| Probing (custom) | control | Prefer Fusion inspection strategies |

Peck parameters: Pecking Depth, Pecking Depth Reduction, Minimum Pecking Depth, Accumulated Pecking Depth, Chip Break Distance, Dwell Before Retract. Exact codes depend on the control and post. `[SRC-12 DOC]`

### DRL-02 Drill collision modes (Flute, Shaft & Holder)
Modes: Disabled, Pull away, **Trimmed**, **Detect tool length**, Fail on collision. **Skip colliding holes** moves on to the next safe hole. Trimmed pairs with "Remaining holes from operation": first pass with a short tool, follow-up with a longer one. Trimmed is not available for Break through, gun drilling, Tapping, Reaming-feed out and Back-boring. **Use Flute** checks gouges on cutting moves with flute length (not for Points selection). Detect tool length calculates the minimum stick-out that keeps the holder clear and updates the tool's body length. Trimmed for drilling added Sep 2026. `[SRC-34 DOC] [SRC-52 DOC]`

### DRL-03 Hole Recognition `[EXT]`
Finds cylindrical holes, splits concentric multi-diameter holes into segments, and assigns actions (spot drill, drill, counterbore, bore, tap, ream) from template libraries; you can save your own hole templates. Modifiers: explode group, delete top/bottom segment, split through holes to machine from each side, flip plane. Organize Operations by tool (fewest tool changes) or by hole size. A tool must match the hole size or be a smaller substitute; otherwise the op is created but won't generate. Counterbores currently use flat end mills. Use Fewest Spot Drills Possible. Sep 2026 fixed failure to select tapping tools; May 2026 improved Hole Template Editor search. `[SRC-13 DOC] [SRC-52 DOC]`

### DRL-04 Hole selection filters (shared by Bore/Circular/Thread)
Select Same Diameter (associative, picks up holes added later), Only Same Hole Depth, Only Same Z Top Height (e.g. separating 6 mm tapped from 6 mm drilled holes), containment boundaries (nested boundaries exclude). `[SRC-10 DOC] [SRC-11 DOC]`

### DRL-05 Modelled threads drive thread milling
Thread milling's Automatic method detects Fusion modelled threads; Standard fills pitch and major diameter. If the hole is drawn at minor size (or boss at major), set Pitch Diameter Offset. Model threads with the Hole/Thread feature so CAM can recognise them. `[SRC-09 DOC]`

### DRL-06 Pre-drilling for entry
Pre-drilled holes can be selected as Predrill Positions in pocket/adaptive/slot ramps; pre-drilling pockets and slots lets the end mill enter straight or clear chips better than a blind helix. `[SRC-01 DOC] [SRC-75 BLOG]`
