# 60 Linking, entry and heights

How the tool gets into and out of the cut, and how it moves between cuts. Linking is where most cycle time hides and
where many crashes start.

## Heights

### CAM-LINK-001: Heights are stated in absolute terms in the plan
- **Status:** vetted
- **Source:** field-log:docs/FIELD_TEST_LOG.md (2026-11-15, "Depths of about 3 in": heights set from a selection read as offsets)
- **Applies when:** reading or setting an op's heights
- **Rule:** When a height is "from selection", "from hole bottom" or "from model top", Fusion reports the offset, not the absolute Z. The agent reads the reference too and writes the absolute Z in the plan. Never compute a depth by subtracting a relative bottom from an absolute top.
- **Why:** That subtraction produced 3 in "depths" on 0.19 in flute tools.
- **Check:** The plan's depth for each op equals (top Z - bottom Z) with both in WCS coordinates.

### CAM-LINK-002: Clearance and retract heights clear the fixture
- **Status:** provisional
- **Source:** practice
- **Applies when:** every op
- **Rule:** Clearance height clears the tallest fixture part and the stock top by a safe margin; retract height clears the stock between cuts. Use the lowest safe values to save time, but never below the fixture.
- **Check:** Simulation with fixture shows no rapid move through fixture or stock.

### CAM-LINK-003: Depth of cut fits the flutes
- **Status:** vetted
- **Source:** repo:docs/SETUP_ADVISOR.md (STOP `stepdown_over_flute`)
- **Applies when:** every cutting op
- **Rule:** Maximum stepdown never exceeds the flute length; with a tapered or necked tool, the depth below the flutes is governed by CAM-TOOL-004.
- **Check:** No `stepdown_over_flute` finding.

## Entry

### CAM-LINK-010: Never plunge a cutter that is not centre-cutting
- **Status:** provisional
- **Source:** practice
- **Applies when:** pocketing, adaptive, slots
- **Rule:** Enter by ramp (helical preferred) or from outside the stock, or into a pre-drilled hole. Straight plunges only with a centre-cutting tool and only when no ramp fits.
- **Check:** No plunge moves into solid stock in the simulation, other than drilling.

### CAM-LINK-011: Ramp angles: never raised by the advisor
- **Status:** vetted
- **Source:** owner:2026-11-15; repo:docs/WORKFLOW.md ("The advisor never raises a ramp angle")
- **Applies when:** setting or changing a ramp angle
- **Rule:** The agent never raises the owner's ramp angle. Speeds & Feeds may raise one only together with a lighter cut (lower feed or depth) in the same change, and says so in its preview. A ramp is lowered only beyond a tolerance of max(1 deg, 15 %).
- **Check:** Write preview shows no higher ramp angle without the matching lighter cut.

### CAM-LINK-012: Titanium and nickel ramp angles are capped
- **Status:** vetted
- **Source:** repo:commit b84ace8 (ToolWiz v5.0.0, "Ti ramp safety cap", `physics_v2/ramp.py` `HARD_ALLOY_RAMP_CAP_DEG`)
- **Applies when:** ramping in titanium or high-temperature nickel alloys
- **Rule:** Use ToolWiz's ramp angle, which is capped at 1.5 / 2.5 / 3.5 deg in titanium and 1.0 / 2.0 / 3.0 deg in nickel alloys (0 / 50 / 100 % aggressiveness); do not override it upward.
- **Check:** The op's ramp angle is at or below ToolWiz's.

### CAM-LINK-013: Ramp and plunge feed set on every cutting op, never above the cutting feed
- **Status:** vetted
- **Source:** owner:2026-11-15 (field log, fourth round); repo:docs/WORKFLOW.md
- **Applies when:** every cutting op, including finishing and facing
- **Rule:** Ramp feed and plunge feed are always set explicitly and are at or below the cutting feed (50 to 75 % of it in a full-width slot).
- **Check:** For every op, ramp <= cutting and plunge <= cutting; neither is zero (see CAM-API-002).

### CAM-LINK-016: Helix size and ramp limits
- **Status:** provisional
- **Source:** fusion-docs:https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/GUIDA73542E9-ED9C-4BD9-A87D-3A0ECA8BEB41.htm (catalogue LNK-06, HGT-04)
- **Applies when:** helical or profile ramps
- **Rule:** Size the helix so the tool's path overlaps its centre (about 1.8 x D in 2D Pocket, about 1 x D in 3D Adaptive): too large leaves a boss, too small chokes chip evacuation. Use Maximum Ramp Stepdown to limit full-width load and lower the Ramp Clearance Height to cut air time. Ramp angle per CAM-LINK-011 and CAM-LINK-012.
- **Check:** No boss left at the ramp centre in simulation.

### CAM-LINK-014: Lead-ins on finishing and edge passes
- **Status:** vetted
- **Source:** owner:2026-11-16 ("A chamfer mill is always a finishing pass and always has a lead-in")
- **Applies when:** finishing walls, chamfers, deburrs
- **Rule:** Use an arc lead-in and lead-out tangent to the finished wall, so the tool never dwells or plunges on a finished surface.
- **Check:** Lead-in and lead-out on; no entry mark on the finished wall in simulation.

### CAM-LINK-015: A shallow ramp can be a symptom
- **Status:** vetted
- **Source:** owner:2026-11-15 (CAUTION `ramp_shallow_cut_aggressive`)
- **Applies when:** a ramp angle looks very shallow
- **Rule:** Before steepening a shallow ramp, check whether the cut itself (speed, feed, depth) is too aggressive; fix that first.
- **Check:** No `ramp_shallow_cut_aggressive` finding unexplained.

## Linking

### CAM-LINK-020: Keep the tool down where it is safe
- **Status:** provisional
- **Source:** fusion-docs:https://help.autodesk.com/cloudhelp/ENU/Fusion-CAM/files/GUIDA73542E9-ED9C-4BD9-A87D-3A0ECA8BEB41.htm (2D Adaptive reference; catalogue LNK-01 to LNK-04)
- **Applies when:** adaptive and 3D roughing; 2D ops with Keep Tool Down
- **Rule:** Use stay-down linking within cleared areas (Stay-Down Level, higher for slow-retracting machines at some calculation cost); set Maximum Stay-Down Distance so long links still retract; use a small Lift Height rather than a full retract across cleared material. Retraction policy: Minimum or Full; use Shortest path only if the control moves G0 in a straight line. Where a dog-leg rapid could clip stock, use High Feedrate Mode to turn those rapids into G1. Safe Distance is measured after stock to leave, so raise it when stock is negative.
- **Check:** Simulation shows no link move dragging through uncut stock.

### CAM-LINK-021: Rapids are checked against in-process stock
- **Status:** provisional
- **Source:** practice
- **Applies when:** every op
- **Rule:** Rapid moves at retract height must clear the in-process stock, not only the finished model.
- **Check:** Stock simulation with "rapid collision" on shows none.
