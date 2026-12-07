"""Modular under-desk cable tray, FDM printed in PLA.

An open-top U channel fixed to the underside of the desk top (25 mm MDF) with
double-sided tape on wide T flanges, plus optional screw holes. It holds the power bricks
and the coiled excess cable right under the top. Identical modules tile both ways:
- in line (X): joined by a slip-on sleeve; an end cap with a wide opening closes each row end;
- side by side (Y): LATERAL_GAP apart, so the outward flanges meet edge to edge; a
  lateral bridge sits over the two neighbouring wall lips, sets the spacing and lets
  cables cross.

- Symmetric front/back: each wall has T flange tabs (outward + inward) at both ends,
  4 tape pads in all; between them the wall is open down to a low lip. The opening
  sides and the tab flanges are cut at 45 deg so the module prints standing on end.
- Floor: slots for ventilation and for velcro straps.
- Holes: plain 4.5 mm holes in the outward flange, for pan-head wood screws if the tape
  is not enough.

Print orientation: the tray module stands on one end (its length is the print height), so
the whole cross-section lies in the layer plane and the flat flanges need no wedge and
no support. The sleeve and the end cap print floor down, opening up.
In use, z = TRAY_H of the tray touches the desk underside.

Check: cad model dfm "$ID" --process printing --technology fdm --material pla --build-volume 256x256x256
"""

import build123d as bd
from bd_materials import plastics
from bd_materials.processes import fdm
from cad import model

# --- tray module (mm) ---
MODULE_L = 220.0        # length of one module (X); print height when standing on end
INNER_W = 140.0         # inner width, front to back (Y); power strip is 80 wide
INNER_H = 57.6          # inner height, floor to desk underside (total height 60)
WALL = 2.4              # side wall thickness (6 lines of 0.4)
FLOOR_T = 2.4           # floor thickness
INNER_FILLET = 4.0      # floor-to-wall inner fillet (stiffness)
BED_CHAMFER = 0.5       # elephant-foot chamfer on bed edges

# --- flanges (double-sided tape) ---
FLANGE_OUT = 12.0       # flange width outside the wall
FLANGE_IN = 14.0        # flange width inside the wall
FLANGE_T = 3.0          # flange plate thickness
TAB_L = 50.0            # flange tab length at the desk (4 tabs: both walls, both ends)
LIP_H = 15.0            # wall lip kept at the bottom of each side opening (from the tray bottom)

# --- optional screw holes (pan-head wood screw, e.g. 4 x 16 mm) ---
SCREW_D = 4.5           # clearance hole for a 4 mm wood screw
HOLE_END_OFFSET = 20.0  # hole distance from the module end

# --- floor slots (long side along the module, so it prints standing on end) ---
SLOT_W = 5.0            # slot width (Y); its top is a 5 mm bridge when printed on end
SLOT_L = 22.0           # slot length (X); takes velcro straps up to ~20 mm wide
SLOT_PITCH_X = 30.0     # slot spacing along the module
SLOT_PITCH_Y = 20.0     # slot spacing across the floor
SLOT_END_MARGIN = 22.0  # keep slots clear of the sleeve zone at each end
SLOT_SIDE_MARGIN = 10.0 # keep slots clear of the wall fillets

# --- joining sleeve and end cap ---
FIT_CLEARANCE = 0.25    # per side, sleeve to tray (slip fit)
SLEEVE_T = 2.4          # sleeve wall and floor thickness
SLEEVE_L = 40.0         # sleeve length (half on each module)
SLEEVE_H = 40.0         # sleeve height from its own bottom; stays below the flanges
STOP_W = 2.0            # centre stop width (X) = gap between joined modules
STOP_DEPTH = 1.2        # how far the stop sticks in past the tray wall face
CAP_SLEEVE_L = 20.0     # how far the end cap slides over the tray
CAP_PLATE_T = 2.4       # end plate thickness
CAP_TOP_GAP = 1.0       # end plate stops this short of the desk
CAP_SIDE_W = 15.0       # end plate kept at each side (the rest is the cable opening)
CAP_LIP_H = 10.0        # end plate lip kept above the tray floor level
CAP_OPENING_R = 8.0     # radius of the opening's bottom corners

# --- lateral bridge (joins two modules side by side over their wall lips) ---
BRIDGE_T = 2.4          # top plate and leg thickness
BRIDGE_LEG = 8.0        # how far the legs reach down inside each lip
BRIDGE_CLEARANCE = 0.3  # per side, legs to lips
BRIDGE_END_CLEARANCE = 0.5  # per end, bridge to the opening's 45 deg sides

# --- assembly preview ---
MODULE_COUNT = 2        # modules per row in the assembly
ROW_COUNT = 2           # rows side by side in the assembly

# --- derived ---
OUTER_W = INNER_W + 2 * WALL
TRAY_H = FLOOR_T + INNER_H
SLEEVE_IN_W = OUTER_W + 2 * FIT_CLEARANCE
SLEEVE_OUT_W = SLEEVE_IN_W + 2 * SLEEVE_T
SLEEVE_LIFT = SLEEVE_T + FIT_CLEARANCE  # tray floor bottom above the sleeve bottom
TAB_START_X = MODULE_L / 2 - TAB_L      # where a back tab starts, at the desk
SIDE_OPENING_H = TRAY_H - LIP_H        # side opening height, lip to desk
NOTCH_HALF_BOTTOM = TAB_START_X - SIDE_OPENING_H  # 45 deg opening sides: half-width at the lip
LATERAL_GAP = 2 * FLANGE_OUT            # wall-to-wall gap between side-by-side modules (flanges meet)
LATERAL_PITCH = OUTER_W + LATERAL_GAP
BRIDGE_IN_W = LATERAL_GAP + 2 * WALL + 2 * BRIDGE_CLEARANCE  # spans both lips
BRIDGE_LEN = 2 * NOTCH_HALF_BOTTOM - 2 * BRIDGE_END_CLEARANCE

MIN = (bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN)
PLA = lambda: plastics.pla(process=fdm(layer_height_mm=0.2))  # noqa: E731

assert SLEEVE_H - SLEEVE_LIFT < TRAY_H - FLANGE_T, "sleeve must stay below the flanges"
assert NOTCH_HALF_BOTTOM > 0
assert LIP_H - BRIDGE_LEG > FLOOR_T + INNER_FILLET, "bridge legs must clear the floor fillet"


def u_channel(length, in_w, wall, floor_t, height):
    """Open-top U channel centred on X/Y, standing on z=0, bottom edges chamfered."""
    out_w = in_w + 2 * wall
    outer = bd.Box(length, out_w, height, align=MIN)
    inner = bd.Pos(0, 0, floor_t) * bd.Box(length + 2, in_w, height, align=MIN)
    body = outer - inner
    bottom = [e for e in body.edges() if abs(e.center().Z) < 1e-6]
    return bd.chamfer(bottom, BED_CHAMFER)


def xz_prism(points_xz, y0, depth):
    """Extrude a closed (x, z) polygon along +Y from y0."""
    plane = bd.Plane(origin=(0, y0, 0), x_dir=(1, 0, 0), z_dir=(0, 1, 0))
    face = bd.Polygon(*[(x, -z) for x, z in points_xz], align=None)  # plane's local y is -Z
    return bd.extrude(plane * face, amount=depth, dir=(0, 1, 0))


def xy_plate(points_xy, z0, thickness):
    """Extrude a closed (x, y) polygon up from z0."""
    return bd.extrude(bd.Pos(0, 0, z0) * bd.Polygon(*points_xy, align=None), amount=thickness, dir=(0, 0, 1))


def tab_flange(sx, sy):
    """T-flange tab at the sx end (+1/-1 in X) of the sy wall (+1 back, -1 front).

    Its inner end is cut at 45 deg in plan, so it prints without support on end."""
    yw0, yw1 = OUTER_W / 2 - WALL, OUTER_W / 2
    half, xs = MODULE_L / 2, TAB_START_X
    pts = [
        (xs, yw0), (xs, yw1),
        (xs + FLANGE_OUT, yw1 + FLANGE_OUT), (half, yw1 + FLANGE_OUT),
        (half, yw0 - FLANGE_IN), (xs + FLANGE_IN, yw0 - FLANGE_IN),
    ]
    pts = [(sx * x, sy * y) for x, y in pts]
    if sx * sy < 0:
        pts.reverse()  # keep the polygon winding consistent
    return xy_plate(pts, TRAY_H - FLANGE_T, FLANGE_T)


def wall_gap(sy):
    """Side opening in the sy wall, from the lip to the desk, sides at 45 deg.

    Vertical sides would print as unsupported ceilings with the module on end; the 45 deg
    sides grow from the lip instead. It lets cables cross to a module placed alongside."""
    g0 = LIP_H
    y0 = OUTER_W / 2 - WALL - 1 if sy > 0 else -OUTER_W / 2 - 1
    return xz_prism(
        [(-NOTCH_HALF_BOTTOM, g0), (NOTCH_HALF_BOTTOM, g0),
         (TAB_START_X + 1, TRAY_H + 1), (-TAB_START_X - 1, TRAY_H + 1)],
        y0, WALL + 2,
    )


def tray_module_body():
    """Tray in use orientation (floor at z=0, desk at z=TRAY_H)."""
    half = MODULE_L / 2
    tray = u_channel(MODULE_L, INNER_W, WALL, FLOOR_T, TRAY_H)

    # inner floor-to-wall fillets
    inner_edges = [
        e for e in tray.edges().filter_by(bd.Axis.X)
        if abs(e.center().Z - FLOOR_T) < 1e-6 and abs(abs(e.center().Y) - INNER_W / 2) < 1e-6
    ]
    tray = bd.fillet(inner_edges, INNER_FILLET)

    # symmetric: cable gap in both walls, T flange tabs at the 4 corners
    tray = tray - wall_gap(+1) - wall_gap(-1)
    tray = tray + bd.Compound([tab_flange(sx, sy) for sx in (-1, 1) for sy in (-1, 1)])

    # optional screw holes in the outward flange
    hole_y = OUTER_W / 2 + FLANGE_OUT / 2
    hole_x = half - HOLE_END_OFFSET
    holes = [
        bd.Pos(sx * hole_x, sy * hole_y, TRAY_H - FLANGE_T - 1) * bd.Cylinder(SCREW_D / 2, FLANGE_T + 2, align=MIN)
        for sx in (-1, 1) for sy in (-1, 1)
    ]
    tray = tray - bd.Compound(holes)

    # floor slots
    nx = int((MODULE_L - 2 * SLOT_END_MARGIN - SLOT_L) // SLOT_PITCH_X) + 1
    ny = int((INNER_W - 2 * SLOT_SIDE_MARGIN - SLOT_W) // SLOT_PITCH_Y) + 1
    slots = [
        bd.Pos((i - (nx - 1) / 2) * SLOT_PITCH_X, (j - (ny - 1) / 2) * SLOT_PITCH_Y, -1)
        * bd.Box(SLOT_L, SLOT_W, FLOOR_T + 2, align=MIN)
        for i in range(nx) for j in range(ny)
    ]
    tray = tray - bd.Compound(slots)
    return tray


def tray_print_pose(shape):
    """Stand the tray on its -X end: module length becomes the print height."""
    return bd.Pos(0, 0, MODULE_L / 2) * bd.Rot(0, -90, 0) * shape


def sleeve_body():
    """Slip-on joiner: U sleeve around two module ends, with a centre stop."""
    sleeve = u_channel(SLEEVE_L, SLEEVE_IN_W, SLEEVE_T, SLEEVE_T, SLEEVE_H)
    stop_h = SLEEVE_H - SLEEVE_LIFT - 2
    stops = [
        bd.Pos(0, sy * (SLEEVE_IN_W / 2 - (FIT_CLEARANCE + STOP_DEPTH) / 2), SLEEVE_LIFT)
        * bd.Box(STOP_W, FIT_CLEARANCE + STOP_DEPTH + 0.01, stop_h, align=MIN)
        for sy in (-1, 1)
    ]
    floor_stop = bd.Pos(0, 0, SLEEVE_T - 0.01) * bd.Box(STOP_W, SLEEVE_IN_W, FIT_CLEARANCE + 0.01, align=MIN)
    return sleeve + bd.Compound(stops) + floor_stop


def end_cap_body():
    """End cap: short sleeve (x from 0) closed by an end plate with a cable notch at +X."""
    cap = bd.Pos(CAP_SLEEVE_L / 2, 0, 0) * u_channel(CAP_SLEEVE_L, SLEEVE_IN_W, SLEEVE_T, SLEEVE_T, SLEEVE_H)
    plate_h = SLEEVE_LIFT + TRAY_H - CAP_TOP_GAP
    plate = bd.Pos(CAP_SLEEVE_L + CAP_PLATE_T / 2, 0, 0) * bd.Box(CAP_PLATE_T, SLEEVE_OUT_W, plate_h, align=MIN)
    bottom = [e for e in plate.edges() if abs(e.center().Z) < 1e-6]
    cap = cap + bd.chamfer(bottom, BED_CHAMFER)

    # wide cable opening: only the side strips and a low lip stay
    open_w = SLEEVE_OUT_W - 2 * CAP_SIDE_W
    z0 = SLEEVE_LIFT + CAP_LIP_H
    open_h = plate_h - z0 + CAP_OPENING_R + 1  # runs past the top, so only the bottom corners round
    plane = bd.Plane(origin=(CAP_SLEEVE_L - 1, 0, z0 + open_h / 2), x_dir=(0, 1, 0), z_dir=(1, 0, 0))
    opening = bd.extrude(
        plane * bd.RectangleRounded(open_w, open_h, CAP_OPENING_R), amount=CAP_PLATE_T + 2, dir=(1, 0, 0)
    )
    return cap - opening


def bridge_body():
    """Lateral bridge in print orientation: top plate on the bed, legs up.

    In use it is flipped: the plate rests on the two neighbouring lips and the legs hang
    inside each module, holding the LATERAL_GAP spacing; cables cross over it."""
    out_w = BRIDGE_IN_W + 2 * BRIDGE_T
    body = bd.Box(BRIDGE_LEN, out_w, BRIDGE_T + BRIDGE_LEG, align=MIN)
    body = body - bd.Pos(0, 0, BRIDGE_T) * bd.Box(BRIDGE_LEN + 2, BRIDGE_IN_W, BRIDGE_LEG + 1, align=MIN)
    bottom = [e for e in body.edges() if abs(e.center().Z) < 1e-6]
    return bd.chamfer(bottom, BED_CHAMFER)


def finish(part, label, color):
    part.label = label
    part.material = PLA()
    part.color = color
    return part


TRAY_COLOR = "#2b2b2b"
JOINER_COLOR = "#5a5a5a"


@model
def tray_module():
    """Tray module in print orientation (standing on end)."""
    tray = tray_print_pose(tray_module_body())
    # elephant-foot chamfer on the end that sits on the bed (keeps the sleeve fit)
    tray = bd.chamfer([e for e in tray.edges() if abs(e.center().Z) < 1e-6], BED_CHAMFER)
    bb = tray.bounding_box()
    assert abs(bb.min.Z) < 0.1 and abs(bb.max.Z - MODULE_L) < 0.1, (bb.min, bb.max)
    assert max(bb.size.X, bb.size.Y) <= 250
    return finish(tray, "tray_module", TRAY_COLOR)


@model
def sleeve():
    return finish(sleeve_body(), "sleeve", JOINER_COLOR)


@model
def end_cap():
    return finish(end_cap_body(), "end_cap", JOINER_COLOR)


@model
def lateral_bridge():
    return finish(bridge_body(), "lateral_bridge", JOINER_COLOR)


@model
def assembly():
    """ROW_COUNT rows of MODULE_COUNT modules (use pose): sleeves in line, caps at the row
    ends, lateral bridges between rows."""
    tray = tray_module_body()
    slv = sleeve().shape
    cap = end_cap().shape
    # bridge in use pose: flipped, plate resting on the lips at z = LIP_H
    brg = bd.Pos(0, 0, LIP_H + BRIDGE_T) * bd.Rot(180, 0, 0) * lateral_bridge().shape
    pitch = MODULE_L + STOP_W
    x0 = -(MODULE_COUNT - 1) * pitch / 2
    x_end = x0 + (MODULE_COUNT - 1) * pitch + MODULE_L / 2
    parts = []
    for r in range(ROW_COUNT):
        y = (r - (ROW_COUNT - 1) / 2) * LATERAL_PITCH
        for i in range(MODULE_COUNT):
            parts.append(finish(bd.Pos(x0 + i * pitch, y, 0) * tray, f"tray_r{r + 1}_{i + 1}", TRAY_COLOR))
        for i in range(MODULE_COUNT - 1):
            parts.append(finish(
                bd.Pos(x0 + i * pitch + pitch / 2, y, -SLEEVE_LIFT) * slv, f"sleeve_r{r + 1}_{i + 1}", JOINER_COLOR
            ))
        parts.append(finish(bd.Pos(x_end - CAP_SLEEVE_L, y, -SLEEVE_LIFT) * cap, f"cap_r{r + 1}_right", JOINER_COLOR))
        parts.append(finish(
            bd.Pos(-x_end + CAP_SLEEVE_L, y, -SLEEVE_LIFT) * bd.Rot(0, 0, 180) * cap, f"cap_r{r + 1}_left", JOINER_COLOR
        ))
        if r < ROW_COUNT - 1:
            yb = y + LATERAL_PITCH / 2
            for i in range(MODULE_COUNT):
                parts.append(finish(bd.Pos(x0 + i * pitch, yb, 0) * brg, f"bridge_r{r + 1}_{i + 1}", JOINER_COLOR))
    return bd.Compound(children=parts, label="bandeja_cabos")


if __name__ == "__main__":
    tray_module()
    sleeve()
    end_cap()
    lateral_bridge()
    assembly()
