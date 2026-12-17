# 65 Holes and threads

Drilling, reaming, boring, tapping and thread milling. Cycle names are Fusion's (catalogue `DRL-01`); the codes they
post depend on the shop's Brother post, so read the posted code for every new cycle (CAM-VER-030). Numbers (speed,
feed per rev, peck depth, tap drill size) come from the maker's data or ToolWiz, never from memory (CAM-PROC-003).
Rules here start as `proposed` or `provisional`.

### CAM-HOLE-001: Every hole has a stated process
- **Status:** provisional
- **Source:** practice; fusion-docs:docs/fusion-reference/05-holes-drilling-threads.md DRL-01, DRL-03; owner:2026-12-13 (review delegated to the agent; promoted as sound practice, LESSONS-013)
- **Applies when:** planning any hole
- **Rule:** The plan lists, per hole group: diameter, depth, through or blind, tolerance or thread, and the sequence of tools (spot, drill, then ream, bore, tap or thread mill as needed). Group holes with the same process into one op using Fusion's same-diameter and same-depth filters so later holes join automatically (catalogue `DRL-04`).
- **Why:** Holes are where small tools break most often, and an unstated process hides a missing step (no spot, wrong tap drill).
- **Check:** Each hole in the model appears in the plan's hole table.

### CAM-HOLE-002: Start the hole so the drill does not walk
- **Status:** provisional
- **Source:** practice; owner:2026-12-13 (review delegated to the agent; promoted as sound practice, LESSONS-013)
- **Applies when:** drilling
- **Rule:** Follow the drill maker's instruction for starting: many solid-carbide and self-centring drills must **not** be spot drilled or need a spot with a larger point angle than the drill; other drills need a spot. Where a spot is used, its angle and diameter come from the maker's guidance and the chamfer wanted on the hole. On angled or curved surfaces, mill a flat first.
- **Why:** A wrong spot chips a carbide drill's corners; no spot lets a long drill walk.
- **Check:** The plan gives the maker's starting instruction for each drill.

### CAM-HOLE-003: Choose the cycle by depth and chip
- **Status:** provisional
- **Source:** fusion-docs:docs/fusion-reference/05-holes-drilling-threads.md DRL-01 (cycle catalogue and peck parameters)
- **Applies when:** choosing a drilling cycle
- **Rule:** Shallow holes (under about 3 x D, per the catalogue): Drilling. Deeper holes with chips that break: Chip breaking. Deep holes that need chips cleared and coolant let in: Deep drilling with full retract. Depth limits and peck depths for a given drill come from its maker (through-coolant and parabolic drills go deeper without pecking). Use Break through where exit burrs or breakage at exit matter. Small drills (1/8 in and under) in deep holes always use a cycle that clears chips unless the maker says otherwise.
- **Why:** Packed flutes break drills; needless full retracts waste cycle time.
- **Check:** The plan gives depth in diameters and the cycle for each drill, with the maker's limit.

### CAM-HOLE-004: Drill depth accounts for the point and the next tool
- **Status:** provisional
- **Source:** practice; repo:cam_rules/60_LINKING_AND_ENTRY.md (CAM-LINK-001); owner:2026-12-13 (review delegated to the agent; promoted as sound practice, LESSONS-013)
- **Applies when:** setting drill depth
- **Rule:** State depths as absolute Z (CAM-LINK-001). Through holes: the full diameter clears the far face ("drill tip through bottom" with a break-through amount) and the plan checks what is under the part (vise, parallels, fixture). Blind holes for tapping or reaming: full-diameter depth leaves the clearance the tap or reamer maker requires below the thread or reamed depth, and the drill point does not break through a floor or wall.
- **Why:** A tap that bottoms on the drill cone breaks; a drill through the part into a parallel breaks too.
- **Check:** Simulation shows no drill contact with the fixture; each tapped blind hole states drilled depth against thread depth.

### CAM-HOLE-005: Holder and flute clearance on deep holes
- **Status:** provisional
- **Source:** fusion-docs:docs/fusion-reference/05-holes-drilling-threads.md DRL-02 (drill collision modes); repo:cam_rules/80_VERIFICATION.md (CAM-VER-011)
- **Applies when:** holes near walls or deeper than the drill's flute length allows
- **Rule:** Turn on the drill op's Shaft and Holder check and "Use Flute" so Fusion checks flute length. For a short-then-long drill pair, use Trimmed with "Remaining holes from operation". Flute length must exceed hole depth by the chip-clearance margin the maker gives.
- **Check:** No holder, shaft or flute collision in the op or in simulation.

### CAM-HOLE-006: Toleranced holes are finished, not just drilled
- **Status:** provisional
- **Source:** practice; fusion-docs:docs/fusion-reference/02-toolpaths-2d.md TP2-13, TP2-14 (Bore, Circular); fusion-docs:docs/fusion-reference/06-common-passes-linking.md PAS-05, PAS-08; owner:2026-12-13 (review delegated to the agent; promoted as sound practice, LESSONS-013)
- **Applies when:** a hole with a size, position or finish tolerance tighter than a drill holds
- **Rule:** Finish by reaming (stock left for the reamer from its maker), by Bore or Circular milling with wear compensation and a repeat pass, or by a boring cycle. Position-critical holes are spotted or milled, not left to a long drill. State which in the plan with the tolerance.
- **Check:** Each toleranced hole has a finishing step and a way to adjust size (wear offset or reamer choice).

### CAM-HOLE-010: Tapping: right drill, synchronised feed, chips cleared
- **Status:** provisional
- **Source:** repo:cam_rules/70_FEEDS_AND_SPEEDS.md (CAM-FEED-006); fusion-docs:docs/fusion-reference/05-holes-drilling-threads.md DRL-01 (tapping cycles); practice
- **Applies when:** tapping
- **Rule:** Tap drill size comes from the tap maker's chart for the thread and tap type (cut taps and form taps use different drills). Use form taps only in materials the maker lists as formable. Feed equals rpm x pitch (CAM-FEED-006). Blind holes use a tap style that brings chips out (or a form tap) and have clearance below the thread (CAM-HOLE-004). The tap follows a breakage check on its drill in production (CAM-LIFE-004). Read the posted tapping cycle and spindle speed the first time each tap is used (CAM-VER-030).
- **Why:** Most broken taps trace to the wrong drill, packed chips or a hole that was never drilled.
- **Check:** The plan gives the tap maker's drill size and tap type for each thread; feed / rpm = pitch.

### CAM-HOLE-011: Choose thread milling where a broken tap would scrap the part
- **Status:** provisional
- **Source:** practice; fusion-docs:docs/fusion-reference/02-toolpaths-2d.md TP2-15 (Thread milling); fusion-docs:docs/fusion-reference/05-holes-drilling-threads.md DRL-05; owner:2026-12-13 (review delegated to the agent; promoted as sound practice, LESSONS-013)
- **Applies when:** threads in stainless, titanium or hardened steel, threads near the bottom of a blind hole, large or adjustable-fit threads, and expensive parts late in the process
- **Rule:** Prefer thread milling in these cases; prefer tapping for speed in free-cutting materials and small standard threads in production. For thread milling: model the thread with Fusion's Hole / Thread feature so the op can use the Automatic method, set Pitch Diameter Offset when the hole is modelled at minor size, cut in the number of radial passes the maker gives, use wear compensation, and add a repeat pass when the gauge fit needs it. Feeds use the maker's data at the tool's cutting diameter with the bore correction for helical moves (CAM-SETUP-024).
- **Why:** A thread mill that breaks leaves a hole that can be saved; fit is adjustable with an offset.
- **Check:** The plan says tap or thread mill for each thread, with the reason; thread-mill ops show passes and compensation.

### CAM-HOLE-012: Chamfer or deburr hole entries in the cycle
- **Status:** provisional
- **Source:** practice; repo:cam_rules/10_SETUP_STRATEGY.md (CAM-SETUP-013); owner:2026-12-13 (review delegated to the agent; promoted as sound practice, LESSONS-013)
- **Applies when:** drilled and tapped holes
- **Rule:** Put the entry chamfer on tapped holes before tapping (from the spot, where the drill maker allows one, or a chamfer op after drilling), sized to the thread's major diameter as the drawing or the owner specifies. Other hole chamfers follow CAM-SETUP-013.
- **Why:** A chamfer cut after tapping raises a burr into the thread.
- **Check:** For each tapped hole the chamfer op comes before the tap.
