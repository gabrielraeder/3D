"""Small vented camphor holder (pot + snap-on lid), FDM printed in PLA.

The lid lock copies the idea of the "Silikat-Dose Mini" (projetos/Silikat-Dose.3mf):
no thread, a press-on snap. The pot neck has a circumferential groove; the lid skirt
has flexible tabs (cut free by vertical slits) with an inward bump that clicks into it.
Unlike the original (vase mode, no real holes), the pot wall, the pot floor and the lid
top are perforated for airflow, like the Beast Lab desiccant holder.

Both parts are modelled in print orientation: pot standing on its floor, lid upside
down (top plate on the bed).

Check: cad model dfm "$ID" --process printing --technology fdm --material pla --build-volume 256x256x256
"""

import math

import build123d as bd
from bd_materials import plastics
from bd_materials.processes import fdm
from cad import model

# --- overall size (mm) ---
OUTER_D = 23.0          # outer diameter of pot and lid (flush); v1 was 20
TOTAL_H = 15.0          # closed height, pot + lid top
LID_PLATE_T = 1.2       # lid top plate thickness (6 layers)
POT_H = TOTAL_H - LID_PLATE_T

# --- pot ---
WALL = 1.2              # pot side wall (3 lines of 0.4)
FLOOR_T = 1.2           # pot floor thickness
NECK_H = 5.5            # height of the recessed neck the lid covers
NECK_WALL_MIN = 1.2     # wall left under the groove
BASE_CHAMFER = 0.5      # elephant-foot chamfer on bed edges
TOP_LEAD_IN = 0.5       # radial lead-in chamfer at the pot rim (pushes the bumps out)

# --- lid / snap ---
SKIRT_T = 0.9           # lid skirt thickness (thin on purpose: the tabs must flex)
CLEARANCE = 0.2         # radial gap between skirt and neck
SKIRT_GAP_Z = 0.2       # gap between skirt bottom and the neck shoulder
SNAP_INTERFERENCE = 0.25  # how far the tabs flex outward to pass over the neck
GROOVE_DEPTH = 0.35     # radial depth of the groove in the neck
SNAP_DEPTH = 4.0        # depth below the pot rim of the groove's retaining edge
RETAIN_SLOPE = 1.2      # rise/run of the retaining faces (~50 deg from horizontal, prints unsupported)
GROOVE_FLAT = 0.7       # height of the groove's flat bottom
BUMP_FLAT = 0.4         # height of the bump's flat crest
BUMP_LEAD_IN_H = 0.8    # height of the bump's lead-in slope (~30 deg from vertical)
TAB_COUNT = 5           # flexible tabs, like the 5 bumps of the original
TAB_ARC_DEG = 22.0      # angular width of each tab (~4 mm wide); v1 was 25
SLIT_W = 0.8            # width of the slits that free each tab

# --- vents ---
SLOT_COUNT = 18         # vertical slots around the pot wall; v1 was 16
SLOT_W = 2.0            # slot width
SLOT_Z0 = 2.0           # slot bottom height
SLOT_Z1 = 5.4           # height where the 45 deg gable top starts
HEX_R = 1.3             # circumradius of hex holes in floor and lid (2.25 mm across flats)
HEX_PITCH = 3.4         # hex grid pitch
HEX_EDGE_MARGIN = 1.0   # solid ring kept between holes and the side wall

# --- derived radii ---
R_BODY = OUTER_D / 2
R_IN = R_BODY - WALL
R_SKIRT_OUT = R_BODY
R_SKIRT_IN = R_SKIRT_OUT - SKIRT_T
R_NECK = R_SKIRT_IN - CLEARANCE
R_GROOVE = R_NECK - GROOVE_DEPTH
R_IN_NECK = R_GROOVE - NECK_WALL_MIN
R_BUMP = R_NECK - SNAP_INTERFERENCE
BUMP_H = R_SKIRT_IN - R_BUMP          # radial height of the bump
Z_SHOULDER = POT_H - NECK_H
SKIRT_LEN = NECK_H - SKIRT_GAP_Z

PLA = lambda: plastics.pla(process=fdm(layer_height_mm=0.2))  # noqa: E731


def section_face(points_rz):
    """Closed (r, z) polygon in the XZ plane, ready to revolve about Z."""
    return bd.Face(bd.Wire.make_polygon([bd.Vector(r, 0, z) for r, z in points_rz], close=True))


def revolve(points_rz, arc=360.0):
    return bd.revolve(section_face(points_rz), bd.Axis.Z, revolution_arc=arc)


def hex_holes(zone_r, z0, height):
    """Hex prisms on a hex grid, every hole fully inside zone_r."""
    holes = []
    n = int(zone_r / HEX_PITCH) + 2
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            x = HEX_PITCH * (i + j / 2)
            y = HEX_PITCH * j * math.sqrt(3) / 2
            if math.hypot(x, y) + HEX_R <= zone_r:
                prism = bd.extrude(bd.RegularPolygon(HEX_R, 6), amount=height)
                holes.append(bd.Pos(x, y, z0) * prism)
    return bd.Compound(holes)


def pot_body():
    groove_top = POT_H - SNAP_DEPTH + GROOVE_DEPTH * RETAIN_SLOPE  # retaining face
    groove_bot = POT_H - SNAP_DEPTH - GROOVE_FLAT
    profile = [
        (0, 0),
        (R_BODY - BASE_CHAMFER, 0),
        (R_BODY, BASE_CHAMFER),
        (R_BODY, Z_SHOULDER),
        (R_NECK, Z_SHOULDER),
        (R_NECK, groove_bot - GROOVE_DEPTH),             # 45 deg lower groove face
        (R_GROOVE, groove_bot),
        (R_GROOVE, POT_H - SNAP_DEPTH),
        (R_NECK, groove_top),
        (R_NECK, POT_H - TOP_LEAD_IN),
        (R_NECK - TOP_LEAD_IN, POT_H),
        (R_IN_NECK, POT_H),
        (R_IN_NECK, Z_SHOULDER),
        (R_IN, Z_SHOULDER - (R_IN - R_IN_NECK) * RETAIN_SLOPE),  # ~50 deg inner step, no overhang
        (R_IN, FLOOR_T),
        (0, FLOOR_T),
    ]
    pot = revolve(profile)

    # vertical vent slots with a 45 deg gable top (prints without support)
    half = SLOT_W / 2
    slot_pts = [(-half, SLOT_Z0), (half, SLOT_Z0), (half, SLOT_Z1), (0, SLOT_Z1 + half), (-half, SLOT_Z1)]
    plane = bd.Plane.YZ.offset(R_IN - 0.5)
    slot = bd.extrude(plane * bd.Polygon(*slot_pts, align=None), amount=WALL + 1.0)
    slots = [bd.Rot(0, 0, k * 360 / SLOT_COUNT) * slot for k in range(SLOT_COUNT)]
    pot = pot - bd.Compound(slots)

    # floor holes
    pot = pot - hex_holes(R_IN - HEX_EDGE_MARGIN, -0.5, FLOOR_T + 1.0)
    return pot


def lid_body_use():
    """Lid in use orientation: z=0 is the underside of the top plate (sits on the pot rim)."""
    cap = revolve([
        (0, 0),
        (R_SKIRT_IN, 0),
        (R_SKIRT_IN, -SKIRT_LEN),
        (R_SKIRT_OUT, -SKIRT_LEN),
        (R_SKIRT_OUT, LID_PLATE_T - BASE_CHAMFER),
        (R_SKIRT_OUT - BASE_CHAMFER, LID_PLATE_T),
        (0, LID_PLATE_T),
    ])

    # slits that free each tab (from the skirt edge up to the plate)
    slit = bd.Pos((R_SKIRT_IN + R_SKIRT_OUT) / 2, 0, -SKIRT_LEN / 2 - 0.5) * bd.Box(
        SKIRT_T + 1.0, SLIT_W, SKIRT_LEN + 1.0
    )
    cuts, bumps = [], []
    # bump section: ~50 deg retaining face toward the plate, flat crest, lead-in toward the edge
    z_crest_top = -SNAP_DEPTH
    bump_profile = [
        (R_SKIRT_IN + 0.2, z_crest_top + BUMP_H * RETAIN_SLOPE),
        (R_SKIRT_IN, z_crest_top + BUMP_H * RETAIN_SLOPE),
        (R_BUMP, z_crest_top),
        (R_BUMP, z_crest_top - BUMP_FLAT),
        (R_SKIRT_IN, z_crest_top - BUMP_FLAT - BUMP_LEAD_IN_H),
        (R_SKIRT_IN + 0.2, z_crest_top - BUMP_FLAT - BUMP_LEAD_IN_H),
    ]
    slit_deg = math.degrees(SLIT_W / R_SKIRT_IN)
    bump_arc = TAB_ARC_DEG - 2 * slit_deg
    bump = bd.Rot(0, 0, -bump_arc / 2) * revolve(bump_profile, bump_arc)
    for k in range(TAB_COUNT):
        a = k * 360 / TAB_COUNT
        cuts.append(bd.Rot(0, 0, a - TAB_ARC_DEG / 2) * slit)
        cuts.append(bd.Rot(0, 0, a + TAB_ARC_DEG / 2) * slit)
        bumps.append(bd.Rot(0, 0, a) * bump)
    lid = cap + bd.Compound(bumps) - bd.Compound(cuts)

    # top holes, over the pot opening
    lid = lid - hex_holes(R_IN_NECK + 0.6, -0.5, LID_PLATE_T + 1.0)
    return lid


def finish(part, label, color):
    part.label = label
    part.material = PLA()
    part.color = color
    return part


@model
def pot():
    return finish(pot_body(), "pot", "#e8e4d8")


@model
def lid():
    """Lid in print orientation: flipped, top plate on the bed."""
    flipped = bd.Pos(0, 0, LID_PLATE_T) * bd.Rot(180, 0, 0) * lid_body_use()
    return finish(flipped, "lid", "#2f6f73")


@model
def assembly():
    p = pot().shape
    lid_part = finish(bd.Pos(0, 0, POT_H) * lid_body_use(), "lid", "#2f6f73")
    return bd.Compound(children=[p, lid_part], label="porta_canfora")


if __name__ == "__main__":
    pot()
    lid()
    assembly()
