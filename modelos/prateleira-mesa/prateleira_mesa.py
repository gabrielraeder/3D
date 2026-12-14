"""Under-desk tilting shelf: a 500 x 300 x 6 mm MDF board hung under the desk top, hinged at the
back and latched at the front. Released, it tilts front-down to a 60 deg stop; a printed fence on
its front edge keeps the modem, the UPS and the cables on it.

Printed parts (PLA, FDM): two hinge brackets and two latch brackets screwed under the desk top
(3.5 x 16 mm countersunk wood screws, in slotted holes), two back corner clamps carrying the hinge
pins and the stop tails, two front fence halves clamping the front edge and carrying the latch
lugs, and two latch tabs that turn flat on a vertical screw under the lugs. No part slides in a
fitted channel: the hinge pins drop into J slots (the board comes off by lifting it), and the
brackets are screwed with the board hung in them, so it sets their positions.

Coordinates (use): desk underside at z = 0, y = 0 at the desk's back edge, front is -Y, x along
the desk from its middle (the old cable rail run was x = 0..800).

Check: cad model dfm "$ID" --process printing --technology fdm --material pla --build-volume 256x256x256
"""

import math

import build123d as bd
from bd_materials import plastics
from bd_materials.processes import fdm
from cad import model

# --- the board (bought: ready-cut MDF) ---
MDF_L, MDF_D, MDF_T = 500.0, 300.0, 6.0   # along the desk, depth, thickness
MDF_X0 = 280.0          # left end (the power strip on the beam ends at x = 260)
MDF_BACK_Y = -15.0      # back edge, 15 mm in from the desk's back edge (room for the hinges)
SHELF_BOTTOM_D = 100.0  # board bottom below the desk top
OPEN_DEG = 60.0         # tilt at the stop

# --- printed parts ---
CLAMP_GAP = 0.3         # board to clamp jaws, per side
JAW_T = 2.5             # clamp jaw thickness
JAW_D = 20.0            # clamp depth over the board
SIDE_T = 3.0            # clamp end wall (past the board's end)
FENCE_H = 40.0          # fence height above the board top
FENCE_T = 3.0           # fence wall
FENCE_SPLIT = 2         # fence printed in halves (each 250 mm)
PIN_D = 8.0             # hinge pins and latch lugs
PIN_CLEAR = 0.4         # pin to slot, across
GAP_X = 6.0             # clamp end wall to bracket plate
PLATE_T = 6.0           # bracket plate (YZ)
FLANGE_W = 26.0         # bracket flange along X, outward, screwed to the desk
FLANGE_T = 5.0
SCREW_D, SCREW_HEAD_D = 3.8, 7.5          # 3.5 mm countersunk wood screw
HUB_R = 7.0             # hub round the hinge pin
TAIL_R = 12.0           # stop tail reach from the hinge axis
LUG_OUT = 10.0          # latch lug past the bracket's outer face (the tab goes under it)
TAB_T = 4.0             # latch tab thickness; it turns flat (vertical screw), so the weight on it
TAB_W = 10.0            # only presses it down and cannot turn it
TAB_REACH = 12.0        # tab pivot behind the lug centre
PEG_D, PEG_H = 8.0, 18.0                  # pegs in front of each device (the downhill side when open)
PEG_SPIGOT_D, PEG_SPIGOT_L = 3.8, 5.0     # spigot into a 4 mm hole drilled in the board
PEG_GAP = 1.0           # peg to device
PEG_INSET = 20.0        # pegs this far in from each device's sides
MODEM_BOX = (330.0, 490.0, -40.0, -150.0)  # x0, x1, y_back, y_front of the devices on the board
UPS_BOX = (560.0, 675.0, -40.0, -125.0)
SLOT_ADJ = 3.0          # desk screw holes are slots: +-3 mm to line the brackets up with the board
STRIP_COLOR, MDF_COLOR, PART_COLOR, BOLT_COLOR = "#151515", "#b8956a", "#3a3a3a", "#c8553d"
MIN = (bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN)
PLA = lambda: plastics.pla(process=fdm(layer_height_mm=0.2))  # noqa: E731


def dims():
    z_top = -SHELF_BOTTOM_D + MDF_T
    zc = -SHELF_BOTTOM_D + MDF_T / 2                       # board mid-plane: pins and lugs
    y_front = MDF_BACK_Y - MDF_D
    return dict(z_top=z_top, zc=zc, y_front=y_front, x1=MDF_X0 + MDF_L,
                y_hinge=MDF_BACK_Y + 6.0, y_lug=y_front - FENCE_T / 2)


def finish(part, label, color, printed=True):
    part.label = label
    part.color = color
    if printed:
        part.material = PLA()
    return part


def box(x0, x1, y0, y1, z0, z1):
    return bd.Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * bd.Box(abs(x1 - x0), abs(y1 - y0), abs(z1 - z0))


def pin_x(xa, xb, y, z, d=PIN_D):
    return bd.Pos((xa + xb) / 2, y, z) * bd.Rot(0, 90, 0) * bd.Cylinder(d / 2, abs(xb - xa))


def yz_prism(poly_pts, x0, x1):
    """A prism along X from a polygon in (y, z)."""
    pl = bd.Plane(origin=(min(x0, x1), 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0))
    return bd.extrude(pl * bd.Polygon(*poly_pts, align=None), amount=abs(x1 - x0), dir=(1, 0, 0))


def clamp(x0, x1, y_edge, toward):
    """U clamp over the board edge at y_edge (toward = -1: the clamp reaches to -Y, over a back edge;
    +1: over a front edge), from x0 to x1."""
    d = dims()
    zb, zt = -SHELF_BOTTOM_D - CLAMP_GAP, d["z_top"] + CLAMP_GAP
    y_in = y_edge + toward * JAW_D
    yw = y_edge - toward * CLAMP_GAP                          # the web's inner face: the jaws start there
    top = box(x0, x1, yw, y_in, zt, zt + JAW_T)
    bot = box(x0, x1, yw, y_in, zb - JAW_T, zb)
    web = box(x0, x1, y_edge - toward * (CLAMP_GAP + 2.5), y_edge - toward * CLAMP_GAP, zb - JAW_T, zt + JAW_T)
    return top + bot + web


def hinge_corner(side):
    """Back corner clamp, side -1 = left end, +1 = right end: clamp, end wall, hub with the hinge
    pin through the bracket, and the stop tail that meets the bracket at OPEN_DEG."""
    d = dims()
    xe = MDF_X0 if side < 0 else d["x1"]
    xa, xb = xe - side * 30.0, xe + side * SIDE_T         # clamp along the board, end wall past it
    part = clamp(min(xa, xe), max(xa, xe), MDF_BACK_Y, -1)
    wall = box(xe, xb, MDF_BACK_Y - JAW_D, MDF_BACK_Y + 2.5, -SHELF_BOTTOM_D - CLAMP_GAP - JAW_T,
               d["z_top"] + CLAMP_GAP + JAW_T)
    hub = bd.Pos(xe + side * SIDE_T / 2, d["y_hinge"], d["zc"]) * bd.Rot(0, 90, 0) * bd.Cylinder(HUB_R, SIDE_T)
    tail = box(xb, xb + side * (GAP_X - 1.0), d["y_hinge"], d["y_hinge"] + TAIL_R, d["zc"] - 2.5, d["zc"] + 2.5)
    pin = pin_x(xb, xb + side * (GAP_X + PLATE_T + 1.0), d["y_hinge"], d["zc"])
    return part + wall + hub + tail + pin


def bracket_plate(side, y0, y1, z_bot):
    """Bracket plate (YZ) past the board end, from the desk down to z_bot, with its desk flange."""
    d = dims()
    xe = MDF_X0 if side < 0 else d["x1"]
    xp0 = xe + side * (SIDE_T + GAP_X)
    xp1 = xp0 + side * PLATE_T
    plate = box(xp0, xp1, y0, y1, z_bot, 0)
    flange = box(xp1 - side * 0.01, xp1 + side * FLANGE_W, y0, y1, -FLANGE_T, 0)
    for yy in (y0 + (y1 - y0) * 0.25, y0 + (y1 - y0) * 0.75):
        xs = xp1 + side * FLANGE_W * 0.55
        # slotted along X (+-SLOT_ADJ): countersunk slot = the countersunk hole swept along X
        for dx in (-SLOT_ADJ, 0.0, SLOT_ADJ):
            flange = flange - bd.Pos(xs + dx, yy, -FLANGE_T - 1) * bd.Cylinder(SCREW_D / 2, FLANGE_T + 2, align=MIN)
            flange = flange - bd.Pos(xs + dx, yy, -FLANGE_T - 0.01) * bd.Cone(SCREW_HEAD_D / 2, SCREW_D / 2,
                                                                              (SCREW_HEAD_D - SCREW_D) / 2, align=MIN)
        flange = flange - box(xs - SLOT_ADJ, xs + SLOT_ADJ, yy - SCREW_D / 2, yy + SCREW_D / 2, -FLANGE_T - 1, 1)
    return plate + flange, xp0, xp1


def hinge_bracket(side):
    """Hinge bracket: plate with a J slot (the pin goes in from the front, rises over a lip and drops
    into its seat), and a stop block the corner's tail meets at OPEN_DEG."""
    d = dims()
    y0, y1 = -1.0, d["y_hinge"] - 14.0
    part, xp0, xp1 = bracket_plate(side, y0, y1, d["zc"] - 14.0)
    r = (PIN_D + PIN_CLEAR) / 2
    yh, zc = d["y_hinge"], d["zc"]
    slot = bd.Pos(0, yh, zc) * bd.Rot(0, 90, 0) * bd.Cylinder(r, 4000)
    slot += yz_prism([(yh - r * 0.7, zc - r * 0.7), (y1 - 5, zc + 6 - r), (y1 - 5, zc + 6 + r), (yh + r * 0.7, zc + r * 0.7)],
                     -1000, 2000)                                       # entry up and to the front
    part = part - (slot & box(xp0 - side * 0.5, xp1 + side * 0.5, -50, 50, -300, 0))
    # stop: a wedge on the plate's inner face, in the tail's path from OPEN_DEG on (the tail's
    # upper face, 2.5 mm off its centre line, meets the wedge's lower face at OPEN_DEG)
    a0, a1 = math.radians(OPEN_DEG), math.radians(OPEN_DEG + 50)
    def at(r, a, off=0.0):
        return (yh + r * math.cos(a) - off * math.sin(a), zc + r * math.sin(a) + off * math.cos(a))
    pts = [at(5.0, a0, 2.5), at(TAIL_R + 3, a0, 2.5), at(TAIL_R + 3, a1), at(5.0, a1)]
    stop = yz_prism(pts, xp0, xp0 - side * (GAP_X - 0.5))
    return part + stop


def fence_half(i):
    """Front fence half i (0 left, 1 right): clamp over the front edge and a wall FENCE_H above the
    board; the outer end carries the latch lug."""
    d = dims()
    n = FENCE_SPLIT
    xa = MDF_X0 + i * MDF_L / n
    xb = xa + MDF_L / n
    yf = d["y_front"]
    part = clamp(xa, xb, yf, +1)
    wall = box(xa, xb, yf - CLAMP_GAP - FENCE_T, yf - CLAMP_GAP, -SHELF_BOTTOM_D - CLAMP_GAP - JAW_T,
               d["z_top"] + FENCE_H)
    part = part + wall
    side = -1 if i == 0 else 1
    xe = xa if side < 0 else xb
    endw = box(xe, xe + side * SIDE_T, yf - CLAMP_GAP - FENCE_T, yf + JAW_D, -SHELF_BOTTOM_D - CLAMP_GAP - JAW_T,
               d["z_top"] + CLAMP_GAP + JAW_T)
    lug = pin_x(xe + side * SIDE_T, xe + side * (SIDE_T + GAP_X + PLATE_T + LUG_OUT), d["y_lug"], d["zc"])
    return part + endw + lug


def latch_bracket(side):
    """Latch bracket: plate with a slot open at the bottom for the lug, and on its outer face a
    ledge behind the lug that carries the tab's vertical screw."""
    d = dims()
    yl, zc = d["y_lug"], d["zc"]
    part, xp0, xp1 = bracket_plate(side, yl + 26.0, yl - 14.0, zc - 16.0)
    r = (PIN_D + PIN_CLEAR) / 2
    slot = box(xp0 - side, xp1 + side, yl - r, yl + r + 1.5, zc - 40, zc) +         bd.Pos(0, yl, zc) * bd.Rot(0, 90, 0) * bd.Cylinder(r, 4000)   # +1.5: the lug moves back as it drops
    part = part - (slot & box(xp0 - side, xp1 + side, -1000, 1000, -300, 0))
    z_tab_top = zc - PIN_D / 2 - 0.3
    z_ledge = z_tab_top - TAB_T
    yp = yl + TAB_REACH
    ledge = box(xp1 - side * 0.01, xp1 + side * LUG_OUT, yl + PIN_D / 2 + 2.0, yl + 26.0, z_ledge - 12.0, z_ledge)
    xs = xp1 + side * LUG_OUT / 2
    ledge = ledge - bd.Pos(xs, yp, z_ledge - 13) * bd.Cylinder(1.4, 14, align=MIN)  # pilot: 3.5 x 16 screw through the tab
    return part + ledge, xs, yp, z_ledge


def latch_tab(side, closed=True):
    """Tab on the ledge, turning on a vertical screw: closed it reaches forward under the lug,
    open it points outward, clear of the lug's way down."""
    _, xs, yp, z_ledge = latch_bracket(side)
    d = dims()
    tab = box(-TAB_W / 2, TAB_W / 2, TAB_W / 2, -(TAB_REACH + PIN_D / 2 + 3.0), 0, TAB_T)
    tab = tab - bd.Pos(0, 0, -1) * bd.Cylinder(2.1, TAB_T + 2, align=MIN)          # 3.5 mm screw, loose
    if not closed:
        tab = bd.Rot(0, 0, side * 90) * tab                                       # outward
    return bd.Pos(xs, yp, z_ledge) * tab


def peg(x, y):
    """Round peg standing on the board, with a spigot into a 4 mm hole and a chamfered top."""
    z = dims()["z_top"]
    body = bd.Pos(x, y, z) * bd.Cylinder(PEG_D / 2, PEG_H, align=MIN)
    body = bd.chamfer(body.edges().group_by(bd.Axis.Z)[-1], 1.0)
    return body + bd.Pos(x, y, z - PEG_SPIGOT_L) * bd.Cylinder(PEG_SPIGOT_D / 2, PEG_SPIGOT_L + 0.01, align=MIN)


def peg_xy():
    """Two pegs in front of each device, PEG_GAP off its front face."""
    out = []
    for x0, x1, _, yf in (MODEM_BOX, UPS_BOX):
        y = yf - PEG_GAP - PEG_D / 2
        out += [(x0 + PEG_INSET, y), (x1 - PEG_INSET, y)]
    return out


def board():
    d = dims()
    b = box(MDF_X0, d["x1"], MDF_BACK_Y, d["y_front"], -SHELF_BOTTOM_D, d["z_top"])
    for px, py in peg_xy():                                   # 4 mm holes for the pegs
        b -= bd.Pos(px, py, -SHELF_BOTTOM_D - 1) * bd.Cylinder(2.0, MDF_T + 2, align=MIN)
    return b


def shelf_moving_parts():
    """The board and what turns with it, closed."""
    parts = [finish(board(), "mdf", MDF_COLOR, printed=False)]
    for side in (-1, 1):
        parts.append(finish(hinge_corner(side), f"canto_dobradica_{'e' if side < 0 else 'd'}", PART_COLOR))
    for i in range(FENCE_SPLIT):
        parts.append(finish(fence_half(i), f"borda_{i + 1}", PART_COLOR))
    for k, (px, py) in enumerate(peg_xy()):
        parts.append(finish(peg(px, py), f"pino_{k + 1}", BOLT_COLOR))
    return parts


def devices():
    d = dims()
    z = d["z_top"]
    out = []
    modem = box(MODEM_BOX[0], MODEM_BOX[1], MODEM_BOX[2], MODEM_BOX[3], z, z + 40)
    out.append(finish(modem, "modem", "#eeeeee", printed=False))
    for xx in (MODEM_BOX[0] - 15, MODEM_BOX[1] + 15):
        out.append(finish(box(xx - 15, xx + 15, -42, -54, z + 14, z + 26), "antena", "#eeeeee", printed=False))
    ups = box(UPS_BOX[0], UPS_BOX[1], UPS_BOX[2], UPS_BOX[3], z, z + 40)
    out.append(finish(ups, "nobreak", "#f4f4f4", printed=False))
    return out


def context():
    """Desk surroundings (not printed): frame beam and the power strip in its cradles."""
    beam = box(0, 800, -350, -370, -5, -45)
    strip = box(20, 260, -299.2, -344.2, -8.3, -88.3)
    return [finish(beam, "viga", "#1a1a1a", printed=False), finish(strip, "filtro", STRIP_COLOR, printed=False)]


def assembly(open_deg=0.0):
    d = dims()
    moving = shelf_moving_parts() + devices()
    if open_deg:
        pivot = bd.Location((0, d["y_hinge"], d["zc"]))
        turn = pivot * bd.Location((0, 0, 0), (1, 0, 0), open_deg) * pivot.inverse()
        moving = [finish(turn * p, p.label, p.color, printed=False) for p in moving]
    fixed = []
    for side in (-1, 1):
        s = "e" if side < 0 else "d"
        fixed.append(finish(hinge_bracket(side), f"suporte_dobradica_{s}", PART_COLOR))
        lb, _, _, _ = latch_bracket(side)
        fixed.append(finish(lb, f"suporte_trava_{s}", PART_COLOR))
        fixed.append(finish(latch_tab(side, closed=not open_deg), f"lingueta_{s}", BOLT_COLOR))
    return moving + fixed + context()


@model
def prateleira_fechada():
    """The shelf closed, with the modem and the UPS on it (use orientation)."""
    return bd.Compound(children=assembly(), label="prateleira_fechada")


@model
def prateleira_aberta():
    """The shelf tilted to its stop."""
    return bd.Compound(children=assembly(OPEN_DEG), label="prateleira_aberta")


if __name__ == "__main__":
    prateleira_fechada()
    prateleira_aberta()
