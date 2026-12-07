"""Printed under-desk rail system for cable management, FDM printed in PLA.

A low rail with a 2020 V-slot channel (same slot, lips and 45 deg V as the aluminium
profile) is screwed to the underside of the desk top, slot facing down. Trays hang from it
by a slider: a T-shaped tongue on the tray whose head rides on the lips' 45 deg V. Trays
slide in from the rail end; a quarter-turn twist clip locked in the channel at each end is
the stop that keeps them from sliding out. Segments butt end to end, aligned by two pins
of 1.75 mm filament in the side blocks, so the channel stays clear for the sliders.

Coordinates: everything is modelled in print orientation. The rail lies on its desk face
(z = 0) with the slot opening up (z = RAIL_H); in use it is flipped onto the desk. Depth d
is measured from the slot face into the rail, so a feature at depth d sits at z = RAIL_H - d.

Test kit first: two short rails (joint test), a slider test piece and three stop clips
with different preload, to tune the fit on the printer.

Check: cad model dfm "$ID" --process printing --technology fdm --material pla --build-volume 256x256x256
"""

import build123d as bd
from bd_materials import plastics
from bd_materials.processes import fdm
from cad import model

# --- V-slot 2020 channel (from the profile drawing) ---
SLOT_W = 6.2            # slot opening at the face
LIP_T = 1.8             # lip thickness at the slot edge
CHANNEL_W = 11.0        # channel width below the V
V_DEPTH = LIP_T + (CHANNEL_W - SLOT_W) / 2  # depth where the 45 deg V meets the channel wall (4.2)
CHANNEL_DEPTH = 6.5     # face to channel floor

# --- printed rail ---
RAIL_W = 20.0           # outer width; side blocks are wide enough for the joint pins
RAIL_BASE = 3.0         # desk-side base under the channel (screws go through it)
RAIL_H = CHANNEL_DEPTH + RAIL_BASE
RAIL_L = 240.0          # production segment length (fits the A1 bed)
RAIL_TEST_L = 60.0      # test segment length
BED_CHAMFER = 0.5       # elephant-foot chamfer on bed edges

# --- joint pins (1.75 mm filament cut to length) ---
PIN_D = 1.75            # filament diameter
PIN_HOLE_D = 2.0        # hole diameter (teardrop: the hole is horizontal in print)
PIN_HOLE_DEPTH = 10.0   # hole depth from each segment end
PIN_Z = 3.5             # pin height above the desk face
PIN_Y = (CHANNEL_W / 2 + RAIL_W / 2) / 2  # pin centred in each side block

# --- screws (3.5 mm countersunk wood screw, e.g. 3.5 x 16) ---
SCREW_D = 3.8           # clearance hole for a 3.5 mm screw
SCREW_HEAD_D = 7.5      # countersink diameter at the channel floor (head ~7 mm, sits flush)
ACCESS_D = 8.5          # window through the lips so the head and driver pass
SCREW_END_OFFSET = 25.0 # first/last screw distance from a segment end
SCREW_TEST_X = 0.0      # screw position on the test segment

# --- slider (T tongue on top of a tray, rides on the lips' V) ---
SLIDER_NECK_W = 5.4     # neck width through the 6.2 slot
SLIDER_V_CLEARANCE = 0.3     # horizontal clearance, head cone to the lips' V
SLIDER_WALL_CLEARANCE = 0.3  # head to channel wall, per side
SLIDER_BOTTOM_D = 5.8   # depth of the head's far end (channel floor at 6.5)
SLIDER_GAP = 0.5        # tray flange to rail face (weight stays on the V)
SLIDER_END_TAPER = 1.5  # 45 deg plan chamfer at the head ends (lead-in at joints)

# --- twist clip (quarter turn), used as the end stop ---
CLIP_STEM_D = 5.6       # stem through the slot
HEAD_HALF_L = 5.3       # head half length (across the channel when locked; channel half is 5.5)
HEAD_HALF_W = CLIP_STEM_D / 2  # head half width (passes the slot when aligned)
HEAD_BOTTOM_D = 6.0     # depth of the head's far end
KNOB_L = 24.0           # knob length (parallel to the head: shows locked/unlocked)
KNOB_W = 11.0           # knob width
KNOB_T = 4.0            # knob thickness
MARK_D = 1.6            # variant marker hole diameter
CLIP_CLAMP_T = 0.0      # thickness clamped between knob and rail (0: bare stop on the rail)
PRELOADS = (0.0, 0.2, 0.4)  # test variants: head interference on the V (1, 2, 3 marker holes)

# --- slider test piece (a short strip of tray top) ---
PIECE_L = 40.0          # along the rail
PIECE_W = 30.0          # across the rail
PIECE_T = 3.0           # flange plate thickness

# --- test assembly ---
STOP_INSET = 6.0        # stop clip distance from the outer rail ends

MIN = (bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN)
PLA = lambda: plastics.pla(process=fdm(layer_height_mm=0.2))  # noqa: E731
RAIL_COLOR = "#2b2b2b"
CLIP_COLOR = "#c8553d"
PIECE_COLOR = "#5a5a5a"
PIN_COLOR = "#d9d9d9"

assert HEAD_HALF_L < CHANNEL_W / 2, "clip head must turn inside the channel"
assert (HEAD_HALF_L**2 + HEAD_HALF_W**2) ** 0.5 > CHANNEL_W / 2, "square corners must stop the turn"
assert 2 * HEAD_HALF_W < SLOT_W, "clip head must enter the slot when aligned"
assert SLIDER_NECK_W < SLOT_W
assert PIN_Y - PIN_HOLE_D / 2 - CHANNEL_W / 2 >= 1.2, "pin hole wall to the channel"
assert RAIL_W / 2 - PIN_Y - PIN_HOLE_D / 2 >= 1.2, "pin hole wall to the outside"


def bed_chamfer(shape):
    edges = [e for e in shape.edges() if abs(e.center().Z) < 1e-6]
    return bd.chamfer(edges, BED_CHAMFER)


def rail_profile():
    """Rail cross-section (y, z): outer block minus the V-slot channel and slot."""
    half = RAIL_W / 2
    pts = [
        (-half, 0), (half, 0), (half, RAIL_H), (SLOT_W / 2, RAIL_H),
        (SLOT_W / 2, RAIL_H - LIP_T), (CHANNEL_W / 2, RAIL_H - V_DEPTH),
        (CHANNEL_W / 2, RAIL_BASE), (-CHANNEL_W / 2, RAIL_BASE),
        (-CHANNEL_W / 2, RAIL_H - V_DEPTH), (-SLOT_W / 2, RAIL_H - LIP_T),
        (-SLOT_W / 2, RAIL_H), (-half, RAIL_H),
    ]
    return bd.Polygon(*pts, align=None)


def extrude_x(face_yz, length, x0=None):
    """Extrude a (y, z) face along +X from x0 (default: centred on x = 0)."""
    x0 = -length / 2 if x0 is None else x0
    plane = bd.Plane(origin=(x0, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0))
    return bd.extrude(plane * face_yz, amount=length, dir=(1, 0, 0))  # explicit: some faces' normals point -X


def teardrop(r, y, z):
    """Teardrop (y, z) section with its 45 deg tip up, so a horizontal hole prints clean."""
    k = r / 2 ** 0.5
    return bd.Pos(y, z) * bd.Circle(r) + bd.Polygon((y - k, z + k), (y, z + r * 2 ** 0.5), (y + k, z + k), align=None)


def pin_holes(length):
    """Teardrop pin holes into both ends of a segment, one in each side block."""
    holes = []
    for sy in (-1, 1):
        face = teardrop(PIN_HOLE_D / 2, sy * PIN_Y, PIN_Z)
        holes.append(extrude_x(face, PIN_HOLE_DEPTH + 1, x0=-length / 2 - 1))
        holes.append(extrude_x(face, PIN_HOLE_DEPTH + 1, x0=length / 2 - PIN_HOLE_DEPTH))
    return bd.Compound(holes)


def screw_cut(x):
    """Through hole, countersink at the channel floor, access window through the lips."""
    hole = bd.Pos(x, 0, -1) * bd.Cylinder(SCREW_D / 2, RAIL_BASE + 2, align=MIN)
    sink_h = (SCREW_HEAD_D - SCREW_D) / 2
    sink = bd.Pos(x, 0, RAIL_BASE - sink_h) * bd.Cone(SCREW_D / 2, SCREW_HEAD_D / 2, sink_h + 0.01, align=MIN)
    window = bd.Pos(x, 0, RAIL_H - V_DEPTH) * bd.Cylinder(ACCESS_D / 2, V_DEPTH + 1, align=MIN)
    return hole + sink + window


def rail_body(length, screw_xs):
    rail = bed_chamfer(extrude_x(rail_profile(), length))
    rail = rail - pin_holes(length)
    return rail - bd.Compound([screw_cut(x) for x in screw_xs])


def rail_screw_xs(length):
    """Screws SCREW_END_OFFSET from each end, plus evenly spaced ones at most ~100 apart."""
    span = length - 2 * SCREW_END_OFFSET
    n = max(1, round(span / 100.0))
    return [-span / 2 + i * span / n for i in range(n + 1)]


def slider_body(length, z_flange):
    """Slider on a tray flange whose top face is at z_flange (print orientation, tongue up).

    At depth d the slider is at z = z_flange + SLIDER_GAP + d. The head's sides run at
    45 deg, parallel to the lips' V, so it prints without support and hangs on the V."""
    nw = SLIDER_NECK_W / 2
    wv = CHANNEL_W / 2 - SLIDER_WALL_CLEARANCE           # head half width at the walls
    v0 = SLOT_W / 2 - SLIDER_V_CLEARANCE                 # cone half width at d = LIP_T
    d_neck = LIP_T - (v0 - nw)                           # where the cone meets the neck
    d_wall = LIP_T + (wv - v0)                           # where the cone meets the walls
    zf = z_flange + SLIDER_GAP
    pts = [
        (-nw, z_flange - 0.01), (nw, z_flange - 0.01), (nw, zf + d_neck), (wv, zf + d_wall),
        (wv, zf + SLIDER_BOTTOM_D), (-wv, zf + SLIDER_BOTTOM_D), (-wv, zf + d_wall), (-nw, zf + d_neck),
    ]
    tongue = extrude_x(bd.Polygon(*pts, align=None), length)
    # plan lead-in at both ends of the head (vertical cuts: no overhang)
    c, hl = SLIDER_END_TAPER, length / 2
    plan = bd.Polygon(
        (-hl, -wv + c), (-hl + c, -wv), (hl - c, -wv), (hl, -wv + c),
        (hl, wv - c), (hl - c, wv), (-hl + c, wv), (-hl, wv - c), align=None,
    )
    keep = bd.Pos(0, 0, z_flange - 1) * bd.extrude(plan, amount=SLIDER_GAP + SLIDER_BOTTOM_D + 2)
    return tongue & keep


def slider_piece_body():
    """Strip of tray top with the slider: plate on the bed, tongue up."""
    plate = bed_chamfer(bd.Box(PIECE_L, PIECE_W, PIECE_T, align=MIN))
    return plate + slider_body(PIECE_L, PIECE_T)


def head_outline():
    """Clip head plan: HEAD_HALF_L along Y, two diagonal corners rounded so it turns one
    way only (clockwise seen from the knob); the two square corners stop it a quarter turn later."""
    rect = bd.Rectangle(2 * HEAD_HALF_W, 2 * HEAD_HALF_L)
    big = 2 * HEAD_HALF_L
    keep = (
        bd.Circle(HEAD_HALF_L)
        + bd.Pos(big / 2, big / 2) * bd.Rectangle(big, big)
        + bd.Pos(-big / 2, -big / 2) * bd.Rectangle(big, big)
    )
    return rect & keep


def twist_clip_body(preload, marks, clamp_t=CLIP_CLAMP_T):
    """Clip in print orientation: knob on the bed, stem up, head on top.

    In use the knob sits against the rail face (or under a clamped part of clamp_t); at
    depth d the clip is at z = KNOB_T + clamp_t + d. The head's 45 deg cone matches the
    lips' V, wider by `preload` so it wedges tight when turned."""
    z_face = KNOB_T + clamp_t
    knob = bd.extrude(bd.SlotOverall(KNOB_L, KNOB_W, rotation=90), amount=KNOB_T)
    knob = bed_chamfer(knob)
    holes = [
        bd.Pos((i - (marks - 1) / 2) * 2.4, KNOB_L / 2 - 3.0, -1) * bd.Cylinder(MARK_D / 2, KNOB_T + 2, align=MIN)
        for i in range(marks)
    ]
    knob = knob - bd.Compound(holes)

    # cone r(d) = SLOT_W/2 + preload + (d - LIP_T): from r = 2 to past the head's far end
    r0 = 2.0
    d0 = LIP_T + r0 - SLOT_W / 2 - preload
    cone_h = HEAD_BOTTOM_D - d0
    cone = bd.Pos(0, 0, z_face + d0) * bd.Cone(r0, r0 + cone_h, cone_h, align=MIN)
    head = bd.Pos(0, 0, z_face + d0) * bd.extrude(head_outline(), amount=cone_h)
    head = head & cone

    stem_top = z_face + d0 + 1.0
    stem = bd.Pos(0, 0, KNOB_T - 0.01) * bd.Cylinder(CLIP_STEM_D / 2, stem_top - KNOB_T + 0.01, align=MIN)
    return knob + stem + head


def finish(part, label, color, printed=True):
    part.label = label
    if printed:
        part.material = PLA()
    part.color = color
    return part


@model
def rail_test():
    """Short rail segment for the fit test (print 2 to test the pin joint)."""
    return finish(rail_body(RAIL_TEST_L, [SCREW_TEST_X]), "rail_test", RAIL_COLOR)


@model
def rail_segment():
    """Production rail segment."""
    return finish(rail_body(RAIL_L, rail_screw_xs(RAIL_L)), "rail_segment", RAIL_COLOR)


@model
def slider_piece():
    return finish(slider_piece_body(), "slider_piece", PIECE_COLOR)


@model
def clip_p0():
    return finish(twist_clip_body(PRELOADS[0], 1), "clip_p0", CLIP_COLOR)


@model
def clip_p2():
    return finish(twist_clip_body(PRELOADS[1], 2), "clip_p2", CLIP_COLOR)


@model
def clip_p4():
    return finish(twist_clip_body(PRELOADS[2], 3), "clip_p4", CLIP_COLOR)


@model
def test_assembly():
    """Test kit as mounted, in rail print orientation (slot up): two rails pinned end to
    end, the slider piece across the joint, a stop clip locked near each outer end."""
    rail = rail_test().shape
    half = RAIL_TEST_L / 2
    parts = [
        finish(bd.Pos(-half, 0, 0) * rail, "rail_a", RAIL_COLOR),
        finish(bd.Pos(half, 0, 0) * rail, "rail_b", RAIL_COLOR),
    ]
    pin_plane = bd.Plane(origin=(-PIN_HOLE_DEPTH + 1, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0))
    for sy in (-1, 1):
        rod = bd.extrude(pin_plane * (bd.Pos(sy * PIN_Y, PIN_Z) * bd.Circle(PIN_D / 2)), amount=2 * PIN_HOLE_DEPTH - 2)
        parts.append(finish(rod, f"pin_{'r' if sy > 0 else 'l'}", PIN_COLOR, printed=False))
    piece = bd.Pos(0, 0, RAIL_H + SLIDER_GAP + PIECE_T) * bd.Rot(180, 0, 0) * slider_piece().shape
    parts.append(finish(piece, "slider_piece", PIECE_COLOR))
    clip = clip_p0().shape
    for sx in (-1, 1):
        x = sx * (RAIL_TEST_L - STOP_INSET)
        placed = bd.Pos(x, 0, RAIL_H + CLIP_CLAMP_T + KNOB_T) * bd.Rot(180, 0, 0) * clip
        parts.append(finish(placed, f"stop_{'l' if sx < 0 else 'r'}", CLIP_COLOR))
    return bd.Compound(children=parts, label="trilho_teste")


@model
def test_kit_plate():
    """The whole test kit laid out on the bed in print orientation (one plate)."""
    rail = rail_test().shape
    gap = 6.0
    y_rail = RAIL_W / 2 + gap / 2
    parts = [
        finish(bd.Pos(-25, y_rail, 0) * rail, "rail_test_1", RAIL_COLOR),
        finish(bd.Pos(-25, -y_rail, 0) * rail, "rail_test_2", RAIL_COLOR),
        finish(bd.Pos(35, 0, 0) * bd.Rot(0, 0, 90) * slider_piece().shape, "slider_piece", PIECE_COLOR),
    ]
    for i, clip in enumerate((clip_p0, clip_p2, clip_p4)):
        parts.append(finish(bd.Pos(-25 + (i - 1) * (KNOB_W + gap), -y_rail - RAIL_W / 2 - gap - KNOB_L / 2, 0)
                            * clip().shape, clip.__name__, CLIP_COLOR))
    return bd.Compound(children=parts, label="trilho_kit_teste")


if __name__ == "__main__":
    rail_test()
    rail_segment()
    slider_piece()
    clip_p0()
    clip_p2()
    clip_p4()
    test_assembly()
    test_kit_plate()
