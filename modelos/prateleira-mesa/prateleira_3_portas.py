"""Under-desk shelf, option B: three small doors side by side, each an MDF board of 150 x 210 x 3 mm
(the drawer boards on hand), hinged at the back and latched at the front, opening on its own.

Each door: two back corners (a short clamp, the end wall and a hook), a front lip gripping the board
at its ends and in the middle (where the latch lug is), and pegs that keep its device in place when
it tilts. Each clamp is locked to the board by a piece of filament through a 2 mm hole (board and
bottom jaw), both ends melted: tilted, the board would otherwise slide out of the back corners. Each door hangs on its own pair of hinge half-brackets screwed under the desk (the
neighbouring doors' brackets stand back to back): a pin on the bracket's inner face, the door's
hook over it, open downward, so the door lifts off; a tail on the hook meets a wedge on the bracket
at OPEN_DEG. The front latch: a thin post in front of the lip, with a tab turning flat on a
vertical screw under the lug.

Every part prints without supports: clamps floor-down (top jaws only TOP_JAW_D deep), brackets and
latch posts lying on their outer face (pin, wedge, ledge and flange up), the lug with a flat bottom
on the bed, the hook's tail with a 45 deg underside.

Coordinates as in prateleira_mesa.py: desk underside z = 0, y = 0 at the back edge, front -Y.

Check: cad model dfm "$ID" --process printing --technology fdm --material pla --build-volume 256x256x256
"""

import math

import build123d as bd
from cad import model

import prateleira_mesa as a
from prateleira_mesa import box, finish, yz_prism

N_DOORS = 3
B_X, B_Y, B_T = 150.0, 210.0, 3.0         # one board: along the desk, depth, thickness
X0 = 120.0              # outer face of the first hinge bracket (the run is x = 0..800)
BACK_Y = -15.0          # board back edge
BOTTOM_D = 100.0        # board bottom below the desk
OPEN_DEG = 60.0
JAW_D = 12.0            # bottom jaw under the board (carries it)
TOP_JAW_D = 3.0         # top jaw over the board: short, so it prints as a small overhang
GAP = 12.0              # door end wall to bracket face (hook and tail live here)
HOOK_T = 6.0            # hook plate thickness (X)
TAIL_W = GAP - HOOK_T - 1.0               # tail reach past the hook plate, toward the bracket
STUB_D = 8.0            # pins on the hinge brackets
STUB_CLEAR = 0.4
LUG_LEN = 17.0          # front lug, out of the lip's front face (reaches over the tab)
LUG_FLAT = 0.4          # lug cut flat on its underside (prints on the bed, sits flat on the tab)
# gravity latch: a lever hanging on a screw (axis along Y) from a post in front of the lug's tip; its
# foot sits under the lug's end. The pivot is LEVER_OFFSET to the -X side of the lug, so the board's
# weight turns the lever into a stop (closed); the foot's underside is a ramp that the rising lug pushes
# aside when the door is closed, and the lever swings back under it by its own weight.
LEVER_T = 4.0           # lever plate thickness (Y)
LEVER_GAP_Y = 1.0       # lug tip to the lever's back face
PIVOT_RISE = 14.0       # pivot above the lug centre
LEVER_OFFSET = 1.0      # pivot to the -X side of the lug centre
ARM_W = 6.0             # lever arm width (X)
FOOT_UNDER = 6.0        # foot reach under the lug's end (Y)
FOOT_X = (-5.0, 12.0)   # foot from the lug centre: under the lug, then a finger tab to +X
LEVER_HOLE_D = 4.2      # loose on a 3.5 mm screw: the axle
OPEN_LEVER_DEG = 35.0   # lever pushed aside to open (foot clear of the lug)
DEV_GAP = 1.0
CLAMP_GAP, JAW_T, SIDE_T = a.CLAMP_GAP, a.JAW_T, a.SIDE_T
PLATE_T, FLANGE_T = 4.0, 4.0              # bracket plates and desk flanges (light loads: ~2 N a pin)
FLANGE_IN, FLANGE_L = 16.0, 34.0          # desk flange: reach past the plate toward the door, depth
CORNER_W = 25.0         # back corner clamp width (the board is held at its corners only)
LIP_H, LIP_T = 10.0, 2.0                  # front lip: loose cables only (the devices sit on pegs)
FRONT_GRIP_W = (15.0, 40.0)               # front clamp jaws only at the ends and in the middle
LIP_END_CLEAR = 0.75    # board end to the lip's end walls, each side: with none, the printed lip spanning
                        # the whole 150 mm board was 1-2 mm tight (2026-12-14 fit)
POST_T, POST_W = 4.0, 16.0                # latch post plate (XZ): thickness (Y), width (X)
COLLAR_T = 8.0          # collar between post and lever (with 0.3 play): lever 4 + collar + post 4 = the 16 mm
                        # screw, so its tip ends flush with the post's front face; the pilot runs through both
LATCH_FLANGE_W = 20.0
SPACER_W, SPACER_T = 8.0, 3.0             # install spacer: bar between a door's two hinge flanges
SPACER_LIP_H, SPACER_LIP_T = 6.0, 2.5     # lip that hooks the desk's back edge
SPACER_CLEAR = 0.3      # a touch short, so it never pushes the bracket off
LOCK_HOLE_D = 2.0       # hole through each clamp's bottom jaw: drill the board through it (2 mm bit), from below
PEG_HOLE_D = 2.4        # filament hole down a device peg: 18 mm long and upright, a 2.0 hole printed too tight
LOCK_FIL_D = 1.75       # a piece of filament through board and jaw, both ends melted flat (A1 test: snug in 2.0)
LOCK_HEAD_D, LOCK_HEAD_T = 3.5, 0.8       # the melted ends (drawn only to check nothing hits them)
LOCK_IN = 7.5           # lock centre in from the board edge (past the 3 mm top jaw, inside the 12 mm bottom one)
TPL_T = 2.0             # drilling template: plate thickness
TPL_BAR_W = 10.0        # its bars (between the pads)
TPL_HOLE_D = 2.0        # pilot holes for the 3.5 mm wood screws, at the slots' centres
TPL_JOINT_CLEAR = 0.15  # jigsaw joint between its two halves
DOOR_GAP = 0.5          # between neighbouring doors' brackets (back to back)
DOOR_W = 2 * PLATE_T + 2 * GAP + 2 * SIDE_T + B_X


def dims():
    z_top = -BOTTOM_D + B_T
    zc = -BOTTOM_D + B_T / 2
    z_bed = -BOTTOM_D - CLAMP_GAP - JAW_T                  # underside of the bottom jaws: the print bed
    return dict(z_top=z_top, zc=zc, z_bed=z_bed, y_front=BACK_Y - B_Y, y_h=BACK_Y + 6.0, z_h=zc + 2.0,
                z_lug=z_bed + a.PIN_D / 2 - LUG_FLAT)


def door_x0(k):
    return X0 + k * (DOOR_W + DOOR_GAP)


def plate_x(k, side):
    """Hinge half-bracket plate of door k at its end `side` (-1 left, +1 right): x range."""
    x0 = door_x0(k)
    if side < 0:
        return x0, x0 + PLATE_T
    return x0 + DOOR_W - PLATE_T, x0 + DOOR_W


def board_x(k):
    x0 = door_x0(k) + PLATE_T + GAP + SIDE_T
    return x0, x0 + B_X


def xz_prism(pts, y0, y1):
    """A prism along Y from a polygon in (x, z)."""
    pl = bd.Plane(origin=(0, min(y0, y1), 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0))   # local (x, y) = (X, Z)
    return bd.extrude(pl * bd.Polygon(*pts, align=None), amount=abs(y1 - y0), dir=(0, 1, 0))


def clamp(x0, x1, y_edge, toward):
    """U over the board edge at y_edge: bottom jaw JAW_D deep under the board, top jaw TOP_JAW_D."""
    d = dims()
    zb, zt = -BOTTOM_D - CLAMP_GAP, d["z_top"] + CLAMP_GAP
    yw = y_edge - toward * CLAMP_GAP                          # the web's inner face: the jaws start there
    top = box(x0, x1, yw, y_edge + toward * TOP_JAW_D, zt, zt + JAW_T)
    bot = box(x0, x1, yw, y_edge + toward * JAW_D, zb - JAW_T, zb)
    web = box(x0, x1, y_edge - toward * (CLAMP_GAP + 2.5), y_edge - toward * CLAMP_GAP, zb - JAW_T, zt + JAW_T)
    return top + bot + web


def screw_slots(flange, xs, ys):
    for yy in ys:
        for dx in (-a.SLOT_ADJ, 0.0, a.SLOT_ADJ):
            flange -= bd.Pos(xs + dx, yy, -FLANGE_T - 1) * bd.Cylinder(a.SCREW_D / 2, FLANGE_T + 2, align=a.MIN)
            flange -= bd.Pos(xs + dx, yy, -FLANGE_T - 0.01) * bd.Cone(a.SCREW_HEAD_D / 2, a.SCREW_D / 2,
                                                                      (a.SCREW_HEAD_D - a.SCREW_D) / 2, align=a.MIN)
        flange -= box(xs - a.SLOT_ADJ, xs + a.SLOT_ADJ, yy - a.SCREW_D / 2, yy + a.SCREW_D / 2, -FLANGE_T - 1, 1)
    return flange


def stub_hole():
    d = dims()
    r = (STUB_D + STUB_CLEAR) / 2
    return bd.Pos(0, d["y_h"], d["z_h"]) * bd.Rot(0, 90, 0) * bd.Cylinder(r, 4000)


# ---------- back: hinge ----------
def hinge_bracket(k, side):
    """Half-bracket at end `side` of door k: plate from the desk down past the pin, the pin and the
    60 deg stop wedge on its inner face, and a desk flange reaching toward the door. It prints lying
    on its outer face."""
    d = dims()
    xp0, xp1 = plate_x(k, side)
    xin = xp1 if side < 0 else xp0                          # inner face (toward the door)
    inward = -side
    part = box(xp0, xp1, 0.0, d["y_h"] - 8.0, d["z_h"] - 8.0, 0)   # flush with the desk's back edge
    xo = xp0 if side < 0 else xp1                           # outer face
    flange = box(xo, xin + inward * FLANGE_IN, 0.0, -FLANGE_L, -FLANGE_T, 0)
    part += screw_slots(flange, xin + inward * FLANGE_IN / 2, (-9.0, -27.0))
    part += a.pin_x(xin, xin + inward * (GAP - 1.0), d["y_h"], d["z_h"], STUB_D)
    part += stop_wedge(xin, inward)
    return part


def hinge_brackets():
    return [(k, s, hinge_bracket(k, s)) for k in range(N_DOORS) for s in (-1, 1)]


def stop_wedge(xf, inward):
    """Wedge on a bracket's inner face, in the zone between the face and the hook plate, where the
    hook's tail arrives at OPEN_DEG."""
    d = dims()
    yh, zh = d["y_h"], d["z_h"]
    a0, a1 = math.radians(OPEN_DEG), math.radians(OPEN_DEG + 50)
    def at(r, ang, off=0.0):
        return (yh + r * math.cos(ang) - off * math.sin(ang), zh + r * math.sin(ang) + off * math.cos(ang))
    tail_r = 9.0
    pts = [at(5.0, a0, 2.5), at(tail_r + 3, a0, 2.5), at(tail_r + 3, a1), at(5.0, a1)]
    zone = GAP - HOOK_T - 0.5
    return yz_prism(pts, xf, xf + inward * zone)


def hook(k, side):
    """Hook at end `side` of door k: a plate in the gap, on the end wall, that hangs on the bracket's
    pin (slot open downward), and a tail behind the pin with a 45 deg underside down to the bed."""
    d = dims()
    bx0, bx1 = board_x(k)
    xe = (bx0 - SIDE_T) if side < 0 else (bx1 + SIDE_T)  # end wall outer face
    xh = xe + side * HOOK_T
    yh, zh, zb = d["y_h"], d["z_h"], d["z_bed"]
    r = (STUB_D + STUB_CLEAR) / 2
    plate = box(xe, xh, BACK_Y - JAW_D, yh + r + 2.5, zb, zh + r + 3.0)
    plate -= stub_hole() + box(-4000, 4000, yh - r, yh + r, zb - 10, zh)
    x1, x2 = xh + side * 1.2, xh + side * TAIL_W
    tail = xz_prism([(xh, zb), (x1, zb), (x2, zh - 2.5), (x2, zh + 2.5), (xh, zh + 2.5)], yh, yh + 9.0)
    tail -= stub_hole()
    return plate + tail


def lock_xy(k):
    """Rivet positions of door k: one in each back corner, one in the front middle grip (off the lug)."""
    d = dims()
    bx0, bx1 = board_x(k)
    xc = (bx0 + bx1) / 2
    return [(bx0 + CORNER_W / 2, BACK_Y - LOCK_IN), (bx1 - CORNER_W / 2, BACK_Y - LOCK_IN),
            (xc - FRONT_GRIP_W[1] / 2 + 8.0, d["y_front"] + LOCK_IN)]


def lock_hole(x, y):
    return bd.Pos(x, y, -300) * bd.Cylinder(LOCK_HOLE_D / 2, 400, align=a.MIN)


def lock_pin(x, y):
    """Filament lock in place: through the board and the bottom jaw, melted heads on both ends."""
    d = dims()
    z0, z1 = d["z_bed"], d["z_top"]
    pin = bd.Pos(x, y, z0) * bd.Cylinder(LOCK_FIL_D / 2, z1 - z0, align=a.MIN)
    pin += bd.Pos(x, y, z1) * bd.Cylinder(LOCK_HEAD_D / 2, LOCK_HEAD_T, align=a.MIN)
    pin += bd.Pos(x, y, z0 - LOCK_HEAD_T) * bd.Cylinder(LOCK_HEAD_D / 2, LOCK_HEAD_T, align=a.MIN)
    return pin


def back_corner(k, side):
    """Back corner of door k (side -1 left, +1 right): a short clamp, the end wall and the hook."""
    d = dims()
    bx0, bx1 = board_x(k)
    xe = bx0 if side < 0 else bx1
    part = clamp(min(xe, xe - side * CORNER_W), max(xe, xe - side * CORNER_W), BACK_Y, -1)
    part += box(xe, xe + side * SIDE_T, BACK_Y - JAW_D, BACK_Y + 2.5, d["z_bed"], d["z_top"] + CLAMP_GAP + JAW_T)
    part += hook(k, side)
    lx, ly = lock_xy(k)[0 if side < 0 else 1]
    return part - lock_hole(lx, ly)


def back_strip(k):
    """Both back corners of door k (two separate printed parts)."""
    return back_corner(k, -1) + back_corner(k, 1)


# ---------- front: lip and latch ----------
def fence(k):
    """Front lip of door k: a 2 mm wall LIP_H over the board, gripping the board's front edge only at
    its ends and in the middle, where the lug is (flat underside, on the bed when printing)."""
    d = dims()
    bx0, bx1 = board_x(k)
    xc = (bx0 + bx1) / 2
    yf = d["y_front"]
    we, wm = FRONT_GRIP_W
    bx0, bx1 = bx0 - LIP_END_CLEAR, bx1 + LIP_END_CLEAR       # the lip's span, with play at the board's ends
    part = clamp(bx0, bx0 + we, yf, +1) + clamp(bx1 - we, bx1, yf, +1) + clamp(xc - wm / 2, xc + wm / 2, yf, +1)
    part += box(bx0, bx1, yf - CLAMP_GAP - LIP_T, yf - CLAMP_GAP, d["z_bed"], d["z_top"] + LIP_H)
    for xe, side in ((bx0, -1), (bx1, 1)):
        part += box(xe, xe + side * SIDE_T, yf - CLAMP_GAP - LIP_T, yf + JAW_D, d["z_bed"], d["z_top"] + LIP_H)
    part += box(xc - wm / 2, xc + wm / 2, yf - CLAMP_GAP - a.FENCE_T, yf - CLAMP_GAP, d["z_bed"],
                d["z_top"] + CLAMP_GAP + JAW_T)              # the middle grip's wall carries the lug
    yl0 = yf - CLAMP_GAP - a.FENCE_T
    lug = bd.Pos(xc, yl0 - LUG_LEN / 2 + 0.01, d["z_lug"]) * bd.Rot(90, 0, 0) * bd.Cylinder(a.PIN_D / 2, LUG_LEN)
    lug -= box(xc - 10, xc + 10, yl0 + 1, yl0 - LUG_LEN - 1, d["z_bed"] - 5, d["z_bed"])
    lx, ly = lock_xy(k)[2]
    return part + lug - lock_hole(lx, ly)


def latch_geom(k):
    """Lug centre x, lip front face y, lug tip y, and the pivot (x, z) of door k's latch lever."""
    d = dims()
    bx0, bx1 = board_x(k)
    xc = (bx0 + bx1) / 2
    yl0 = d["y_front"] - CLAMP_GAP - a.FENCE_T
    yl1 = yl0 - LUG_LEN
    return xc, yl0, yl1, xc - LEVER_OFFSET, d["z_lug"] + PIVOT_RISE


def lever_y(k):
    _, _, yl1, _, _ = latch_geom(k)
    return yl1 - LEVER_GAP_Y - LEVER_T, yl1 - LEVER_GAP_Y   # lever plate front, back faces


def latch_lever(k, angle=0.0):
    """Lever of door k, turned `angle` deg about its pivot (+ swings the foot out to +X: open)."""
    d = dims()
    xc, yl0, yl1, xp, zp = latch_geom(k)
    yf, yb = lever_y(k)
    zs = d["z_bed"] - 0.3                                   # seat: 0.3 under the lug's flat underside
    hub = bd.Pos(xp, yb, zp) * bd.Rot(90, 0, 0) * bd.Cylinder(6.0, LEVER_T, align=a.MIN)
    arm = box(xp - ARM_W / 2, xp + ARM_W / 2, yf, yb, zs - 2.0, zp)
    fx0, fx1 = xc + FOOT_X[0], xc + FOOT_X[1]
    # foot section (x, z): flat seat on top, underside rising toward -X (the ramp the lug pushes)
    foot = xz_prism([(fx0, zs), (fx1, zs), (fx1, zs - 3.0), (xc + 6.0, zs - 6.0), (fx0, zs - 1.0)],
                    yf, yb + LEVER_GAP_Y + FOOT_UNDER)
    lever = hub + arm + foot
    lever -= bd.Pos(xp, yb + 1, zp) * bd.Rot(90, 0, 0) * bd.Cylinder(LEVER_HOLE_D / 2, LEVER_T + 2, align=a.MIN)
    if angle:
        piv = bd.Location((xp, 0, zp))
        lever = piv * bd.Location((0, 0, 0), (0, 1, 0), -angle) * piv.inverse() * lever
    return lever


def latch_post(k):
    """Post in front of the lever: a plate (XZ) from the desk down past the pivot, a collar behind it
    that spaces the lever and carries the screw's pilot, a stop the lever leans on when closed, and a
    desk flange reaching back over the lever. Everything stands off its back face, so it prints lying
    on its front face."""
    d = dims()
    xc, yl0, yl1, xp, zp = latch_geom(k)
    yf, yb = lever_y(k)
    y1 = yf - COLLAR_T                                       # post back face
    y0 = y1 - POST_T
    post = box(xp - POST_W / 2, xp + POST_W / 2, y0, y1, d["z_lug"] + 1.0, 0)      # down to the stop's foot
    post += bd.Pos(xp, y1 - 0.01, zp) * bd.Rot(-90, 0, 0) * bd.Cylinder(5.0, COLLAR_T - 0.3 + 0.01, align=a.MIN)
    post -= bd.Pos(xp, y0 - 1, zp) * bd.Rot(-90, 0, 0) * bd.Cylinder(1.4, POST_T + COLLAR_T + 2, align=a.MIN)  # pilot
    stop = box(xp - ARM_W / 2 - 4.0, xp - ARM_W / 2 - 0.2, y1 - 0.01, yb, d["z_lug"] + 1.0, d["z_lug"] + 7.0)
    flange = box(xp - LATCH_FLANGE_W / 2, xp + LATCH_FLANGE_W / 2, y0, y0 + FLANGE_L, -FLANGE_T, 0)
    flange = screw_slots(flange, xp, (y0 + 8.0, y0 + FLANGE_L - 8.0))
    return post + stop + flange


# ---------- install spacer ----------
def spacer_body():
    """Bar that sets the distance between the two hinge flanges of one door, with a lip hooking the
    desk's back edge. Modelled in place on door 1 (use orientation)."""
    x0 = plate_x(0, -1)[1] + FLANGE_IN
    x1 = plate_x(0, 1)[0] - FLANGE_IN
    bar = box(x0 + SPACER_CLEAR / 2, x1 - SPACER_CLEAR / 2, 0.0, -SPACER_W, -SPACER_T, 0)
    lip = box(x0 + SPACER_CLEAR / 2, x1 - SPACER_CLEAR / 2, 0.0, SPACER_LIP_T, -SPACER_T, SPACER_LIP_H)
    return bar + lip


@model
def espacador():
    """The install spacer as printed: its underside (away from the desk) on the bed, lip up (print 1)."""
    sp = spacer_body()
    bb = sp.bounding_box()
    sp = bd.Pos(-(bb.min.X + bb.max.X) / 2, -(bb.min.Y + bb.max.Y) / 2, -bb.min.Z) * sp
    return finish(sp, "espacador", a.BOLT_COLOR)


@model
def instalacao():
    """Install step: door 1's two hinge brackets on the desk underside with the spacer between them,
    against the desk's back edge (a slab of desk top above z = 0)."""
    desk = box(80, 340, 0, -120, 0, 25)
    return bd.Compound(children=[finish(desk, "tampo", "#8a6a4a", printed=False),
                                 finish(hinge_bracket(0, -1), "suporte_dobradica_1e", a.PART_COLOR),
                                 finish(hinge_bracket(0, 1), "suporte_dobradica_1d", a.PART_COLOR),
                                 finish(spacer_body(), "espacador", a.BOLT_COLOR)], label="instalacao")


# ---------- drilling template ----------
def flange_pads(k):
    """Outlines (x0, x1, y0, y1) and screw centres of door k's three desk flanges."""
    xl0, xl1 = plate_x(k, -1)
    xr0, xr1 = plate_x(k, 1)
    pads = [((xl0, xl1 + FLANGE_IN, -FLANGE_L, 0.0), [(xl1 + FLANGE_IN / 2, -9.0), (xl1 + FLANGE_IN / 2, -27.0)]),
            ((xr0 - FLANGE_IN, xr1, -FLANGE_L, 0.0), [(xr0 - FLANGE_IN / 2, -9.0), (xr0 - FLANGE_IN / 2, -27.0)])]
    xc, yl0, yl1, xp, zp = latch_geom(k)
    yf, yb = lever_y(k)
    y0 = yf - COLLAR_T - POST_T                              # latch post front face: its flange starts there
    pads.append(((xp - LATCH_FLANGE_W / 2, xp + LATCH_FLANGE_W / 2, y0, y0 + FLANGE_L),
                 [(xp, y0 + 8.0), (xp, y0 + FLANGE_L - 8.0)]))
    return pads


def template_body(k=0):
    """Drilling template of door k, in place under the desk (z = -TPL_T..0): the three flange
    outlines with pilot holes, a back bar with a lip hooking the desk's back edge, a stem to the
    latch post's pad. Its width is one door pitch, so the next door's template butts against it."""
    pads = flange_pads(k)
    x0 = door_x0(k)
    x1 = x0 + DOOR_W + DOOR_GAP
    t = None
    for (px0, px1, py0, py1), _ in pads:
        b = box(px0, px1, py0, py1, -TPL_T, 0)
        t = b if t is None else t + b
    t += box(x0, x1, 0.0, -TPL_BAR_W, -TPL_T, 0)                       # back bar, full door pitch
    t += box(x0, x1, 0.0, SPACER_LIP_T, -TPL_T, SPACER_LIP_H)         # lip on the desk's back edge
    (fx0, fx1, fy0, fy1), _ = pads[2]
    xs = (fx0 + fx1) / 2
    t += box(xs - TPL_BAR_W / 2, xs + TPL_BAR_W / 2, -TPL_BAR_W + 0.01, fy1 - 0.01, -TPL_T, 0)   # stem
    for _, holes in pads:
        for hx, hy in holes:
            t -= bd.Pos(hx, hy, -TPL_T - 1) * bd.Cylinder(TPL_HOLE_D / 2, TPL_T + 2, align=a.MIN)
    return t


def template_halves(k=0):
    """The template cut across its stem, with a jigsaw tab (round head on a neck) on the back half."""
    t = template_body(k)
    (fx0, fx1, fy0, fy1), _ = flange_pads(k)[2]
    xs = (fx0 + fx1) / 2
    yc = (-TPL_BAR_W + fy1) / 2                              # cut in the middle of the stem
    r_head, neck = 4.0, 4.0
    tab = bd.Pos(xs, yc - r_head - 1.5, -TPL_T - 1) * bd.Cylinder(r_head, TPL_T + 2, align=a.MIN) +         box(xs - neck / 2, xs + neck / 2, yc + 0.01, yc - r_head - 1.5, -TPL_T - 1, 1)
    slot = bd.Pos(xs, yc - r_head - 1.5, -TPL_T - 1) * bd.Cylinder(r_head + TPL_JOINT_CLEAR, TPL_T + 2, align=a.MIN) +         box(xs - neck / 2 - TPL_JOINT_CLEAR, xs + neck / 2 + TPL_JOINT_CLEAR, yc + 0.01, yc - r_head - 1.5, -TPL_T - 1, 1)
    # widen the stem around the joint so the slot keeps walls
    wide = box(xs - TPL_BAR_W, xs + TPL_BAR_W, yc + 3.0, yc - 2 * r_head - 6.0, -TPL_T, 0)
    t = t + wide
    back = (t & box(-4000, 4000, yc, 4000, -100, 100)) + (t & tab)
    front = (t & box(-4000, 4000, -4000, yc, -100, 100)) - slot
    return back, front


@model
def gabarito():
    """Drilling template for one door, as printed: two flat halves (lip up), print 1 per door."""
    back, front = template_halves(0)
    b = on_bed(back)
    f = on_bed(front)
    bb = b.bounding_box()
    parts = [finish(b, "gabarito_tras", a.BOLT_COLOR),
             finish(bd.Pos(bb.size.X + 6.0, 0, 0) * f, "gabarito_frente", a.BOLT_COLOR)]   # side by side
    out = bd.Compound(children=parts, label="gabarito")
    tb = out.bounding_box()
    assert tb.size.X <= 250 and tb.size.Y <= 250, "fits the A1 bed"
    return out


@model
def gabarito_no_lugar():
    """The template in place under the desk with door 1's brackets screwed through its holes."""
    back, front = template_halves(0)
    desk = box(door_x0(0) - 10, door_x0(0) + DOOR_W + 10, 0, -300, 0, 25)
    parts = [finish(desk, "tampo", "#8a6a4a", printed=False),
             finish(back, "gabarito_tras", a.BOLT_COLOR), finish(front, "gabarito_frente", a.BOLT_COLOR)]
    low = bd.Pos(0, 0, -TPL_T)                                  # brackets on the template (all 2 mm lower)
    parts += [finish(low * hinge_bracket(0, -1), "suporte_dobradica_e", a.PART_COLOR),
              finish(low * hinge_bracket(0, 1), "suporte_dobradica_d", a.PART_COLOR),
              finish(low * latch_post(0), "pilar_trava", a.PART_COLOR)]
    return bd.Compound(children=parts, label="gabarito_no_lugar")


# ---------- test kit ----------
def on_bed(shape, rot=None):
    """Turn a part to its print orientation and put its bounding box's min corner at the origin."""
    if rot is not None:
        shape = rot * shape
    bb = shape.bounding_box()
    return bd.Pos(-bb.min.X, -bb.min.Y, -bb.min.Z) * shape


def test_pieces():
    """The parts that carry a fit or a mechanism, cut short where the rest is plain plate, each in
    its print orientation."""
    d = dims()
    zh = d["z_h"]
    xc, yl0, yl1, xp, zp = latch_geom(0)
    bracket = hinge_bracket(0, 1) & box(-4000, 4000, -4000, 4000, zh - 9.0, zh + 22.0)
    front = fence(0) & box(xc - 22, xc + 22, -4000, 4000, -4000, 4000)
    post = latch_post(0) & box(-4000, 4000, -4000, 4000, -4000, zp + 12.0)
    return [("ponta_suporte_dobradica", on_bed(bracket, bd.Rot(0, 90, 0))),   # outer (+X) face down
            ("canto_com_gancho", on_bed(back_corner(0, 1))),
            ("meio_da_borda_com_pino", on_bed(front)),
            ("pe_do_pilar_da_trava", on_bed(post, bd.Rot(90, 0, 0))),        # front (-Y) face down
            ("alavanca_trava", on_bed(latch_lever(0), bd.Rot(90, 0, 0))),    # front face down
            ("pino_aparelho", on_bed(peg(0, 0)))]


@model
def teste_trinco():
    """Second test: the gravity latch (lever and the foot of its post) and the new device peg (2 mm
    filament hole). It works with the lip's middle piece from the first kit (same lug)."""
    pieces = [p for p in test_pieces() if p[0] in ("pe_do_pilar_da_trava", "alavanca_trava", "pino_aparelho")]
    parts, x = [], 0.0
    for name, shp in pieces:
        bb = shp.bounding_box()
        parts.append(finish(bd.Pos(x, 0, 0) * shp, name, a.PART_COLOR))
        x += bb.size.X + 8.0
    return bd.Compound(children=parts, label="teste_trinco")


@model
def kit_montado():
    """The test pieces put together as they work (use orientation), on door 1's board: the hinge at its
    back right corner, the latch in the middle of its front edge, a peg near the front."""
    d = dims()
    zh = d["z_h"]
    xc, yl0, yl1, xp, zp = latch_geom(0)
    bx0, bx1 = board_x(0)
    parts = [finish(board(0), "mdf", a.MDF_COLOR, printed=False),
             finish(back_corner(0, 1), "canto_com_gancho", a.PART_COLOR),
             finish(hinge_bracket(0, 1) & box(-4000, 4000, -4000, 4000, zh - 9.0, zh + 22.0),
                    "ponta_suporte_dobradica", a.BOLT_COLOR),
             finish(fence(0) & box(xc - 22, xc + 22, -4000, 4000, -4000, 4000), "meio_da_borda_com_pino", a.PART_COLOR),
             finish(latch_post(0) & box(-4000, 4000, -4000, 4000, -4000, zp + 12.0), "pe_do_pilar_da_trava",
                    a.BOLT_COLOR),
             finish(latch_lever(0), "alavanca_trava", "#e0a020")]
    px, py = pegs_xy(0)[0]
    parts.append(finish(peg(px, py), "pino_aparelho", "#e0a020"))
    return bd.Compound(children=parts, label="kit_montado")


@model
def kit_teste():
    """Test kit: hinge (bracket tip with pin and stop, a corner with its hook), board grips, latch
    (post foot with ledge, tab, the lip's middle with the lug) and a device peg, on one plate."""
    parts, x = [], 0.0
    for name, shp in test_pieces():
        bb = shp.bounding_box()
        parts.append(finish(bd.Pos(x, 0, 0) * shp, name, a.PART_COLOR))
        x += bb.size.X + 8.0
    return bd.Compound(children=parts, label="kit_teste_prateleira")


# ---------- final parts, as printed ----------
def print_parts():
    """Every printed part of option B in its print orientation: (name, quantity, shape)."""
    return [
        ("suporte_dobradica_esquerdo", N_DOORS, on_bed(hinge_bracket(0, -1), bd.Rot(0, -90, 0))),  # outer (-X) face down
        ("suporte_dobradica_direito", N_DOORS, on_bed(hinge_bracket(0, 1), bd.Rot(0, 90, 0))),     # outer (+X) face down
        ("canto_esquerdo", N_DOORS, on_bed(back_corner(0, -1))),
        ("canto_direito", N_DOORS, on_bed(back_corner(0, 1))),
        ("borda", N_DOORS, on_bed(fence(0))),
        ("pilar_trava", N_DOORS, on_bed(latch_post(0), bd.Rot(90, 0, 0))),                       # front (-Y) face down
        ("alavanca_trava", N_DOORS, on_bed(latch_lever(0), bd.Rot(90, 0, 0))),
        ("pino_aparelho", 4, on_bed(peg(0, 0))),
        ("espacador", 1, on_bed(spacer_body())),
    ]


def pack(items, width=230.0, gap=6.0):
    """Lay shapes out in rows on a plate (simple shelf packing), centred on the origin."""
    placed, x, y, row_h = [], 0.0, 0.0, 0.0
    for name, shp in items:
        bb = shp.bounding_box()
        if x > 0 and x + bb.size.X > width:
            x, y, row_h = 0.0, y + row_h + gap, 0.0
        placed.append((name, bd.Pos(x, y, 0) * shp))
        x += bb.size.X + gap
        row_h = max(row_h, bb.size.Y)
    total = bd.Compound([s for _, s in placed]).bounding_box()
    dx, dy = -(total.min.X + total.max.X) / 2, -(total.min.Y + total.max.Y) / 2
    assert total.size.X <= 250 and total.size.Y <= 250, "plate fits the A1 bed"
    return [finish(bd.Pos(dx, dy, 0) * s, n, a.PART_COLOR) for n, s in placed]


def plate(names):
    parts = {n: (q, shp) for n, q, shp in print_parts()}
    items = []
    for n in names:
        q, shp = parts[n]
        items += [(f"{n}_{i + 1}", shp) for i in range(q)]
    return pack(items)


@model
def placa_suportes():
    """Plate 1: the six hinge half-brackets."""
    return bd.Compound(children=plate(["suporte_dobradica_esquerdo", "suporte_dobradica_direito"]), label="placa_suportes")


@model
def placa_cantos_pinos():
    """Plate 2: the six back corners, the four device pegs and the install spacer."""
    return bd.Compound(children=plate(["canto_esquerdo", "canto_direito", "pino_aparelho"]), label="placa_cantos_pinos")


@model
def placa_bordas():
    """Plate 3: the three front lips."""
    return bd.Compound(children=plate(["borda"]), label="placa_bordas")


@model
def placa_uma_porta():
    """Everything for one complete door on one plate: its two hinge half-brackets, two back
    corners, the front lip, the latch post and lever, two device pegs and the install spacer."""
    parts = {n: shp for n, q, shp in print_parts()}
    names = ["borda", "suporte_dobradica_esquerdo", "suporte_dobradica_direito", "pilar_trava",
             "canto_esquerdo", "canto_direito", "alavanca_trava", "pino_aparelho", "pino_aparelho"]
    items, seen = [], {}
    for n in names:
        seen[n] = seen.get(n, 0) + 1
        items.append((f"{n}_{seen[n]}", parts[n]))
    return bd.Compound(children=pack(items, width=240.0), label="placa_uma_porta")


@model
def placa_pinos():
    """Just the four device pegs (to reprint them alone)."""
    return bd.Compound(children=plate(["pino_aparelho"]), label="placa_pinos")


@model
def placa_trava():
    """Plate 4: the three latch posts and their levers."""
    return bd.Compound(children=plate(["pilar_trava", "alavanca_trava"]), label="placa_trava")


# ---------- boards, devices, pegs ----------
def board(k):
    d = dims()
    bx0, bx1 = board_x(k)
    b = box(bx0, bx1, BACK_Y, d["y_front"], -BOTTOM_D, d["z_top"])
    for px, py in pegs_xy(k):
        b -= lock_hole(px, py)
    for lx, ly in lock_xy(k):
        b -= lock_hole(lx, ly)
    return b


def device_box(k):
    """(x0, x1, y_back, y_front, label, color) of the device on door k, or None."""
    bx0, bx1 = board_x(k)
    xc = (bx0 + bx1) / 2
    y_back = BACK_Y - TOP_JAW_D - 2.0
    if k == 0:
        return (xc - 55, xc + 55, y_back, y_back - 160, "modem", "#eeeeee")      # turned 90 deg
    if k == 1:
        return (xc - 57.5, xc + 57.5, y_back, y_back - 85, "nobreak", "#f4f4f4")
    return None


def pegs_xy(k):
    dev = device_box(k)
    if dev is None:
        return []
    x0, x1, _, yf, _, _ = dev
    y = yf - DEV_GAP - a.PEG_D / 2
    return [(x0 + 15, y), (x1 - 15, y)]


def peg(x, y):
    """Device peg: a post on the board with a 2 mm hole down its axis; a piece of filament goes
    through it and the board, both ends melted (as the clamp locks)."""
    z = dims()["z_top"]
    body = bd.Pos(x, y, z) * bd.Cylinder(a.PEG_D / 2, a.PEG_H, align=a.MIN)
    body = bd.chamfer(body.edges().group_by(bd.Axis.Z)[-1], 1.0)
    return body - bd.Pos(x, y, z - 1) * bd.Cylinder(PEG_HOLE_D / 2, a.PEG_H + 2, align=a.MIN)


def door_parts(k):
    out = [finish(board(k), f"mdf_{k + 1}", a.MDF_COLOR, printed=False),
           finish(back_corner(k, -1), f"canto_{k + 1}e", a.PART_COLOR),
           finish(back_corner(k, 1), f"canto_{k + 1}d", a.PART_COLOR),
           finish(fence(k), f"borda_{k + 1}", a.PART_COLOR)]
    for j, (px, py) in enumerate(pegs_xy(k)):
        out.append(finish(peg(px, py), f"pino_{k + 1}_{j + 1}", a.BOLT_COLOR))
    for j, (lx, ly) in enumerate(lock_xy(k)):
        out.append(finish(lock_pin(lx, ly), f"trava_filamento_{k + 1}_{j + 1}", "#e0a020", printed=False))
    dev = device_box(k)
    if dev:
        x0, x1, yb, yf, lab, col = dev
        z = dims()["z_top"]
        out.append(finish(box(x0, x1, yb, yf, z, z + 40), lab, col, printed=False))
    return out


def assembly(open_doors=()):
    d = dims()
    parts = []
    pivot = bd.Location((0, d["y_h"], d["z_h"]))
    for k in range(N_DOORS):
        dp = door_parts(k)
        if k in open_doors:
            turn = pivot * bd.Location((0, 0, 0), (1, 0, 0), OPEN_DEG) * pivot.inverse()
            dp = [finish(turn * p, p.label, p.color, printed=False) for p in dp]
        parts += dp
        parts.append(finish(latch_post(k), f"pilar_trava_{k + 1}", a.PART_COLOR))
        parts.append(finish(latch_lever(k, OPEN_LEVER_DEG if k in open_doors else 0.0), f"alavanca_{k + 1}",
                            a.BOLT_COLOR))
    for k, side, hb in hinge_brackets():
        parts.append(finish(hb, f"suporte_dobradica_{k + 1}{'e' if side < 0 else 'd'}", a.PART_COLOR))
    return parts + a.context()


@model
def tres_portas_fechadas():
    """Option B: three doors closed (modem on door 1, UPS on door 2, cables on door 3)."""
    return bd.Compound(children=assembly(), label="tres_portas_fechadas")


@model
def tres_portas_uma_aberta():
    """Option B with door 1 (the modem) tilted to its stop."""
    return bd.Compound(children=assembly(open_doors=(0,)), label="tres_portas_uma_aberta")


if __name__ == "__main__":
    tres_portas_fechadas()
    tres_portas_uma_aberta()
    espacador()
    instalacao()
    kit_teste()
    kit_montado()
    teste_trinco()
    placa_suportes()
    placa_cantos_pinos()
    placa_bordas()
    placa_trava()
    placa_pinos()
    placa_uma_porta()
    gabarito()
    gabarito_no_lugar()
