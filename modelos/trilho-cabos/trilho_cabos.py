"""Printed under-desk rail system for cable management, FDM printed in PLA.

A low rail with a 2020 V-slot channel (same slot, lips and 45 deg V as the aluminium
profile) is screwed to the underside of the desk top, slot facing down. Trays hang from it
by a slider: a T-shaped tongue on the tray whose head rides on the lips' 45 deg V. Trays
slide in from the rail end; a quarter-turn twist clip locked in the channel at each end is
the stop that keeps them from sliding out. Segments butt end to end (no joiner, so the
channel stays clear for the sliders); a slider piece held across the joint aligns them
while they are screwed. The power strip hangs on its side in two open cradles hung on
the desk frame beam (twist hook over it, no screws), outlets facing the trays. Material is kept to a minimum throughout.

Coordinates: everything is modelled in print orientation. The rail lies on its desk face
(z = 0) with the slot opening up (z = RAIL_H); in use it is flipped onto the desk. Depth d
is measured from the slot face into the rail, so a feature at depth d sits at z = RAIL_H - d.

Test kit (approved on the A1): two short rails (joint test), a slider test piece and two
stop clips.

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
RAIL_W = 16.0           # outer width: 2.5 mm side blocks beside the 11 mm channel (material)
RAIL_BASE = 3.0         # desk-side base under the channel (screws go through it)
RAIL_H = CHANNEL_DEPTH + RAIL_BASE
RAIL_L = 200.0          # production segment length (4 per 800 mm rail)
RAIL_TEST_L = 60.0      # test segment length
BED_CHAMFER = 0.5       # elephant-foot chamfer on bed edges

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
HEAD_HALF_L = 5.1       # head half length (across the channel when locked; channel half is 5.5)
HEAD_HALF_W = CLIP_STEM_D / 2  # head half width (passes the slot when aligned)
HEAD_BOTTOM_D = 6.0     # depth of the head's far end
KNOB_L = 24.0           # knob length (parallel to the head: shows locked/unlocked)
KNOB_W = 11.0           # knob width
KNOB_T = 4.0            # knob thickness
MARK_D = 1.6            # variant marker hole diameter
CLIP_CLAMP_T = 0.0      # thickness clamped between knob and rail (0: bare stop on the rail)
CLIP_CLEARANCE = 0.2    # head cone to the lips' V, measured across (printed test: 0.2 turns and holds)
# tests on the A1: interference 0 / 0.2 / 0.4 jammed half way; clearance 0.3 / 0.4 too loose

# --- slider test piece (a short strip of tray top) ---
PIECE_L = 40.0          # along the rail
PIECE_W = 30.0          # across the rail
PIECE_T = 3.0           # flange plate thickness

# --- test assembly ---
STOP_INSET = 6.0        # stop clip distance from the outer rail ends

# --- desk layout (measured under the desk) ---
RUN_L = 800.0           # rail run along the back edge (desk middle to the right end)
BACK_RAIL_OFFSET = 30.0 # back edge of the top to the back rail centre
RAIL_PITCH = 100.0      # back rail centre to front rail centre (= tray width at the walls; cables only)
TRAY_BOTTOM_D = 45.0    # tray bottom below the desk top (frame beam reaches 40-50)

# --- tray module (hangs from both rails by sliders on its wall tops) ---
TRAY_L = 180.0          # module length: one tray + its two stop clips fit one pair of 200 mm segments
STOP_GAP = 0.5          # tray end to the stop clip knob
TRAY_WALL = 1.6         # front/back wall thickness (4 lines: material)
TRAY_FLOOR = 2.0        # floor thickness (lattice; thinner sags under the bricks)
CORBEL_W = 6.0          # wall top widened (45 deg) to carry the slider neck
FLOOR_CHAMFER = 3.0     # 45 deg fillet-like chamfer, floor to wall (stiffness)
SLIDER_SEG_L = 40.0     # slider segment at each end of each wall
NOTCH_FLOOR_H = 10.0    # cable notch in each wall, open from the top down to this height
DIAMOND_HALF = 12.0     # floor lattice: half diagonal of each diamond (velcro fits)
LATTICE_RIB = 2.4       # floor lattice: rib width between diamonds
FLOOR_BAND = 3.0        # solid floor kept at the module ends and next to the wall chamfers
WALL_WINDOW_MARGIN = 2.0  # solid wall kept around the diamond window in each wall panel
TRAY_H = TRAY_BOTTOM_D - RAIL_H - SLIDER_GAP  # floor bottom to wall top (slider base)

# --- network tray (modem, or its UPS): wider and deeper than the cable tray ---
MODEM_L, MODEM_D, MODEM_H = 160.0, 110.0, 40.0  # Huawei modem body (antennas add 30 each side)
MODEM_ANTENNA_OUT = 30.0  # antenna hinge sticks out past each end of the body
UPS_L, UPS_D, UPS_H = 115.0, 85.0, 40.0         # modem UPS (300 g)
NET_INNER_W = 118.0     # inside width: walls outside the rails (the modem is 110 deep)
NET_WALL = 2.0          # wall thickness
NET_FLOOR = 2.4         # floor thickness (300 g UPS, modem)
NET_TOP_GAP = 22.0      # desk top to the device top: air for the top vents, under the corbels
NET_BRIDGE_T = 2.4      # bridge from the wall top to the slider, over the device
NET_END_LIP = 6.0       # lip across each open end so the device cannot slide out (two-level tray)
NET_END_RAMP = 0.8      # one-level tray: low ramp at each end (the modem slides in over it)
NET_LIP_T = 2.4         # lip thickness
NET_DIAMOND_HALF = 12.0 # floor lattice diamonds
NET_RIB = 2.6           # floor lattice rib width (a bit stiffer than the cable tray: 300 g UPS)
NET_STRUT_T = 2.4       # 45 deg strut under each bridge (instead of a solid corbel: material)
BACK_SEG_L = 15.0       # back wall: short slider segments (posts) at the ends, so the back is open
COMB_BAR_T = 2.0        # back wall grid: vertical bars, open at the top, cables drop between them
# modem ports along its back face, x from the modem centre, estimated from a photo. The modem faces
# the user (LEDs to the front, -Y): seen from the front, the button / power / fibre end is on the
# right, +X (the back view shows it mirrored, on the left)
MODEM_PORTS = {"botao": 67.0, "energia": 55.5, "usb": 42.4, "tel": 24.4,
               "lan4": 6.4, "lan3": -11.6, "lan2": -28.0, "lan1": -46.0}
COMB_BARS_X = ()                    # bars between port groups: removed (the lip holds the modem;
                                    # bars at estimated port positions could hit a plug)
FIBER_SLOT_X = (45.0, 75.0)         # slot through the back lip and floor under the power end: the
FIBER_SLOT_DEPTH = 25.0             # fibre leaves the modem's underside there and cannot be unplugged
NET_FRONT_WINDOW_X = (-55.0, 55.0)  # front wall window for the LEDs
NET_BACK_OPEN_X = (-80.0, 80.0)     # back wall opening for the plugs (its -X end at 45 deg)
# breakaway ties across the wall openings, (x at the floor band, x at the strut): printed standing,
# the strut + slider column above each opening is otherwise free for 70-100 mm and sways; |dx| is
# longer than the opening height, so they rise steeper than 45 deg. Cut them off (flush cutter)
# where a plug or the view needs it.
NET_TIES = {-1: ((55.0, 23.0), (-9.0, 23.0)), 1: ((17.0, -15.0), (-47.0, -15.0))}
NET_TIE_W = 3.0         # tie width along X (about 1.9 mm across)
NET_SOLID_X = (14.0, -28.0)  # solid bands across the floor (one diamond column left out): every
                             # layer there spans the whole width when printing standing (about 76 and 118 mm up)
NET_TIE_T = 1.6         # tie thickness (across the wall)

# --- network tray in three parts (v2): a base printed floor down + two identical side rails ---
# The one-piece tray had to print standing (180 mm tall) and was slow and shaky. Split at the
# top of the wall openings: the base's openings become notches open at the top (no bridges),
# and each side rail (wall top band, 45 deg strut, slider) prints upright, ~24 mm tall.
NET3_FRONT_WINDOW_X = (-55.0, 55.0)  # front notch for the LEDs
NET3_BACK_OPEN_X = (-75.0, 75.0)     # back notch for the plugs (button at x = 67 reachable)
JOINT_DEPTH = 6.0       # base wall top (tongue) into the groove under the side rail
JOINT_CLEARANCE = 0.2   # tongue to groove, per side (A1 tests: 0.2 is a snug fit)
JOINT_TOP_GAP = 0.3     # tongue top to groove roof
JOINT_SLEEVE_T = 1.6    # groove walls (4 lines)
JOINT_FOOT = 4.0        # 45 deg foot on the outer groove wall: the side rail prints standing on the
                        # two groove walls, so this widens its footprint (the inner side must stay
                        # clear of the modem)
JOINT_PIN_D = 2.0       # hole for a 1.75 mm filament pin (A1 test: filament pin in a 2.0 hole, snug)
NET3_POST_OUT = 2.0     # back posts (15 mm wide, beside the plug notch) thickened outward up to the
                        # joint: 15 x 2 mm posts failed in v1.6; the side rail's sleeve sits on this shoulder
# corner posts to reuse a failed v1.8 tray (only its floor and the 10 mm wall band printed): each
# post clamps the band top at a corner (pinned) and carries the tongue for a v1.9 side rail
POST_W = 15.0           # along X, centred on JOINT_PIN_X: the same part fits all 4 corners
POST_GRIP_Z = 5.6       # bottom of the post's groove walls (clear of the floor-to-wall chamfer)
POST_PIN_Z = 7.6        # pin through the old band (drill 2 mm through it, the post's hole as a guide)
# --- lower level (concept): an MDF shelf under each module that drops open like a trapdoor ---
# Hung from "hanger clips" that replace the stop clips on the joints: the same quarter-turn clip
# with an arm down the 20 mm gap between trays. Two printed cross bars per module rest on the
# hangers by end pins: open-top cradles at the back (the hinge), turning latch tabs at the front.
LOWER_TOP_D = 90.0      # MDF top below the desk: 45 mm cable trays leave ~40 mm for the UPS
MDF_X, MDF_Y, MDF_T = 150.0, 210.0, 3.0   # the drawer MDF boards (15 x 21 cm, 3 mm)
MDF_BACK_Y = -5.0       # MDF back edge (y = 0 is the desk back edge, front is -Y)
HANGER_ARM_X, HANGER_ARM_Y = 8.0, 6.0     # arm section (fits the 20 mm gap between trays)
HANGER_OFFSET = 10.0    # arm hangs from the knob end, 10 mm off the rail: clear of the modem antennas
BAR_W, BAR_H = 10.0, 8.0                  # cross bar section under the MDF
BAR_PIN_D = 6.0         # end pins of the cross bars
BLOCK_X = 28.0          # hanger foot along X: a pin from each neighbouring module enters it
JOINT_PIN_X = 82.5      # one pin at each end (+-x), inside every post: both side rails are the same part
COMB_H = 30.0           # bar height above the floor (plugs pass between the bars)
NET_BOTTOM_D = NET_TOP_GAP + MODEM_H + NET_FLOOR  # tray bottom below the desk top
NET_H = NET_BOTTOM_D - RAIL_H - SLIDER_GAP        # floor bottom to the bridge top (slider base)

# --- two-level network tray: modem on top (optional shelf), UPS on the floor ---
NET2_AIR = 5.0          # air between the UPS top and the shelf
SHELF_T = 2.4           # optional shelf thickness
SHELF_LEDGE = 4.0       # 45 deg ledge along each wall that carries the shelf
SHELF_CLEARANCE = 0.5   # shelf to wall, per side (slides in from an open end)
SHELF_LIP = 6.0         # lip across each end of the shelf
SHELF_BAND = 5.0        # solid shelf edge resting on the ledges
WALL_BAND_ABOVE = 6.0   # wall kept above the shelf (the upper cable notch starts here)
LOWER_NOTCH_TOP_W = 20.0  # lower cable notch: 45 deg sides up to a short flat top (bridge)
SHELF_LOCK_H = 1.0      # shelf lock: ridge on each ledge (mid-length) that clicks into a groove under the shelf
SHELF_LOCK_L = 3.0      # ridge base length along the tray (ramps on both sides)
SHELF_LOCK_CLEARANCE = 0.3  # groove over the ridge, per side and in depth
NET2_SHELF_TOP_D = NET_TOP_GAP + MODEM_H                 # shelf top below the desk
NET2_BOTTOM_D = NET2_SHELF_TOP_D + SHELF_T + NET2_AIR + UPS_H + NET_FLOOR
NET2_H = NET2_BOTTOM_D - RAIL_H - SLIDER_GAP
TRAY_COLOR = "#3a3a3a"

# --- power strip cradle (2 per strip, strip on its side, outlets toward the trays) ---
STRIP_L = 240.0         # power strip length (Clamper Energia 8)
STRIP_W = 80.0          # power strip width (vertical when on its side)
STRIP_T = 45.0          # power strip thickness (horizontal, face to back), measured outside
STRIP_CLEARANCE = 1.5   # per side, strip to cradle (v1 printed 41 inside for 42 drawn)
CRADLE_BAR = 4.0        # frame bar thickness
CRADLE_W = 10.0         # cradle width along the strip
CRADLE_LIP = 8.0        # front lips over the outlet face edges (outlets start ~10 mm in)
CRADLE_INSET = 15.0     # cradle distance from each strip end (keep clear of the beam brackets)
PLUG_SPACE = 60.0       # minimum strip outlet face to tray front wall (plug + cable bend)

# --- desk frame beam the cradles hang on (no screws in the desk) ---
BEAM_W = 20.0           # beam width (horizontal, across the desk)
BEAM_H = 40.0           # beam height (its bottom is 45 below the top, as measured)
BEAM_GAP = 5.0          # gap over the beam: first measured 5; the 3rd hook test showed ~1 mm more over the shim
BEAM_Y = 350.0          # back edge of the top to the beam's near (tray side) face
# twist hook (tested on the desk): a thin hook at one edge of the cradle slides in flat
# through the gap over the beam, then the cradle is turned 90 deg down about the hook bar
HOOK_T = 3.3            # hook bar height in the gap
HOOK_W = 3.3            # hook width (stands in the gap while sliding in flat; up to ~4 passes)
HOOK_CHAMFER = 0.9      # 45 deg chamfer on the bar's 4 long edges: a thicker bar that still turns
                        # in the gap (turning diameter as the tested 2.0 x 3.0 bar, ~3.6 mm)
FRAME_TOP_ABOVE_BEAM = 2.2  # cradle frame top above the beam top (the bar alone is taller)
CALCO_REACH = 4.6       # shim along the whole cradle top reaches this far above the beam top: just
                        # under the desk, so the cradle cannot lift or rock (3rd test: +1 mm possible)
CALCO_EDGE_CHAMFER = 1.5  # 45 deg off the shim's top edge on the hook side: that edge rises while
                          # the cradle turns, and would hit the desk
HOOK_LIP = 15.0         # arm down behind the beam's far face
HOOK_LIP_W = 5.0        # arm thickness at its bottom (along the bar: not limited by the gap)
HOOK_ARM_ROOT = 10.0    # arm thickness at the bar: gusset on the outer side, where a pull bends it
HOOK_CLEARANCE = 0.5    # beam's far face to the arm
BEAM_CONTACT_CLEARANCE = 0.3  # back wall to the beam's near face

# --- beam hook tests (cradle top only, printed to choose how the cradle locks on the beam) ---
TEST_STUB_U = 12.0      # cradle top bar kept in front of the back wall (handle)
TEST_STUB_DEPTH = 35.0  # back wall kept below the desk (it rests on the beam's near face)
# option B: wide bar through the gap + separate lock pushed up behind the beam
LOCK_TIP = 12.0         # bar tip past the beam's far face (carries the lock)
LOCK_CLEARANCE = 0.3    # lock plate to the beam's far face
LOCK_PLATE_T = 3.0      # lock plate thickness (against the far face)
LOCK_PLATE_H = 15.0     # lock plate height below the bar
LOCK_FLANGE_T = 3.0     # lock flange under the bar tip
LOCK_TAB_W = 4.0        # lock tab width (w, from the w = 0 face)
LOCK_NOTCH_U = 3.3      # notch in the bar tip (u)
LOCK_TAB_TOP_U = 3.0    # tab width at its top (enters the notch freely)
LOCK_TAB_ROOT_U = 3.45  # tab width at its root (wedges in the notch when pushed home)
LOCK_TAB_ABOVE = 0.8    # tab top above the bar top (stays under the desk)
# option twist: thin hook slid in flat through the gap, then the cradle turned 90 deg down
TWIST_BAR_T = 1.8       # hook bar thickness (v)
TWIST_W = 2.4           # hook width (w); diagonal 3.0 must turn inside the ~4 mm gap
TWIST_ARM = 15.0        # arm down behind the beam
TWIST_ARM_T = 3.0       # arm thickness (u)
TWIST_ARM_CLEARANCE = 0.5  # beam's far face to the arm

MIN = (bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN)
PLA = lambda: plastics.pla(process=fdm(layer_height_mm=0.2))  # noqa: E731
RAIL_COLOR = "#2b2b2b"
CLIP_COLOR = "#c8553d"
PIECE_COLOR = "#5a5a5a"
STRIP_COLOR = "#151515"
CRADLE_COLOR = "#5a5a5a"

assert HEAD_HALF_L < CHANNEL_W / 2, "clip head must turn inside the channel"
assert (HEAD_HALF_L**2 + HEAD_HALF_W**2) ** 0.5 > CHANNEL_W / 2, "square corners must stop the turn"
assert 2 * HEAD_HALF_W < SLOT_W, "clip head must enter the slot when aligned"
assert SLIDER_NECK_W < SLOT_W
assert (RAIL_W - CHANNEL_W) / 2 >= 2.4, "rail side blocks"
HOOK_TURN_D = 2 * max(((HOOK_T / 2 - HOOK_CHAMFER) ** 2 + (HOOK_W / 2) ** 2) ** 0.5,
                      ((HOOK_T / 2) ** 2 + (HOOK_W / 2 - HOOK_CHAMFER) ** 2) ** 0.5)
assert HOOK_TURN_D <= BEAM_GAP - 0.3, "the hook bar must turn inside the gap over the beam"
assert CALCO_REACH <= BEAM_GAP - 0.4, "the shims must leave room to lift the bar for the turn"
assert HOOK_LIP > BEAM_GAP - HOOK_T, "the far arm must stay hooked when the hook is pushed up to the desk"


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


def screw_cut(x):
    """Through hole, countersink at the channel floor, access window through the lips."""
    hole = bd.Pos(x, 0, -1) * bd.Cylinder(SCREW_D / 2, RAIL_BASE + 2, align=MIN)
    sink_h = (SCREW_HEAD_D - SCREW_D) / 2
    sink = bd.Pos(x, 0, RAIL_BASE - sink_h) * bd.Cone(SCREW_D / 2, SCREW_HEAD_D / 2, sink_h + 0.01, align=MIN)
    window = bd.Pos(x, 0, RAIL_H - V_DEPTH) * bd.Cylinder(ACCESS_D / 2, V_DEPTH + 1, align=MIN)
    return hole + sink + window


def rail_body(length, screw_xs):
    rail = bed_chamfer(extrude_x(rail_profile(), length))
    return rail - bd.Compound([screw_cut(x) for x in screw_xs])


def rail_screw_xs(length):
    """Screws SCREW_END_OFFSET from each end, plus evenly spaced ones at most ~150 apart."""
    span = length - 2 * SCREW_END_OFFSET
    n = max(1, round(span / 150.0))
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


def floor_lattice(length, y_max):
    """Diamond holes through the floor, staggered so neighbours keep LATTICE_RIB between them.
    The floor prints flat, so the holes are simply clipped to the open area (no solid band
    wider than FLOOR_BAND is left at the sides or the ends)."""
    h = DIAMOND_HALF
    pitch = 2 * h + LATTICE_RIB * 2 ** 0.5
    x_lim = length / 2 - FLOOR_BAND
    y_lim = y_max
    diamond = bd.Polygon((h, 0), (0, h), (-h, 0), (0, -h), align=None)
    holes = []
    n = int(length / pitch) + 2
    for i in range(-2 * n, 2 * n + 1):
        x = i * pitch / 2
        if abs(x) - h > x_lim:
            continue
        y_off = 0 if i % 2 == 0 else pitch / 2
        for j in range(-n, n + 1):
            y = j * pitch + y_off
            if abs(y) - h < y_lim:
                holes.append(bd.Pos(x, y, -1) * bd.extrude(diamond, amount=TRAY_FLOOR + 2))
    keep = bd.Pos(0, 0, -2) * bd.Box(2 * x_lim, 2 * y_lim, TRAY_FLOOR + 4, align=MIN)
    return keep & bd.Compound(holes)


def tray_wall_profile(sy):
    """Wall cross-section (y, z) at y = sy * RAIL_PITCH / 2: wall, 45 deg corbel at the top,
    45 deg chamfer to the floor on the inside."""
    yc, hw, hc = sy * RAIL_PITCH / 2, TRAY_WALL / 2, CORBEL_W / 2
    flare = hc - hw
    top, inner = TRAY_H, -sy  # inner side points to the tray centre
    pts = [
        (yc - hw, 0), (yc + hw, 0), (yc + hw, top - flare), (yc + hc, top),
        (yc - hc, top), (yc - hw, top - flare),
    ]
    wall = bd.Polygon(*pts, align=None)
    yi = yc + inner * hw
    gusset = bd.Polygon(
        (yi - inner * 0.01, TRAY_FLOOR - 0.01), (yi + inner * FLOOR_CHAMFER, TRAY_FLOOR - 0.01),
        (yi - inner * 0.01, TRAY_FLOOR + FLOOR_CHAMFER), align=None,
    )
    return wall + gusset


def tray_body():
    """Tray module in print (= use) orientation: floor on the bed, sliders on top."""
    out_w = RAIL_PITCH + TRAY_WALL
    floor = bed_chamfer(bd.Box(TRAY_L, out_w, TRAY_FLOOR, align=MIN))
    y_max = RAIL_PITCH / 2 - TRAY_WALL / 2 - FLOOR_CHAMFER - FLOOR_BAND
    floor = floor - floor_lattice(TRAY_L, y_max)
    walls = [extrude_x(tray_wall_profile(sy), TRAY_L) for sy in (-1, 1)]
    tray = floor + bd.Compound(walls)
    # cable notch in each wall between the slider segments, open from the top
    notch_l = TRAY_L - 2 * SLIDER_SEG_L
    notch = bd.Pos(0, 0, NOTCH_FLOOR_H) * bd.Box(notch_l, RAIL_PITCH + CORBEL_W + 2, TRAY_H, align=MIN)
    tray = tray - notch
    seg_x = TRAY_L / 2 - SLIDER_SEG_L / 2
    # diamond window in each wall panel under a slider (45 deg top: prints standing)
    z0 = TRAY_FLOOR + FLOOR_CHAMFER + WALL_WINDOW_MARGIN
    z1 = TRAY_H - (CORBEL_W - TRAY_WALL) / 2 - WALL_WINDOW_MARGIN
    h = min((z1 - z0) / 2, SLIDER_SEG_L / 2 - 2 * WALL_WINDOW_MARGIN)
    zc = (z0 + z1) / 2
    plane = bd.Plane(origin=(0, -(RAIL_PITCH / 2 + CORBEL_W), 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
    windows = [
        bd.extrude(plane * bd.Polygon((x + h, zc), (x, zc + h), (x - h, zc), (x, zc - h), align=None),
                   amount=RAIL_PITCH + 2 * CORBEL_W, dir=(0, 1, 0))
        for x in (-seg_x, seg_x)
    ]
    tray = tray - bd.Compound(windows)
    sliders = [
        bd.Pos(sx * seg_x, sy * RAIL_PITCH / 2, 0) * slider_body(SLIDER_SEG_L, TRAY_H)
        for sx in (-1, 1) for sy in (-1, 1)
    ]
    return tray + bd.Compound(sliders)


def cradle_dims():
    """Key u/v positions of the cradle (u from the outlet face side, v = 0 at the desk)."""
    b, c = CRADLE_BAR, STRIP_CLEARANCE
    tc, hc = STRIP_T + 2 * c, STRIP_W + 2 * c           # cavity
    hook_top = -BEAM_GAP + FRAME_TOP_ABOVE_BEAM         # top of the cradle frame (below the desk)
    v_top = hook_top - b                                # cavity top
    v_bot = v_top - hc                                  # cavity bottom
    u_back = tc + b                                     # back wall outer face
    u_beam = u_back + BEAM_CONTACT_CLEARANCE            # beam near face
    u_lip = u_beam + BEAM_W + HOOK_CLEARANCE            # lip inner face
    return dict(b=b, tc=tc, hook_top=hook_top, v_top=v_top, v_bot=v_bot,
                u_back=u_back, u_beam=u_beam, u_lip=u_lip)


def cradle_profile():
    """Cradle frame in (u, v): u from the outlet face (0) to the back, v = 0 at the desk and
    negative down. Open frame around the strip's cross-section and lips over the face edges.
    The hook over the beam is added in cradle_body (it is narrower than the frame)."""
    d = cradle_dims()
    b, tc, ht, v_top, v_bot = d["b"], d["tc"], d["hook_top"], d["v_top"], d["v_bot"]
    u_back, u_lip = d["u_back"], d["u_lip"]
    rects = [
        ((-b, v_top), (u_back, ht)),                               # top bar over the strip
        ((tc, v_bot - b), (u_back, ht)),                           # back wall (rests on the beam face)
        ((-b, v_bot - b), (u_back, v_bot)),                        # bottom bar
        ((-b, v_top - CRADLE_LIP), (0, ht)),                       # top front lip
        ((-b, v_bot - b), (0, v_bot + CRADLE_LIP)),                # bottom front lip
    ]
    frame = None
    for (u0, v0), (u1, v1) in rects:
        r = bd.Pos((u0 + u1) / 2, (v0 + v1) / 2) * bd.Rectangle(u1 - u0, v1 - v0)
        frame = r if frame is None else frame + r
    return frame  # square inner corners: chamfers there kept the strip from sliding in


def cradle_body():
    """Cradle in print orientation: frame profile flat on the bed, CRADLE_W tall, plus the
    twist hook at the w = 0 edge: a HOOK_T x HOOK_W bar over the beam and an arm down
    behind it. To fit it, slide the cradle in lying flat (hook bar standing in the gap),
    then turn it 90 deg down about the bar: the arm drops behind the beam."""
    pieces = [bd.extrude(f, amount=CRADLE_W, dir=(0, 0, 1)) for f in cradle_profile().faces()]
    body = pieces[0]
    for piece in pieces[1:]:
        body = body + piece  # faces of the profile have mixed normals: extrude each up, then fuse
    return bed_chamfer(body) + twist_hook() + calcos()


def hook_section():
    """Bar cross-section in (v, w): HOOK_T x HOOK_W, 45 deg chamfers on the 4 corners."""
    v0, v1, w1, k = -BEAM_GAP, -BEAM_GAP + HOOK_T, HOOK_W, HOOK_CHAMFER
    return bd.Polygon((v0 + k, 0), (v1 - k, 0), (v1, k), (v1, w1 - k), (v1 - k, w1), (v0 + k, w1),
                      (v0, w1 - k), (v0, k), align=None)


def twist_hook():
    """Hook bar over the beam (chamfered section, turns in the gap) plus the arm behind it,
    tapered from HOOK_ARM_ROOT at the bar to HOOK_LIP_W at its bottom (the outer side is
    free: only the width HOOK_W goes through the gap), at w = 0 .. HOOK_W."""
    d = cradle_dims()
    u0, vb, vt = d["u_lip"], -BEAM_GAP - HOOK_LIP, -BEAM_GAP + HOOK_T
    plane = bd.Plane(origin=(d["u_back"] - 0.01, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0))
    bar = bd.extrude(plane * hook_section(), amount=u0 + HOOK_ARM_ROOT - d["u_back"] + 0.01, dir=(1, 0, 0))
    arm_face = bd.Polygon((u0, vb), (u0 + HOOK_LIP_W, vb), (u0 + HOOK_ARM_ROOT, -BEAM_GAP), (u0 + HOOK_ARM_ROOT, vt),
                          (u0, vt), align=None)
    arm = bd.extrude(arm_face, amount=HOOK_W, dir=(0, 0, 1))
    top_edges = [e for e in arm.edges().filter_by(bd.Axis.X)
                 if abs(e.center().Y - vt) < 1e-6 and min(abs(e.center().Z), abs(e.center().Z - HOOK_W)) < 1e-6]
    arm = bd.chamfer(top_edges, HOOK_CHAMFER)  # same chamfer as the bar: the arm root turns in the gap too
    return bar + arm


def calcos():
    """Shim along the whole cradle top (front lip to the back wall, full width) reaching just
    under the desk; its top edge on the hook side (w = 0) is chamfered so it clears the desk
    while the cradle turns. Prints from the bed up (w is up in print): no overhang."""
    d = cradle_dims()
    v0, v1, k = d["hook_top"] - 0.01, -BEAM_GAP + CALCO_REACH, CALCO_EDGE_CHAMFER
    face = bd.Polygon((v0, 0), (v1 - k, 0), (v1, k), (v1, CRADLE_W), (v0, CRADLE_W), align=None)
    plane = bd.Plane(origin=(-d["b"], 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0))
    return bd.extrude(plane * face, amount=d["u_back"] + d["b"], dir=(1, 0, 0))


def box_uvw(u0, v0, u1, v1, w0, w1):
    """Axis-aligned block in cradle print coordinates (u = X, v = Y, w = Z)."""
    return bd.Pos((u0 + u1) / 2, (v0 + v1) / 2, w0) * bd.Box(u1 - u0, v1 - v0, w1 - w0, align=MIN)


def hook_test_stub(bar_t, bar_w, bar_u1):
    """Common part of the hook tests: a stub of the cradle's top bar and back wall (full
    CRADLE_W) and the hook bar over the beam from the back wall to bar_u1, bar_w wide."""
    d = cradle_dims()
    top = -BEAM_GAP + bar_t
    stub = box_uvw(d["u_back"] - CRADLE_BAR - TEST_STUB_U, top - CRADLE_BAR, d["u_back"], top, 0, CRADLE_W)
    wall = box_uvw(d["u_back"] - CRADLE_BAR, -TEST_STUB_DEPTH, d["u_back"], top, 0, CRADLE_W)
    bar = box_uvw(d["u_back"] - 0.01, -BEAM_GAP, bar_u1, top, 0, bar_w)
    return stub + wall + bar


def lock_dims():
    d = cradle_dims()
    u_far = d["u_beam"] + BEAM_W
    u_plate = u_far + LOCK_CLEARANCE
    u_tip = u_far + LOCK_TIP
    u_tab = (u_plate + LOCK_PLATE_T + u_tip) / 2
    return u_far, u_plate, u_tip, u_tab


def hook_b_body():
    """Option B hook: full-width bar through the gap, tip past the beam with a notch."""
    u_far, u_plate, u_tip, u_tab = lock_dims()
    hook = hook_test_stub(HOOK_T, CRADLE_W, u_tip)
    notch = box_uvw(u_tab - LOCK_NOTCH_U / 2, -BEAM_GAP - 1, u_tab + LOCK_NOTCH_U / 2, -BEAM_GAP + HOOK_T + 1,
                    -1, LOCK_TAB_W + 0.3)
    return bed_chamfer(hook - notch)


def lock_b_body():
    """Option B lock, in the same (use) coordinates: plate behind the beam, flange under the
    bar tip, tapered tab up through the notch (wedges when pushed home)."""
    u_far, u_plate, u_tip, u_tab = lock_dims()
    v_bar = -BEAM_GAP
    plate = box_uvw(u_plate, v_bar - LOCK_PLATE_H, u_plate + LOCK_PLATE_T, v_bar - 0.05, 0, CRADLE_W)
    flange = box_uvw(u_plate, v_bar - LOCK_FLANGE_T, u_tip, v_bar - 0.05, 0, CRADLE_W)
    v_top = v_bar + HOOK_T + LOCK_TAB_ABOVE
    a, b = LOCK_TAB_ROOT_U / 2, LOCK_TAB_TOP_U / 2
    tab_face = bd.Polygon((u_tab - a, v_bar - 0.1), (u_tab + a, v_bar - 0.1), (u_tab + b, v_top), (u_tab - b, v_top),
                          align=None)
    tab = bd.extrude(tab_face, amount=LOCK_TAB_W, dir=(0, 0, 1))
    return bed_chamfer(plate + flange + tab)


def hook_twist_body():
    """Twist hook: thin bar (TWIST_BAR_T x TWIST_W) at the w = 0 edge with an arm down behind
    the beam; slid in flat through the gap, then the cradle is turned 90 deg about the bar."""
    d = cradle_dims()
    u_arm = d["u_beam"] + BEAM_W + TWIST_ARM_CLEARANCE
    hook = hook_test_stub(TWIST_BAR_T, TWIST_W, u_arm + TWIST_ARM_T)
    arm = box_uvw(u_arm, -BEAM_GAP - TWIST_ARM, u_arm + TWIST_ARM_T, -BEAM_GAP + TWIST_BAR_T, 0, TWIST_W)
    return bed_chamfer(hook + arm)


def lattice_holes(length, y_max, half, rib, floor_t, band, whole_x=False, solid_x=()):
    """Diamond holes through a floor, clipped to |x| < length/2 - band and |y| < y_max.
    whole_x: keep only diamonds whole in X (a part printed standing on an X end would get
    flat ceilings where a diamond is cut across X).
    solid_x: leave out the column of diamonds nearest each of these x (a solid zigzag band
    across the floor, every layer across it whole when printed standing)."""
    pitch = 2 * half + rib * 2 ** 0.5
    x_lim = length / 2 - band
    diamond = bd.Polygon((half, 0), (0, half), (-half, 0), (0, -half), align=None)
    holes = []
    n = int(length / pitch) + 2
    for i in range(-2 * n, 2 * n + 1):
        x = i * pitch / 2
        if abs(x) - half > x_lim or (whole_x and abs(x) + half > x_lim):
            continue
        if any(abs(x - xs) < pitch / 4 for xs in solid_x):
            continue
        y_off = 0 if i % 2 == 0 else pitch / 2
        for j in range(-n, n + 1):
            y = j * pitch + y_off
            if abs(y) - half < y_max:
                holes.append(bd.Pos(x, y, -1) * bd.extrude(diamond, amount=floor_t + 2))
    keep = bd.Pos(0, 0, -2) * bd.Box(2 * x_lim, 2 * y_max, floor_t + 4, align=MIN)
    return keep & bd.Compound(holes)


def net_geom():
    """Shared numbers of the one-level network tray (use orientation, floor at z = 0)."""
    yi = NET_INNER_W / 2                                # wall inner face
    y_in = RAIL_PITCH / 2 - CORBEL_W / 2                # strut top, inner edge
    drop = yi - y_in + 0.2
    zb = NET_H - NET_BRIDGE_T
    return dict(L=TRAY_L, H=NET_H, yi=yi, yw=yi + NET_WALL / 2, out_w=NET_INNER_W + 2 * NET_WALL,
                y_in=y_in, drop=drop, zb=zb, z_top=zb - drop - 2.0)


def net_floor_walls(wall_h, **lattice):
    """Lattice floor, both walls up to wall_h, floor-to-wall chamfers and the end ramps."""
    g = net_geom()
    L, yi, yw, out_w = g["L"], g["yi"], g["yw"], g["out_w"]
    floor = bd.Box(L, out_w, NET_FLOOR, align=MIN)
    tray = floor - lattice_holes(L, yi - FLOOR_CHAMFER - FLOOR_BAND, NET_DIAMOND_HALF, NET_RIB,
                                 NET_FLOOR, FLOOR_BAND + NET_LIP_T, **lattice)
    for sy in (-1, 1):
        tray = tray + bd.Pos(0, sy * yw, 0) * bd.Box(L, NET_WALL, wall_h, align=MIN)
        c = bd.Polygon((sy * yi, NET_FLOOR - 0.01), (sy * (yi - FLOOR_CHAMFER), NET_FLOOR - 0.01),
                       (sy * yi, NET_FLOOR + FLOOR_CHAMFER), align=None)
        tray = tray + extrude_x(c, L)
    # end ramps: the modem slides in along X (the struts stop it from going in from the top), so
    # the ends only have a low ramp it rides over; 45 deg sides (they print either way up)
    r = NET_END_RAMP
    plane_xz = bd.Plane(origin=(0, -out_w / 2, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0))  # local (x, y) = (X, Z)
    for sx in (-1, 1):
        xe = sx * (L / 2 - NET_LIP_T)
        ramp = bd.Polygon((xe - r - 0.05, NET_FLOOR - 0.01), (xe, NET_FLOOR + r), (xe + r + 0.05, NET_FLOOR - 0.01),
                          align=None)  # run a touch longer than the rise: over 45 deg when printed standing
        tray = tray + bd.extrude(plane_xz * ramp, amount=out_w, dir=(0, 1, 0))
    return tray


def net_strut_slider(sy):
    """Bridge with its hollow 45 deg strut from the wall to the slider, and the slider, full length."""
    g = net_geom()
    L, H, yi, y_in, drop, zb = g["L"], g["H"], g["yi"], g["y_in"], g["drop"], g["zb"]
    k = NET_STRUT_T * 2 ** 0.5
    face = bd.Polygon((sy * (yi + 0.01), zb - drop), (sy * y_in, zb), (sy * y_in, H), (sy * (yi + 0.01), H),
                      align=None)
    if drop > k + 1:
        face = face - bd.Polygon((sy * (yi + 0.02), zb - drop + k), (sy * (yi + 0.02), zb + 0.01),
                                 (sy * (y_in + k), zb + 0.01), align=None)
    return extrude_x(face, L) + bd.Pos(0, sy * RAIL_PITCH / 2, 0) * slider_body(L, H)


def net_fibre_slot(tray):
    """Fibre slot through the floor at the +X end, open to that end only (the modem slides in with
    its fibre hanging through it); the back strip (wall band, chamfer, floor band) stays whole so
    the corner is not held by a thin bar alone. Its -X end at 45 deg in plan (a ceiling when standing)."""
    g = net_geom()
    L, yi = g["L"], g["yi"]
    fx0, fx1 = FIBER_SLOT_X
    y0 = yi - FIBER_SLOT_DEPTH
    y1 = yi - FLOOR_CHAMFER - FLOOR_BAND
    band = 3.0
    xb = fx0 - band - (yi - (y0 - band))
    frame = bd.Polygon((L / 2, y0 - band), (L / 2, yi), (xb, yi), (fx0 - band, y0 - band), align=None)
    tray = tray + bd.extrude(frame, amount=NET_FLOOR)
    slot = bd.Polygon((L / 2 + 1, y0), (L / 2 + 1, y1), (fx0 - (y1 - y0), y1), (fx0, y0), align=None)
    return tray - bd.Pos(0, 0, -1) * bd.extrude(slot, amount=NET_FLOOR + NET_END_RAMP + 2)


def wall_cut(sy, poly, extra=1.0):
    """A cut through the wall at sy from a polygon in local (X, Z)."""
    yw = net_geom()["yw"]
    pl = bd.Plane(origin=(0, sy * yw - NET_WALL / 2 - extra, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
    return bd.extrude(pl * poly, amount=NET_WALL + 2 * extra, dir=(0, 1, 0))


def net_tray_body():
    """Network tray (one level, the modem), modelled in use orientation (floor at z = 0).

    Printed STANDING on its +X end (the power / fibre end): the first version, printed floor
    down, had thin free-standing posts carrying the struts and sliders, and failed. Here the
    walls, the 45 deg struts with their bridges and the sliders run the full length, so the
    tray is one stiff U; standing on end, all of them are profiles in the layer plane.
    Openings in the walls get a 45 deg end on the -X side (their ceiling when printing).
    Front wall (-Y): a window for the LEDs. Back wall (+Y): a long opening for the plugs.
    Fibre slot through the floor at the +X end, open to that end."""
    g = net_geom()
    yw, z_top = g["yw"], g["z_top"]
    tray = net_floor_walls(g["H"], whole_x=True, solid_x=NET_SOLID_X)
    for sy in (-1, 1):
        tray = tray + net_strut_slider(sy)
    # wall openings, below the struts: square end at +X, 45 deg end at -X
    def opening(x_lo, x_hi, z0, z1):
        h = z1 - z0
        return bd.Polygon((x_hi, z0), (x_hi, z1), (x_lo + h, z1), (x_lo, z0), align=None)
    for sy, (x_lo, x_hi) in ((-1, NET_FRONT_WINDOW_X), (1, NET_BACK_OPEN_X)):
        tray = tray - wall_cut(sy, opening(x_lo, x_hi, NOTCH_FLOOR_H, z_top))
    for sy, ties in NET_TIES.items():
        pl = bd.Plane(origin=(0, sy * yw - NET_TIE_T / 2, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
        for xf, xp in ties:
            k = (xp - xf) / (z_top - NOTCH_FLOOR_H)         # dx per dz along the tie
            za, zt = NOTCH_FLOOR_H - 1.0, z_top + 1.0        # 1 mm into the band and the wall above
            xa, xt = xf + k * (za - NOTCH_FLOOR_H), xf + k * (zt - NOTCH_FLOOR_H)
            w = NET_TIE_W / 2
            tie = bd.Polygon((xa - w, za), (xa + w, za), (xt + w, zt), (xt - w, zt), align=None)
            tray = tray + bd.extrude(pl * tie, amount=NET_TIE_T, dir=(0, 1, 0))
    return bed_chamfer(net_fibre_slot(tray))


def joint_pin_holes(z_pin):
    """Teardrop holes (tip up) across both walls at +-JOINT_PIN_X, for the filament pins."""
    r = JOINT_PIN_D / 2
    span = NET_INNER_W + 2 * (NET_WALL + JOINT_CLEARANCE + JOINT_SLEEVE_T) + 4
    pl = bd.Plane(origin=(0, -span / 2, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0))   # local (x, y) = (X, Z)
    return bd.Compound([bd.extrude(pl * teardrop(r, sx * JOINT_PIN_X, z_pin), amount=span, dir=(0, 1, 0))
                        for sx in (-1, 1)])


def net3_base_body():
    """Three-part network tray, the base: floor and walls up to the joint, printed floor down.
    The LED window (front) and the plug opening (back) are notches open at the top, so nothing
    bridges; the wall left at the ends (posts) carries the tongue that goes into the side rail."""
    g = net_geom()
    z_top = g["z_top"]
    wall_h = z_top + JOINT_DEPTH
    tray = net_floor_walls(wall_h)
    for sy, (x_lo, x_hi) in ((-1, NET3_FRONT_WINDOW_X), (1, NET3_BACK_OPEN_X)):
        notch = bd.Polygon((x_lo, NOTCH_FLOOR_H), (x_hi, NOTCH_FLOOR_H), (x_hi, wall_h + 1), (x_lo, wall_h + 1),
                           align=None)
        tray = tray - wall_cut(sy, notch)
        yo = sy * (g["yi"] + NET_WALL + NET3_POST_OUT / 2)
        for x0, x1 in (((-g["L"] / 2, x_lo), (x_hi, g["L"] / 2)) if sy > 0 else ()):  # the narrow back posts
            tray = tray + bd.Pos((x0 + x1) / 2, yo, 0) * bd.Box(x1 - x0, NET3_POST_OUT, z_top, align=MIN)
    tray = net_fibre_slot(tray) - joint_pin_holes(z_top + JOINT_DEPTH / 2)
    return bed_chamfer(tray)


def net3_rail_body(length=TRAY_L, pins=True):
    """Three-part network tray, one side rail (the +Y one; the front one is the same part turned
    180 deg): wall top band, 45 deg strut and bridge, slider, and under it a sleeve with the
    groove the base wall goes into. Modelled in tray coordinates; printed upright, groove down."""
    g = net_geom()
    H, yi, yw, z_top = g["H"], g["yi"], g["yw"], g["z_top"]
    gy0 = yi - JOINT_CLEARANCE                            # groove, inner side
    gy1 = yi + NET_WALL + JOINT_CLEARANCE                 # groove, outer side
    groove_top = z_top + JOINT_DEPTH + JOINT_TOP_GAP
    rail = bd.Pos(0, yw, z_top) * bd.Box(length, NET_WALL, H - z_top, align=MIN)
    sleeve = bd.Pos(0, (gy0 + gy1) / 2, z_top) * bd.Box(length, gy1 - gy0 + 2 * JOINT_SLEEVE_T,
                                                         groove_top - z_top + JOINT_SLEEVE_T, align=MIN)
    yo = gy1 + JOINT_SLEEVE_T                             # outer face of the groove's outer wall
    foot = bd.Polygon((yo - 0.01, z_top), (yo + JOINT_FOOT, z_top), (yo + JOINT_FOOT, z_top + 1.0),
                      (yo - 0.01, z_top + JOINT_FOOT + 1.01), align=None)  # 1 mm upright edge: no knife edge
    rail = rail + sleeve + extrude_x(foot, length) + net_strut_slider(1)
    if length != TRAY_L:
        rail = rail & bd.Box(length, 400, 400)
    rail = rail - bd.Pos(0, (gy0 + gy1) / 2, z_top - 1) * bd.Box(length + 2, gy1 - gy0, groove_top - z_top + 1,
                                                                 align=MIN)
    if pins:
        rail = rail - joint_pin_holes(z_top + JOINT_DEPTH / 2)
    return rail


def corner_post_body():
    """Corner post for the +Y wall at +X (tray coordinates; the other corners use the same part
    turned): groove over the old 10 mm wall band, a post up to the joint, the tongue for the side
    rail, and the two pin holes. A constant profile along X, printed lying on its X face."""
    g = net_geom()
    yi, z_top = g["yi"], g["z_top"]
    gy0, gy1 = yi - JOINT_CLEARANCE, yi + NET_WALL + JOINT_CLEARANCE
    y_in, y_out = gy0 - JOINT_SLEEVE_T, yi + NET_WALL + NET3_POST_OUT
    roof = NOTCH_FLOOR_H + JOINT_TOP_GAP
    prof = (bd.Polygon((y_in, POST_GRIP_Z), (y_out, POST_GRIP_Z), (y_out, z_top), (yi + NET_WALL, z_top),
                       (yi + NET_WALL, z_top + JOINT_DEPTH), (yi, z_top + JOINT_DEPTH), (yi, roof + JOINT_SLEEVE_T),
                       (y_in, roof + JOINT_SLEEVE_T), align=None)
            - bd.Polygon((gy0, POST_GRIP_Z - 1), (gy1, POST_GRIP_Z - 1), (gy1, roof), (gy0, roof), align=None))
    post = extrude_x(prof, POST_W, x0=JOINT_PIN_X - POST_W / 2)
    # pin holes along Y, teardrop tip towards +X (up when the post lies on its -X face)
    pl = bd.Plane(origin=(0, y_in - 1, 0), x_dir=(0, 0, 1), z_dir=(0, 1, 0))   # local (x, y) = (Z, X)
    r = JOINT_PIN_D / 2
    for z in (POST_PIN_Z, z_top + JOINT_DEPTH / 2):
        post = post - bd.extrude(pl * teardrop(r, z, JOINT_PIN_X), amount=y_out - y_in + 2, dir=(0, 1, 0))
    return post


def old_base_body():
    """What is left of the failed v1.8 tray, cut down to its wall band (for the fit checks)."""
    return net_fibre_slot(net_floor_walls(NOTCH_FLOOR_H, whole_x=True, solid_x=NET_SOLID_X))


def corner_posts(z0=0.0):
    """The 4 corner posts in place: the part, turned 180 deg for the front wall, slid to each end."""
    p = corner_post_body()
    out = []
    for sy in (1, -1):
        for sx in (1, -1):
            q = p if sy > 0 else bd.Rot(0, 0, 180) * p             # front: x -> -x, y -> -y
            dx = sx * JOINT_PIN_X - sy * JOINT_PIN_X                 # slide along X to the corner
            out.append(bd.Pos(dx, 0, z0) * q)
    return out


def comb_bar_xs():
    """x of the back grid bars, inside the back opening."""
    back_open = TRAY_L - 2 * BACK_SEG_L
    return [x for x in COMB_BARS_X if abs(x) + COMB_BAR_T / 2 < back_open / 2]


def net2_dims():
    z_shelf_bot = NET2_BOTTOM_D - NET2_SHELF_TOP_D - SHELF_T  # in tray coordinates (floor bottom = 0)
    z_band0 = z_shelf_bot - SHELF_LEDGE - 2.0
    z_band1 = z_shelf_bot + SHELF_T + WALL_BAND_ABOVE
    return z_shelf_bot, z_band0, z_band1


def net2_tray_body():
    """Two-level network tray (print = use orientation, floor on the bed): walls outside
    the rails, bridges + struts to the sliders at the ends, a 45 deg ledge along each wall
    for the optional shelf, an upper cable notch open from the top and a lower one with
    45 deg sides, diamond windows in the wall panels, open ends with a low lip."""
    H = NET2_H
    yw, yi = NET_INNER_W / 2 + NET_WALL / 2, NET_INNER_W / 2
    out_w = NET_INNER_W + 2 * NET_WALL
    z_shelf_bot, z_band0, z_band1 = net2_dims()
    floor = bed_chamfer(bd.Box(TRAY_L, out_w, NET_FLOOR, align=MIN))
    floor = floor - lattice_holes(TRAY_L, yi - FLOOR_CHAMFER - FLOOR_BAND, NET_DIAMOND_HALF, NET_RIB,
                                  NET_FLOOR, FLOOR_BAND + NET_LIP_T)
    tray = floor
    for sy in (-1, 1):
        tray = tray + bd.Pos(0, sy * yw, 0) * bd.Box(TRAY_L, NET_WALL, H, align=MIN)
        g = bd.Polygon((sy * yi, NET_FLOOR - 0.01), (sy * (yi - FLOOR_CHAMFER), NET_FLOOR - 0.01),
                       (sy * yi, NET_FLOOR + FLOOR_CHAMFER), align=None)
        tray = tray + extrude_x(g, TRAY_L)
        # 45 deg ledge (a touch steeper) with a 0.8 mm flat at its tip: no knife edge
        ledge = bd.Polygon((sy * (yi + 0.01), z_shelf_bot - 0.8 - SHELF_LEDGE - 0.2), (sy * (yi - SHELF_LEDGE), z_shelf_bot - 0.8),
                           (sy * (yi - SHELF_LEDGE), z_shelf_bot), (sy * (yi + 0.01), z_shelf_bot), align=None)
        tray = tray + extrude_x(ledge, TRAY_L)
        # lock ridge on the ledge top, at mid-length: a low roof shape across the ledge
        a = SHELF_LOCK_L / 2
        plane_r = bd.Plane(origin=(0, sy * (yi - SHELF_LEDGE + 0.5), 0), x_dir=(-sy, 0, 0), z_dir=(0, sy, 0))  # local y = +Z on both sides
        roof = bd.Polygon((-a, z_shelf_bot - 0.01), (a, z_shelf_bot - 0.01), (0, z_shelf_bot + SHELF_LOCK_H), align=None)
        tray = tray + bd.extrude(plane_r * roof, amount=SHELF_LEDGE - 0.5, dir=(0, sy, 0))
    for sx in (-1, 1):
        tray = tray + bd.Pos(sx * (TRAY_L / 2 - NET_LIP_T / 2), 0, 0) * bd.Box(NET_LIP_T, out_w, NET_FLOOR + NET_END_LIP,
                                                                           align=MIN)
    notch_l = TRAY_L - 2 * SLIDER_SEG_L
    tray = tray - bd.Pos(0, 0, z_band1) * bd.Box(notch_l, out_w + 2, H, align=MIN)      # upper notch
    z0 = NOTCH_FLOOR_H                                                               # lower notch
    bw = min(notch_l, LOWER_NOTCH_TOP_W + 2 * (z_band0 - z0))
    tw = bw - 2 * (z_band0 - z0)
    plane = bd.Plane(origin=(0, -(out_w / 2 + 1), 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
    lower = bd.Polygon((-bw / 2, z0), (bw / 2, z0), (tw / 2, z_band0), (-tw / 2, z_band0), align=None)
    tray = tray - bd.extrude(plane * lower, amount=out_w + 2, dir=(0, 1, 0))
    # bridges with struts and sliders at the ends
    seg_x = TRAY_L / 2 - SLIDER_SEG_L / 2
    y_in = RAIL_PITCH / 2 - CORBEL_W / 2
    drop = yi - y_in + 0.2
    zb = H - NET_BRIDGE_T
    k = NET_STRUT_T * 2 ** 0.5
    for sy in (-1, 1):
        face = bd.Polygon((sy * (yi + 0.01), zb - drop), (sy * y_in, zb), (sy * y_in, H), (sy * (yi + 0.01), H),
                          align=None)
        if drop > k + 1:
            face = face - bd.Polygon((sy * (yi + 0.02), zb - drop + k), (sy * (yi + 0.02), zb + 0.01),
                                     (sy * (y_in + k), zb + 0.01), align=None)
        for sx in (-1, 1):
            tray = tray + bd.Pos(sx * seg_x, 0, 0) * extrude_x(face, SLIDER_SEG_L)
            tray = tray + bd.Pos(sx * seg_x, sy * RAIL_PITCH / 2, 0) * slider_body(SLIDER_SEG_L, H)
    # diamond windows in the wall panels under the bridges: one below the ledge, one above
    for za, zz in ((NET_FLOOR + FLOOR_CHAMFER + WALL_WINDOW_MARGIN, z_band0 - WALL_WINDOW_MARGIN),
                   (z_band1 + WALL_WINDOW_MARGIN, zb - drop - WALL_WINDOW_MARGIN)):
        h = min((zz - za) / 2, SLIDER_SEG_L / 2 - 2 * WALL_WINDOW_MARGIN)
        if h < 4:
            continue
        zc = (za + zz) / 2
        for x in (-seg_x, seg_x):
            win = bd.Polygon((x + h, zc), (x, zc + h), (x - h, zc), (x, zc - h), align=None)
            tray = tray - bd.extrude(plane * win, amount=out_w + 2, dir=(0, 1, 0))
    return tray


def shelf_body():
    """Optional shelf (print plate down, lips up): slides in from an open end of the
    two-level tray onto its ledges; lattice floor, solid edges, a low lip at each end."""
    w = NET_INNER_W - 2 * SHELF_CLEARANCE
    plate = bed_chamfer(bd.Box(TRAY_L, w, SHELF_T, align=MIN))
    plate = plate - lattice_holes(TRAY_L, w / 2 - SHELF_BAND, NET_DIAMOND_HALF, NET_RIB, SHELF_T, SHELF_BAND + NET_LIP_T)
    for sx in (-1, 1):
        plate = plate + bd.Pos(sx * (TRAY_L / 2 - NET_LIP_T / 2), 0, SHELF_T - 0.01) * bd.Box(
            NET_LIP_T, w, SHELF_LIP + 0.01, align=MIN)
    # lock grooves under both edges at mid-length (open at the edge): they drop over the ridges
    gl = SHELF_LOCK_L + 2 * SHELF_LOCK_CLEARANCE
    gd = SHELF_LOCK_H + SHELF_LOCK_CLEARANCE
    for sy in (-1, 1):
        plate = plate - bd.Pos(0, sy * (w / 2 - (SHELF_BAND + 1) / 2 + 0.5), -1) * bd.Box(gl, SHELF_BAND + 2, gd + 1,
                                                                                      align=MIN)
    return plate


def net_corbel_depth_at(y):
    """Depth below the desk of the corbel's underside at |y| (inside the tray)."""
    yi, y_in = NET_INNER_W / 2, RAIL_PITCH / 2 - CORBEL_W / 2
    top = RAIL_H + SLIDER_GAP + NET_BRIDGE_T            # bridge underside depth
    return top + max(0.0, min(yi, y) - y_in)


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


def twist_clip_body(clearance, marks, clamp_t=CLIP_CLAMP_T):
    """Clip in print orientation: knob on the bed, stem up, head on top.

    In use the knob sits against the rail face (or under a clamped part of clamp_t); at
    depth d the clip is at z = KNOB_T + clamp_t + d. The head's 45 deg cone runs parallel
    to the lips' V, `clearance` inside it (measured across), and rests on it in use."""
    z_face = KNOB_T + clamp_t
    knob = bd.extrude(bd.SlotOverall(KNOB_L, KNOB_W, rotation=90), amount=KNOB_T)
    knob = bed_chamfer(knob)
    holes = [
        bd.Pos((i - (marks - 1) / 2) * 2.4, KNOB_L / 2 - 3.0, -1) * bd.Cylinder(MARK_D / 2, KNOB_T + 2, align=MIN)
        for i in range(marks)
    ]
    knob = knob - bd.Compound(holes)

    # cone r(d) = SLOT_W/2 - clearance + (d - LIP_T): from r = 2 to past the head's far end
    r0 = 2.0
    d0 = LIP_T + r0 - SLOT_W / 2 + clearance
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
    """Short rail segment for the fit test."""
    return finish(rail_body(RAIL_TEST_L, [SCREW_TEST_X]), "rail_test", RAIL_COLOR)


@model
def rail_segment():
    """Production rail segment."""
    return finish(rail_body(RAIL_L, rail_screw_xs(RAIL_L)), "rail_segment", RAIL_COLOR)


@model
def slider_piece():
    return finish(slider_piece_body(), "slider_piece", PIECE_COLOR)


@model
def clip():
    """Stop clip (print orientation). One marker hole: the approved clearance."""
    return finish(twist_clip_body(CLIP_CLEARANCE, 1), "clip", CLIP_COLOR)


@model
def tray_module():
    tray = tray_body()
    stop_reach = TRAY_L / 2 + STOP_GAP + KNOB_W / 2 + HEAD_HALF_W
    assert stop_reach <= RAIL_L / 2, "a tray and its two stop clip heads must fit one rail segment pair"
    bb = tray.bounding_box()
    assert max(bb.size.X, bb.size.Y) <= 250 and bb.size.Z <= 250
    return finish(tray, "tray_module", TRAY_COLOR)


@model
def strip_cradle():
    """Power strip cradle (print 2)."""
    return finish(cradle_body(), "strip_cradle", CRADLE_COLOR)


@model
def rails_plate():
    """One 800 mm rail (4 segments) on one bed, print orientation."""
    seg = rail_segment().shape
    gap = 8.0
    n = round(RUN_L / RAIL_L)
    parts = [
        finish(bd.Pos(0, (i - (n - 1) / 2) * (RAIL_W + gap), 0) * seg, f"rail_segment_{i + 1}", RAIL_COLOR)
        for i in range(n)
    ]
    return bd.Compound(children=parts, label="trilho_x4")


def clips_plate_body(n, per_row):
    stop = clip().shape
    gap = 6.0
    parts = [finish(bd.Pos((i % per_row) * (KNOB_W + gap), (i // per_row) * (KNOB_L + gap), 0) * stop,
                    f"clip_{i + 1}", CLIP_COLOR) for i in range(n)]
    return bd.Compound(children=parts, label=f"clipes_x{n}")


@model
def clips_plate():
    """Six stop clips on one bed (2 trays in neighbouring pairs: 3 per rail)."""
    return clips_plate_body(6, 3)


@model
def clips_plate_10():
    """Ten stop clips on one bed (the full layout: network tray, a free pair, two cable trays)."""
    return clips_plate_body(10, 5)


@model
def cradles_plate():
    """The two power strip cradles on one bed, print orientation."""
    cradle = strip_cradle().shape
    parts = [finish(bd.Pos(0, -i * 100.0, 0) * cradle, f"cradle_{i + 1}", CRADLE_COLOR) for i in range(2)]
    return bd.Compound(children=parts, label="bercos_filtro")


@model
def hook_b():
    return finish(hook_b_body(), "hook_b", CRADLE_COLOR)


@model
def lock_b():
    return finish(lock_b_body(), "lock_b", CLIP_COLOR)


@model
def hook_twist():
    return finish(hook_twist_body(), "hook_twist", CRADLE_COLOR)


def hook_twist_final_test_body():
    """Stub of the final cradle top with its twist hook (HOOK_* sizes), to test on the beam."""
    d = cradle_dims()
    hook = hook_test_stub(HOOK_T, HOOK_W, d["u_lip"] + HOOK_LIP_W)
    arm = box_uvw(d["u_lip"], -BEAM_GAP - HOOK_LIP, d["u_lip"] + HOOK_LIP_W, d["hook_top"], 0, HOOK_W)
    return bed_chamfer(hook + arm)  # as printed for the 2nd hook test (no gusset)


def hook_twist_v3_test_body():
    """Same stub as the hook tests, cut from the real cradle: chamfered thick hook bar,
    gusseted arm and the shim next to the beam."""
    d = cradle_dims()
    keep = box_uvw(d["u_back"] - CRADLE_BAR - TEST_STUB_U, -TEST_STUB_DEPTH, d["u_lip"] + HOOK_ARM_ROOT + 1, 1,
                   -1, CRADLE_W + 1)
    return cradle_body() & keep


@model
def hook_twist_v3_test():
    return finish(hook_twist_v3_test_body(), "hook_twist_v3_test", CRADLE_COLOR)


@model
def hook_twist_final_test():
    return finish(hook_twist_final_test_body(), "hook_twist_final_test", CRADLE_COLOR)


@model
def hook_tests_on_beam():
    """Both hook tests in use (print coordinates = cradle coordinates), on a piece of beam
    under a piece of desk: option B at w = 0..10, the twist hook 30 mm along the beam."""
    d = cradle_dims()
    beam = box_uvw(d["u_beam"], -BEAM_GAP - BEAM_H, d["u_beam"] + BEAM_W, -BEAM_GAP, -20, 60)
    desk = box_uvw(0, 0, 120, 10, -20, 60)
    return bd.Compound(children=[
        finish(beam, "beam", "#1a1a1a", printed=False),
        finish(desk, "desk", "#6b4a33", printed=False),
        finish(hook_b().shape, "hook_b", CRADLE_COLOR),
        finish(lock_b().shape, "lock_b", CLIP_COLOR),
        finish(bd.Pos(0, 0, 30) * hook_twist().shape, "hook_twist", CRADLE_COLOR),
    ], label="ganchos_teste")


@model
def hook_tests_plate():
    """The three hook test parts laid flat on the bed (w = 0 down)."""
    return bd.Compound(children=[
        finish(hook_b().shape, "hook_b", CRADLE_COLOR),
        finish(bd.Pos(0, -50, 0) * lock_b().shape, "lock_b", CLIP_COLOR),
        finish(bd.Pos(0, 50, 0) * hook_twist().shape, "hook_twist", CRADLE_COLOR),
    ], label="ganchos_teste_mesa")


@model
def net_tray():
    """Network tray (print 2: modem, UPS)."""
    assert NET_INNER_W >= MODEM_D + 4 and MODEM_L <= TRAY_L - 2 * NET_LIP_T - 4
    assert net_corbel_depth_at(MODEM_D / 2) + 1 <= NET_TOP_GAP, "the modem must sit under the corbels"
    assert NET_INNER_W / 2 + NET_WALL > RAIL_PITCH / 2 + RAIL_W / 2 + 1, "walls stand outside the rails"
    tray = net_tray_body()
    bb = tray.bounding_box()
    assert max(bb.size.X, bb.size.Y) <= 250 and bb.size.Z <= 250
    return finish(tray, "net_tray", TRAY_COLOR)


@model
def net2_tray():
    """Two-level network tray (modem; UPS on the floor when the shelf is in)."""
    z_shelf_bot, z_band0, z_band1 = net2_dims()
    assert net_corbel_depth_at(MODEM_D / 2) + 1 <= NET_TOP_GAP, "the modem must sit under the corbels"
    assert z_band0 - NOTCH_FLOOR_H > 10, "room for the lower cable notch"
    tray = net2_tray_body()
    bb = tray.bounding_box()
    assert max(bb.size.X, bb.size.Y) <= 250 and bb.size.Z <= 250
    return finish(tray, "net2_tray", TRAY_COLOR)


@model
def shelf():
    """Optional shelf for the two-level tray."""
    return finish(shelf_body(), "shelf", PIECE_COLOR)


@model
def net_tray_print():
    """The network tray as printed: standing on its +X (power / fibre) end."""
    t = net_tray().shape
    t = bd.Rot(0, 90, 0) * t
    bb = t.bounding_box()
    return finish(bd.Pos(-(bb.min.X + bb.max.X) / 2, -(bb.min.Y + bb.max.Y) / 2, -bb.min.Z) * t, "net_tray_print",
                  TRAY_COLOR)


@model
def net_assembly():
    """One-level network tray on a pair of rail segments with the modem (ports at the back,
    against the grid), its antennas turned down past the open ends and example plugs
    leaving between the grid bars. Use orientation. Port positions are placeholders."""
    seg = rail_segment().shape
    parts = [finish(bd.Pos(0, sy * RAIL_PITCH / 2, 0) * bd.Rot(180, 0, 0) * seg, f"rail_{'back' if sy > 0 else 'front'}",
                    RAIL_COLOR) for sy in (-1, 1)]
    z_net = -RAIL_H - SLIDER_GAP - NET_H
    parts.append(finish(bd.Pos(0, 0, z_net) * net_tray().shape, "net_tray", TRAY_COLOR))
    parts += net_devices(z_net)
    return bd.Compound(children=parts, label="bandeja_rede_1_andar")


def net_devices(z_net):
    """Modem, antennas, plugs, fibre and the 4 stop clips for a one-level network tray whose floor
    bottom is at z_net (rails at z = 0, use orientation)."""
    parts = []
    z_dev = z_net + NET_FLOOR
    y_back = NET_INNER_W / 2 - FLOOR_CHAMFER - 0.5       # modem back face, just clear of the floor chamfer
    ym = y_back - MODEM_D / 2
    parts.append(finish(bd.Pos(0, ym, z_dev + MODEM_H / 2) * bd.Box(MODEM_L, MODEM_D, MODEM_H), "modem", "#eeeeee",
                        printed=False))
    y_ant, z_hinge = y_back - 8, z_dev + MODEM_H / 2
    for sx in (-1, 1):
        base = bd.Pos(sx * (MODEM_L / 2 + MODEM_ANTENNA_OUT / 2), y_ant, z_hinge) * bd.Box(MODEM_ANTENNA_OUT, 12, 12)
        rod = bd.Pos(sx * (MODEM_L / 2 + MODEM_ANTENNA_OUT - 8), y_ant, z_hinge - 6) * bd.Cylinder(
            5, 120, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MAX))
        parts.append(finish(base + rod, f"antenna_{'r' if sx > 0 else 'l'}", "#eeeeee", printed=False))
    plug_size = {"energia": (10, 10), "usb": (12, 5), "tel": (10, 9), "lan4": (14, 12), "lan3": (14, 12),
                 "lan2": (14, 12), "lan1": (14, 12)}
    for name, (w, h) in plug_size.items():  # plugs, 35 mm out of the port, at the estimated port positions
        plug = bd.Pos(MODEM_PORTS[name], y_back + 17.5, z_dev + MODEM_H / 2) * bd.Box(w, 35, h)
        parts.append(finish(plug, f"plug_{name}", "#3a6fb0", printed=False))
    fibre = bd.Pos(MODEM_PORTS["energia"], y_back - 8, z_dev) * bd.Cylinder(
        2.5, 70, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MAX))
    parts.append(finish(fibre, "fibra", "#e0c000", printed=False))
    stop = clip().shape
    off = TRAY_L / 2 + STOP_GAP + KNOB_W / 2
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(finish(bd.Pos(sx * off, sy * RAIL_PITCH / 2, -RAIL_H - KNOB_T) * stop, "stop", CLIP_COLOR))
    return parts


def rail_on_bed(r):
    """Centre a side rail (tray coordinates) on the bed, groove down. Only the foot's outer bottom
    edge gets the elephant-foot chamfer: on the 1.6 mm groove walls it would leave a 0.6 mm first layer."""
    bb = r.bounding_box()
    r = bd.Pos(-(bb.min.X + bb.max.X) / 2, -(bb.min.Y + bb.max.Y) / 2, -bb.min.Z) * r
    y_out = r.bounding_box().max.Y
    edges = [e for e in r.edges() if abs(e.center().Z) < 1e-6 and e.center().Y > y_out - 0.01]
    return bd.chamfer(edges, BED_CHAMFER)


def net3_rail_on_bed(length=TRAY_L, pins=True):
    """A side rail as printed: groove on the bed, slider up, centred."""
    return rail_on_bed(net3_rail_body(length, pins))


@model
def net3_base():
    """Three-part network tray: the base (print floor down)."""
    base = net3_base_body()
    bb = base.bounding_box()
    assert max(bb.size.X, bb.size.Y) <= 250 and bb.size.Z <= 250
    return finish(base, "net3_base", TRAY_COLOR)


@model
def net3_rail():
    """Three-part network tray: a side rail as printed (make 2)."""
    return finish(net3_rail_on_bed(), "net3_rail", TRAY_COLOR)


@model
def net3_plate():
    """The three parts on one plate: base in the middle, a side rail on each side."""
    base = net3_base().shape
    rail = net3_rail().shape
    w = base.bounding_box().size.Y / 2 + rail.bounding_box().size.Y / 2 + 6
    parts = [finish(base, "net3_base", TRAY_COLOR)]
    for i, sy in enumerate((-1, 1)):
        parts.append(finish(bd.Pos(0, sy * w, 0) * rail, f"net3_rail_{i + 1}", TRAY_COLOR))
    return bd.Compound(children=parts, label="net3_plate")


@model
def net3_rails_plate():
    """The two side rails on one plate (printed apart from the base)."""
    rail = net3_rail().shape
    w = rail.bounding_box().size.Y / 2 + 8
    return bd.Compound(children=[finish(bd.Pos(0, sy * w, 0) * rail, f"net3_rail_{i + 1}", TRAY_COLOR)
                                 for i, sy in enumerate((-1, 1))], label="net3_rails_plate")


def net3_tray_parts(z0=0.0):
    """Base and both side rails in use position, floor bottom at z0."""
    g = net_geom()
    rail = net3_rail_body()
    return [finish(bd.Pos(0, 0, z0) * net3_base_body(), "net3_base", TRAY_COLOR),
            finish(bd.Pos(0, 0, z0) * rail, "net3_rail_back", "#4a4a4a"),
            finish(bd.Pos(0, 0, z0) * bd.Rot(0, 0, 180) * rail, "net3_rail_front", "#4a4a4a")]


@model
def net3_tray():
    """The three-part network tray assembled (use orientation)."""
    return bd.Compound(children=net3_tray_parts(), label="net3_tray")


@model
def net3_assembly():
    """The three-part network tray on a pair of rail segments with the modem, antennas, plugs,
    fibre and stops (use orientation)."""
    seg = rail_segment().shape
    parts = [finish(bd.Pos(0, sy * RAIL_PITCH / 2, 0) * bd.Rot(180, 0, 0) * seg, f"rail_{'back' if sy > 0 else 'front'}",
                    RAIL_COLOR) for sy in (-1, 1)]
    z_net = -RAIL_H - SLIDER_GAP - NET_H
    parts += net3_tray_parts(z_net)
    parts += net_devices(z_net)
    return bd.Compound(children=parts, label="bandeja_rede_3_pecas")


@model
def corner_post():
    """One corner post as printed: lying on its -X face (make 4)."""
    p = bd.Rot(0, -90, 0) * corner_post_body()                    # +X up
    bb = p.bounding_box()
    return finish(bed_chamfer(bd.Pos(-(bb.min.X + bb.max.X) / 2, -(bb.min.Y + bb.max.Y) / 2, -bb.min.Z) * p),
                  "corner_post", TRAY_COLOR)


@model
def corner_posts_plate():
    """The 4 corner posts on one plate."""
    p = corner_post().shape
    sy = p.bounding_box().size.Y + 6
    return bd.Compound(children=[finish(bd.Pos(0, (i - 1.5) * sy, 0) * p, f"corner_post_{i + 1}", TRAY_COLOR)
                                 for i in range(4)], label="corner_posts_plate")


@model
def reuse_assembly():
    """The failed v1.8 tray cut to its wall band, 4 corner posts and the two v1.9 side rails, on the
    rails with the modem (use orientation)."""
    seg = rail_segment().shape
    parts = [finish(bd.Pos(0, sy * RAIL_PITCH / 2, 0) * bd.Rot(180, 0, 0) * seg, f"rail_{'back' if sy > 0 else 'front'}",
                    RAIL_COLOR) for sy in (-1, 1)]
    z = -RAIL_H - SLIDER_GAP - NET_H
    parts.append(finish(bd.Pos(0, 0, z) * old_base_body(), "old_base", "#2a2a2a"))
    parts += [finish(p, f"corner_post_{i + 1}", "#c8553d") for i, p in enumerate(corner_posts(z))]
    rail = net3_rail_body()
    parts += [finish(bd.Pos(0, 0, z) * rail, "net3_rail_back", "#4a4a4a"),
              finish(bd.Pos(0, 0, z) * bd.Rot(0, 0, 180) * rail, "net3_rail_front", "#4a4a4a")]
    parts += net_devices(z)
    return bd.Compound(children=parts, label="reaproveitar_v18")


@model
def net3_joint_test():
    """Joint test: a 40 mm piece of base wall (a short post with the tongue and pin hole, on a strip
    of floor) and a 40 mm piece of side rail (groove, pin hole, slider), side by side as printed."""
    g = net_geom()
    yi, yw, z_top = g["yi"], g["yw"], g["z_top"]
    n, below = 40.0, 8.0                                  # length; wall kept below the joint
    z_j = NET_FLOOR + below                               # joint plane in the test post
    post = bd.Pos(0, yw, 0) * bd.Box(n, NET_WALL, z_j + JOINT_DEPTH, align=MIN)
    post = post + bd.Pos(0, yi - 6, 0) * bd.Box(n, 12, NET_FLOOR, align=MIN)
    c = bd.Polygon((yi, NET_FLOOR - 0.01), (yi - FLOOR_CHAMFER, NET_FLOOR - 0.01), (yi, NET_FLOOR + FLOOR_CHAMFER),
                   align=None)
    post = post + extrude_x(c, n)
    r = JOINT_PIN_D / 2
    pl = bd.Plane(origin=(0, yi - 5, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0))   # local (x, y) = (X, Z)
    post = post - bd.extrude(pl * teardrop(r, 0, z_j + JOINT_DEPTH / 2), amount=NET_WALL + 10, dir=(0, 1, 0))
    post = bed_chamfer(bd.Pos(0, -(yi - 6), 0) * post)
    rail = net3_rail_body(n, pins=False)
    rail = rail - bd.extrude(pl * teardrop(r, 0, z_top + JOINT_DEPTH / 2), amount=NET_WALL + 10, dir=(0, 1, 0))
    rail = rail_on_bed(rail)
    return bd.Compound(children=[finish(bd.Pos(0, -12, 0) * post, "teste_base", TRAY_COLOR),
                                 finish(bd.Pos(0, 16, 0) * rail, "teste_longarina", TRAY_COLOR)],
                       label="net3_joint_test")


@model
def net2_assembly():
    """The two-level network tray on a pair of rail segments, shelf in, modem on the shelf
    (antennas turned down past the open ends), UPS on the floor. Use orientation."""
    seg = rail_segment().shape
    parts = [finish(bd.Pos(0, sy * RAIL_PITCH / 2, 0) * bd.Rot(180, 0, 0) * seg, f"rail_{'back' if sy > 0 else 'front'}",
                    RAIL_COLOR) for sy in (-1, 1)]
    z_net = -RAIL_H - SLIDER_GAP - NET2_H
    z_shelf = z_net + net2_dims()[0]
    parts.append(finish(bd.Pos(0, 0, z_net) * net2_tray().shape, "net2_tray", TRAY_COLOR))
    parts.append(finish(bd.Pos(0, 0, z_shelf) * shelf().shape, "shelf", PIECE_COLOR))
    z_dev = z_shelf + SHELF_T
    parts.append(finish(bd.Pos(0, 0, z_dev + MODEM_H / 2) * bd.Box(MODEM_L, MODEM_D, MODEM_H), "modem", "#eeeeee",
                        printed=False))
    y_ant, z_hinge = MODEM_D / 2 - 8, z_dev + MODEM_H / 2
    for sx in (-1, 1):
        base = bd.Pos(sx * (MODEM_L / 2 + MODEM_ANTENNA_OUT / 2), y_ant, z_hinge) * bd.Box(MODEM_ANTENNA_OUT, 12, 12)
        rod = bd.Pos(sx * (MODEM_L / 2 + MODEM_ANTENNA_OUT - 8), y_ant, z_hinge - 6) * bd.Cylinder(
            5, 120, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MAX))
        parts.append(finish(base + rod, f"antenna_{'r' if sx > 0 else 'l'}", "#eeeeee", printed=False))
    parts.append(finish(bd.Pos(0, 0, z_net + NET_FLOOR + UPS_H / 2) * bd.Box(UPS_L, UPS_D, UPS_H), "ups", "#dcdcdc",
                        printed=False))
    stop = clip().shape
    off = TRAY_L / 2 + STOP_GAP + KNOB_W / 2
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(finish(bd.Pos(sx * off, sy * RAIL_PITCH / 2, -RAIL_H - KNOB_T) * stop, "stop", CLIP_COLOR))
    return bd.Compound(children=parts, label="bandeja_rede_montada")


@model
def desk_layout():
    """Use orientation, desk underside at z = 0 (parts hang below): two rails of RUN_L
    (y = 0 at the back edge, front is -Y), two tray modules at the far end, stop clips."""
    seg = rail_segment().shape
    tray = tray_module().shape
    stop = clip().shape
    n_seg = round(RUN_L / RAIL_L)
    parts = []
    for r, yc in (("back", -BACK_RAIL_OFFSET), ("front", -BACK_RAIL_OFFSET - RAIL_PITCH)):
        for i in range(n_seg):
            x = RAIL_L / 2 + i * RAIL_L
            parts.append(finish(bd.Pos(x, yc, 0) * bd.Rot(180, 0, 0) * seg, f"rail_{r}_{i + 1}", RAIL_COLOR))
    y_mid = -BACK_RAIL_OFFSET - RAIL_PITCH / 2
    z_tray = -RAIL_H - SLIDER_GAP - TRAY_H
    # one tray centred on each segment pair; stops at both ends of each run of trays,
    # one shared clip on the joint between two neighbouring trays
    stop_off = TRAY_L / 2 + STOP_GAP + KNOB_W / 2
    # pair 1: the network tray with the modem; pairs 2-4: cable trays, the UPS in pair 2
    cable_centres = [RAIL_L * (k + 1.5) for k in range(3)]
    for k, x in enumerate(cable_centres):
        parts.append(finish(bd.Pos(x, y_mid, z_tray) * tray, f"tray_{k + 1}", TRAY_COLOR))
    ups = bd.Box(UPS_L, UPS_D, UPS_H)
    ups = bd.fillet(ups.edges().filter_by(bd.Axis.X), 6.0)  # the UPS has rounded edges
    ups = bd.Pos(cable_centres[0], y_mid, z_tray + TRAY_FLOOR + UPS_H / 2) * ups
    parts.append(finish(ups, "ups", "#f4f4f4", printed=False))
    z_net = -RAIL_H - SLIDER_GAP - NET_H                   # tray floor bottom
    z_dev = z_net + NET_FLOOR
    net_centres = [RAIL_L / 2]
    xm = net_centres[0]
    for part in net3_tray_parts():                          # the three-part network tray (v1.9)
        parts.append(finish(bd.Pos(xm, y_mid, z_net) * part, part.label, part.color))
    y_back = y_mid + NET_INNER_W / 2 - FLOOR_CHAMFER - 0.5  # modem back face, against the open back
    modem = bd.Pos(xm, y_back - MODEM_D / 2, z_dev + MODEM_H / 2) * bd.Box(MODEM_L, MODEM_D, MODEM_H)
    parts.append(finish(modem, "modem", "#eeeeee", printed=False))
    y_ant = y_back - 8                                      # antennas at the back corners
    z_hinge = z_dev + MODEM_H / 2
    for sx in (-1, 1):
        x_ant = xm + sx * (MODEM_L / 2 + MODEM_ANTENNA_OUT - 8)
        base = bd.Pos(xm + sx * (MODEM_L / 2 + MODEM_ANTENNA_OUT / 2), y_ant, z_hinge) * bd.Box(MODEM_ANTENNA_OUT, 12, 12)
        rod = bd.Pos(x_ant, y_ant, z_hinge - 6) * bd.Cylinder(5, 120, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MAX))
        parts.append(finish(base + rod, f"antenna_{'r' if sx > 0 else 'l'}", "#eeeeee", printed=False))
    fibre = bd.Pos(xm + MODEM_PORTS["energia"], y_back - 8, z_dev) * bd.Cylinder(
        2.5, 70, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MAX))
    parts.append(finish(fibre, "fibra", "#e0c000", printed=False))
    # stops: one at each end of each run of neighbouring trays, one shared on each joint inside a run
    centres = sorted(cable_centres + net_centres)
    stop_xs = []
    for i, x in enumerate(centres):
        if i == 0 or centres[i - 1] != x - RAIL_L:
            stop_xs.append(x - stop_off)
        if i + 1 < len(centres) and centres[i + 1] == x + RAIL_L:
            stop_xs.append(x + RAIL_L / 2)
        else:
            stop_xs.append(x + stop_off)
    for xs in stop_xs:
        for r, yc in (("back", -BACK_RAIL_OFFSET), ("front", -BACK_RAIL_OFFSET - RAIL_PITCH)):
            parts.append(finish(bd.Pos(xs, yc, -RAIL_H - KNOB_T) * stop, f"stop_{r}_{round(xs)}", CLIP_COLOR))
    # power strip on its side in front of the front rail, outlets toward the trays (+Y)
    # frame beam (not printed) and the strip hanging on it in two cradles, outlets toward the trays
    beam = bd.Pos(RUN_L / 2, -BEAM_Y - BEAM_W / 2, -BEAM_GAP - BEAM_H / 2) * bd.Box(RUN_L, BEAM_W, BEAM_H)
    parts.append(finish(beam, "frame_beam", "#1a1a1a", printed=False))
    d = cradle_dims()
    y0 = d["u_beam"] - BEAM_Y                      # y of the cradle's u = 0
    y_face = y0 - STRIP_CLEARANCE
    assert y_face - (-BACK_RAIL_OFFSET - RAIL_PITCH - TRAY_WALL / 2) <= -PLUG_SPACE, "room for the plugs"
    x0 = 20.0
    strip = bd.Box(STRIP_L, STRIP_T, STRIP_W)
    strip = bd.fillet(strip.edges().filter_by(bd.Axis.X), 5.0)  # the real strip has rounded edges
    strip = bd.Pos(x0 + STRIP_L / 2, y_face - STRIP_T / 2, d["v_top"] - STRIP_CLEARANCE - STRIP_W / 2) * strip
    parts.append(finish(strip, "power_strip", STRIP_COLOR, printed=False))
    cradle = strip_cradle().shape
    for i, xc in enumerate((x0 + CRADLE_INSET, x0 + STRIP_L - CRADLE_INSET - CRADLE_W)):
        # print (u, v, w) -> use: u toward -Y, v = z, w toward -x
        to_use = bd.Plane(origin=(xc + CRADLE_W, y0, 0), x_dir=(0, -1, 0), z_dir=(-1, 0, 0))
        placed = to_use.location * cradle
        parts.append(finish(placed, f"cradle_{i + 1}", CRADLE_COLOR))
    return bd.Compound(children=parts, label="trilho_mesa")


def lower_z():
    """z of the lower level (desk underside at z = 0): MDF top, bar centre (pins), foot bottom."""
    z_mdf_top = -LOWER_TOP_D
    z_pin = z_mdf_top - MDF_T - BAR_H / 2
    return z_mdf_top, z_pin, z_pin - BAR_PIN_D / 2 - 4.0


def hanger_body(back=True):
    """Hanger clip at x = 0 on a rail at y = 0 (desk coordinates): the stop clip, an arm from the
    knob end down the gap between trays, and a foot whose open-top slot takes the cross bar pins
    from both sides. The front one has no slot floor: the pins sit on turning latch tabs."""
    _, z_pin, z_foot = lower_z()
    sy = 1 if back else -1                                  # back hangers lean back, front ones forward
    ya = sy * (KNOB_L / 2 - HANGER_ARM_Y / 2)               # arm at the knob end
    yb = sy * HANGER_OFFSET * 0 + ya                        # bar line = arm line
    clip_part = bd.Pos(0, 0, -RAIL_H - KNOB_T) * clip().shape
    z_knob = -RAIL_H - KNOB_T
    arm = bd.Pos(0, ya, z_foot) * bd.Box(HANGER_ARM_X, HANGER_ARM_Y, z_knob - z_foot + 0.01, align=MIN)
    foot = bd.Pos(0, yb, z_foot) * bd.Box(BLOCK_X, BAR_W, z_pin + BAR_PIN_D / 2 + 2 - z_foot, align=MIN)
    slot_floor = z_pin - BAR_PIN_D / 2 if back else z_foot - 1
    slot = bd.Pos(0, yb, slot_floor) * bd.Box(BLOCK_X + 2, BAR_PIN_D + 0.6, 50, align=MIN)
    keep_arm = bd.Pos(0, ya, z_foot) * bd.Box(HANGER_ARM_X, HANGER_ARM_Y, 60, align=MIN) if back else None
    foot = foot - slot
    h = clip_part + arm + foot
    return h, yb


def cross_bar(x0, x1, y, with_pins=True):
    """Cross bar under the MDF between hangers at x0 and x1, end pins into their feet."""
    _, z_pin, _ = lower_z()
    inner = HANGER_ARM_X / 2 + 0.5
    body = bd.Pos((x0 + x1) / 2, y, z_pin) * bd.Box(x1 - x0 - BLOCK_X - 1, BAR_W, BAR_H)
    for xe, sx in ((x0, 1), (x1, -1)):
        a, b = xe + sx * inner, xe + sx * (BLOCK_X / 2 + 0.6)
        pin = bd.Pos((a + b) / 2, y, z_pin) * bd.Rot(0, 90, 0) * bd.Cylinder(BAR_PIN_D / 2, abs(b - a))
        body = body + pin
    return body


@model
def lower_level_concept():
    """Concept: the desk layout with an MDF trapdoor shelf under each module (the 4th one open),
    hanger clips instead of the stop clips, the UPS moved from tray 2 to the shelf under it."""
    base = desk_layout().shape
    parts = [c for c in base.children if not (c.label.startswith("stop_") or c.label == "ups")]
    z_mdf_top, z_pin, z_foot = lower_z()
    joints = [4.0, 200.0, 400.0, 600.0, 796.0]
    rails_y = {"back": -BACK_RAIL_OFFSET, "front": -BACK_RAIL_OFFSET - RAIL_PITCH}
    bar_y = {}
    for r, yc in rails_y.items():
        hb, yb = hanger_body(back=(r == "back"))
        bar_y[r] = yc + yb
        for xj in joints:
            parts.append(finish(bd.Pos(xj, yc, 0) * hb, f"hanger_{r}_{round(xj)}", CLIP_COLOR))
    tab = bd.Box(BLOCK_X / 2 - HANGER_ARM_X / 2 - 1.5, BAR_PIN_D, 3, align=(bd.Align.MIN, bd.Align.CENTER, bd.Align.MAX))
    for i in range(4):
        x0, x1 = joints[i], joints[i + 1]
        xc = (x0 + x1) / 2
        back = cross_bar(x0, x1, bar_y["back"])
        front = cross_bar(x0, x1, bar_y["front"])
        mdf = bd.Pos(xc, MDF_BACK_Y - MDF_Y / 2, z_mdf_top - MDF_T / 2) * bd.Box(MDF_X, MDF_Y, MDF_T)
        if i == 0:                                          # notch for the modem fibre, which hangs down here
            xf = RAIL_L / 2 + MODEM_PORTS["energia"]
            mdf = mdf - bd.Pos(xf, MDF_BACK_Y, z_mdf_top - MDF_T / 2) * bd.Box(16, 2 * 45, MDF_T + 2)
        door = [(mdf, f"mdf_{i + 1}", "#b8956a", False), (front, f"bar_front_{i + 1}", "#4a4a4a", True),
                (back, f"bar_back_{i + 1}", "#4a4a4a", True)]
        if i == 3:                                          # the last one shown open (dropped 80 deg)
            pivot = bd.Location((0, bar_y["back"], z_pin))
            turn = pivot * bd.Location((0, 0, 0), (1, 0, 0), 80) * pivot.inverse()
            door = [(turn * shp, lab, col, pr) for shp, lab, col, pr in door]
        parts += [finish(shp, lab, col, printed=pr) for shp, lab, col, pr in door]
        for xe, sx in ((x0, 1), (x1, -1)):                  # latch tabs under the front pins
            t = bd.Pos(xe + sx * (HANGER_ARM_X / 2 + 0.5), bar_y["front"], z_pin - BAR_PIN_D / 2)
            t = t * (tab if sx > 0 else bd.Rot(0, 0, 180) * tab)
            parts.append(finish(t, f"latch_{i + 1}_{'l' if sx > 0 else 'r'}", "#e0a020"))
    ups = bd.Box(UPS_L, UPS_D, UPS_H)
    ups = bd.fillet(ups.edges().filter_by(bd.Axis.X), 6.0)
    y_mid = -BACK_RAIL_OFFSET - RAIL_PITCH / 2
    parts.append(finish(bd.Pos(300, y_mid, z_mdf_top + UPS_H / 2) * ups, "ups", "#f4f4f4", printed=False))
    return bd.Compound(children=parts, label="andar_inferior_conceito")


@model
def test_assembly():
    """Test kit as mounted, in rail print orientation (slot up): two rails butted end to
    end, the slider piece across the joint, a stop clip locked near each outer end."""
    rail = rail_test().shape
    half = RAIL_TEST_L / 2
    parts = [
        finish(bd.Pos(-half, 0, 0) * rail, "rail_a", RAIL_COLOR),
        finish(bd.Pos(half, 0, 0) * rail, "rail_b", RAIL_COLOR),
    ]
    piece = bd.Pos(0, 0, RAIL_H + SLIDER_GAP + PIECE_T) * bd.Rot(180, 0, 0) * slider_piece().shape
    parts.append(finish(piece, "slider_piece", PIECE_COLOR))
    stop = clip().shape
    for sx in (-1, 1):
        x = sx * (RAIL_TEST_L - STOP_INSET)
        placed = bd.Pos(x, 0, RAIL_H + CLIP_CLAMP_T + KNOB_T) * bd.Rot(180, 0, 0) * stop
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
    for i in range(2):
        parts.append(finish(bd.Pos(-25 + (i - 0.5) * (KNOB_W + gap), -y_rail - RAIL_W / 2 - gap - KNOB_L / 2, 0)
                            * clip().shape, f"clip_{i + 1}", CLIP_COLOR))
    return bd.Compound(children=parts, label="trilho_kit_teste")


if __name__ == "__main__":
    rail_test()
    rail_segment()
    slider_piece()
    clip()
    test_assembly()
    test_kit_plate()
    tray_module()
    net_tray()
    net_tray_print()
    net2_tray()
    shelf()
    net_assembly()
    net3_base()
    net3_rail()
    net3_plate()
    net3_rails_plate()
    net3_tray()
    net3_assembly()
    net3_joint_test()
    corner_post()
    corner_posts_plate()
    reuse_assembly()
    net2_assembly()
    strip_cradle()
    rails_plate()
    clips_plate()
    clips_plate_10()
    cradles_plate()
    hook_b()
    lock_b()
    hook_twist()
    hook_tests_on_beam()
    hook_tests_plate()
    hook_twist_final_test()
    hook_twist_v3_test()
    desk_layout()
    lower_level_concept()
