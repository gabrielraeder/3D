// Baseboard (rodape) mount for the wall-side part of the magnetic door stop:
// wide round base + conical stem + steel ball. A round ring holds the base's outer
// flange against the baseboard; two thin rounded tabs take the screws.
//
// Modeled in PRINT orientation: baseboard face (z = 0) on the bed, front face
// (z = plate_t) on top. The base pocket opens towards the bed, so the front lip
// over it needs support inside the pocket (hidden once mounted).
// Axes: X = along the baseboard, Y = up from the floor (y = 0 = floor), Z = out of
// the baseboard.

/* [Item dimensions] */
base_d      = 50;    // wide black base diameter [mm]
flange_t    = 10;    // base thickness at its outer edge, below the step [mm]
step_d      = 35;    // raised inner step / stem foot diameter [mm]
ball_d      = 20;    // steel ball diameter (reference: must pass through the hole) [mm]
item_h      = 80;    // total item height (reference only) [mm]

/* [Alignment with the door clip] */
// Door clip: door bottom 5 mm above floor, 3 mm bridge, item center 30.3 mm above
// the clip underside -> 5 - 3 + 30.3 = 32.3 mm above the floor.
axis_h      = 32.3;  // height of the item axis above the floor [mm]

/* [Fit] */
clearance   = 0.3;   // radial gap around base and step [mm]
clamp       = 0.3;   // pocket is this much shallower than flange_t so screws clamp it [mm]

/* [Ring] */
front_t     = 2.4;   // front lip over the base flange [mm]
ring_wall   = 3.5;   // ring wall around the base pocket [mm]
edge_chamfer = 1.0;  // 45 deg chamfer on the ring's front outer edge [mm]
hole_chamfer = 0.6;  // chamfer on the front edge of the stem hole [mm]
foot_chamfer = 0.4;  // chamfer on bed edges against elephant foot [mm]

/* [Screw tabs] */
tab_t       = 4;     // tab thickness (against the baseboard) [mm]
plate_w     = 82;    // total width along the baseboard [mm]
tab_h       = 22;    // tab height, centered on the axis [mm]
screw_dx    = 35;    // horizontal distance of each screw from the axis [mm]
screw_d     = 4.0;   // clearance hole for 3.5 mm wood screws [mm]
head_d      = 7.5;   // countersink diameter at the tab's front face [mm]

/* [Quality] */
$fn = 128;

// Derived
pocket_r     = base_d / 2 + clearance;
pocket_depth = flange_t - clamp;
plate_t      = pocket_depth + front_t;
hole_r       = step_d / 2 + clearance;
ring_r       = pocket_r + ring_wall;
eps          = 0.01;

assert(2 * hole_r > ball_d, "ball must pass through the stem hole");
assert(axis_h - ring_r > 1, "ring would touch the floor");
assert(screw_dx - head_d / 2 > ring_r + 1.5, "screw head too close to the ring");
assert(plate_w / 2 - screw_dx - head_d / 2 >= 2, "screw head too close to the tab end");
assert(tab_h / 2 - head_d / 2 >= 2, "screw head too close to the tab edge");
assert(tab_t > (head_d - screw_d) / 2 + 1, "tab too thin for the countersink");

// Tab outline: stadium (fully rounded ends) centered on the axis
module tab_outline(inset = 0) {
    hull()
        for (sx = [-1, 1])
            translate([sx * (plate_w / 2 - tab_h / 2), 0]) circle(r = tab_h / 2 - inset);
}

// Footprint on the bed: ring + tabs
module footprint() {
    union() {
        circle(r = ring_r);
        tab_outline();
    }
}

module body() {
    union() {
        // 45 deg chamfer on all bed edges (elephant foot)
        minkowski() {
            linear_extrude(height = eps) offset(delta = -foot_chamfer) footprint();
            cylinder(r1 = 0, r2 = foot_chamfer, h = foot_chamfer, $fn = 16);
        }
        // Ring with chamfered front edge
        translate([0, 0, foot_chamfer])
            cylinder(r = ring_r, h = plate_t - edge_chamfer - foot_chamfer);
        translate([0, 0, plate_t - edge_chamfer])
            cylinder(r1 = ring_r, r2 = ring_r - edge_chamfer, h = edge_chamfer);
        // Screw tabs
        translate([0, 0, foot_chamfer])
            linear_extrude(height = tab_t - foot_chamfer) tab_outline();
    }
}

translate([0, axis_h, 0])
difference() {
    body();

    // Pocket for the base flange (open on the baseboard side = bed),
    // with a lead-in chamfer that also cancels elephant foot
    translate([0, 0, -eps]) cylinder(r = pocket_r, h = pocket_depth + eps);
    translate([0, 0, -eps]) cylinder(r1 = pocket_r + foot_chamfer, r2 = pocket_r, h = foot_chamfer + eps);

    // Through hole for the step and stem, chamfered on the front
    cylinder(r = hole_r, h = plate_t + eps);
    translate([0, 0, plate_t - hole_chamfer])
        cylinder(r1 = hole_r, r2 = hole_r + hole_chamfer + eps, h = hole_chamfer + eps);

    // Screw holes with countersink on the tab's front face
    for (sx = [-1, 1])
        translate([sx * screw_dx, 0, 0]) {
            translate([0, 0, -eps]) cylinder(d = screw_d, h = tab_t + 2 * eps);
            translate([0, 0, tab_t - (head_d - screw_d) / 2])
                cylinder(d1 = screw_d, d2 = head_d, h = (head_d - screw_d) / 2 + eps);
        }
}
