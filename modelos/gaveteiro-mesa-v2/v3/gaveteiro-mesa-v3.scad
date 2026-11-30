// Under-desk drawers v3 - drawers hanging from printed rails (no housing).
//
// v3: horizontal runner. Up to v2.5 the arm rested on a 45 deg plate: every newton of load
// became an equal sideways push that the hook (lip + fence) had to hold, and the v2.4 fit
// test still slipped out with a slight tilt. Now the arm is horizontal and rests on a
// horizontal shelf of the rail, with a roof above it (a C channel open towards the drawer
// wall): the load only presses the arm down, there is no sideways push, and to come out the
// arm would have to slide sideways off the whole shelf (the drawer walls would have to bend
// ~8 mm). On top of that, the arm tip turns down into a lip that sits in a groove of the
// shelf: to slide out sideways the lip would have to climb out of the groove, and the roof
// right above the arm does not let it rise. The roof also holds the back of the drawer down
// when it is open (no tipping).
// The drawer now prints upside down (open top on the bed): arms, front panel and back wall
// all end at the arm top, so the arms lie flat on the bed and nothing overhangs. Because
// of that the MDF panel rests on a 45 deg chamfer instead of a flat ledge, and the finger
// notch is a 45 deg trapezoid. The front panel ends at the arm top (12 mm under the
// tabletop); an optional valance on the rail pair hides the rails from the front.
// Kept from v2.4/v2.5: spring catch in the rail pair (the back wall now hits the hook
// directly, through a notch for the blade), rail positions, screws, truss.
//
// v2.2: rail web 2.5 -> 4 mm (FEA). v2.3: truss fitted to the rail length, rails shortened
// to 140 mm (front) and 100 mm (side).
//
// Each drawer hangs from two rails screwed to the underside of the tabletop. The top of
// each drawer side wall turns inwards into a horizontal "arm" that slides in the C channel
// of the rail. The drawer bottom is a 150 x 210 x 3 mm MDF panel.
//
//   - front drawer: opens to the front
//   - side drawers: open to the outer side edge of the desk
//
// The rail next to the leg column stays on the wood, just before the metal bracket (aba);
// the drawer passes under the bracket (everything there is >= 9 mm below the tabletop).
//
// Print: rails standing (rail length vertical, entrance on the bed), drawers upside down
// (open top on the bed). No supports anywhere.

/* [Part to render] */
// assembly | section | profile | front_drawer | front_rails | side_drawer | side_rails | fit_test
part = "assembly";
// Drawer opening in the assembly view (0 = closed, 1 = fully open)
assembly_open = 0.6;

/* [Desk] */
space_width = 170;          // desk side edge to the leg column face (mm)
bracket_width = 25;         // metal bracket (aba) width from the column (mm)
bracket_drop = 7;           // bracket + bolt heads below the tabletop (mm)
bracket_end_gap = 60;       // free tabletop in front of / behind the bracket (mm)
desk_depth = 800;           // tabletop depth (mm)
rail_margin = 1;            // rail web to bracket edge (mm)
front_setback = 20;         // front drawer set back from the desk front edge (mm)
module_gap = 10;            // gap between drawers along the desk depth (mm)
side_count = 2;             // number of side drawers

/* [MDF bottom panel] */
panel_w = 150;              // panel short side (mm)
panel_l = 210;              // panel long side (mm)
panel_t = 3;                // panel thickness (mm)
panel_clear = 0.5;          // gap around the panel, each side (mm)

/* [Drawer] */
hang_depth = 110;           // tabletop to drawer bottom (mm)
wall = 1.6;                 // drawer side and back walls (mm)
front_t = 2.4;              // front panel (mm)
corner_r = 2;               // rounded vertical outer corners (hides the seam) (mm)
front_chamfer = 0.8;        // chamfer on the top edge of the front panel (mm)
ledge_w = 4;                // 45 deg chamfer that carries the MDF panel, width (mm)
ledge_t = 1.2;              // flat bottom ring under the chamfer (mm)
grip_width = 60;            // finger notch width at the top edge (mm)
grip_depth = 21;            // finger notch depth; 45 deg sides, bottom = width - 2 * depth (mm)
grip_round = 2;             // finger notch corner rounding (mm)

/* [Rail and arm profile] */
arm_reach = 12;             // drawer wall outer face to rail web (mm)
top_clear = 9;              // rail roof top below the tabletop (bracket 7 + 2) (mm)
roof_t = 2.4;               // rail roof over the arm (mm)
arm_t = 3.0;                // drawer arm thickness (mm)
lip_t = 2.4;                // lip turned down at the arm tip (mm)
lip_h = 3;                  // lip depth below the arm = how far it sits in the groove (mm)
groove_floor = 2.4;         // shelf material under the groove (mm)
shelf_gusset = 2;           // 45 deg gusset under the shelf, at the web (mm)
slide_clear = 0.5;          // gap arm <-> shelf and arm <-> roof (mm)
web_t = 4;                  // rail web (mm)
flange_w = 16;              // mounting flange width beyond the web (mm)
flange_t = 3;               // mounting flange thickness (mm)
tip_gap = 1;                // arm tip to rail web (mm)
lower_gap = 0.8;            // shelf and roof edge to the drawer wall (mm)
slot_lead = 0.8;            // lead-in of the C channel at the rail entrance (mm)
lead_len = 4;               // length of the lead-in (mm)
rail_front = 3;             // rail starts this far behind the drawer front face (mm)
// Rails shorter than the drawer save filament: fully open, the arm uses only the first
// (1 - max_open_ratio) * drawer length of the rail; the roof keeps it from tipping.
front_rail_max = 140;       // front rail pair length, at most (mm)
side_rail_max = 100;        // side rail pair length, at most (mm)
rail_min_margin = 15;       // rail length kept beyond the arm end when fully open (mm)
valance = true;             // strip on the rail pair entrance that hides the rails
valance_t = 2;              // valance thickness (mm)
valance_clear = 1;          // valance bottom above the drawer top (mm)

/* [Stop: spring catch in the rail pair] */
// A thin blade hangs from the truss entrance bar, with a hook at its free end. Going in,
// the back wall pushes the hook aside on its 45 deg ramp (the blade passes through a notch
// in the back wall) and the blade springs back; coming out, the back wall hits the flat
// face of the hook at max_open_ratio. That push runs along the blade towards its root and
// turns the hook further in, so it holds. To take the drawer out, push the blade aside.
max_open_ratio = 0.7;       // fraction of the drawer length that comes out
tab_w = 30;                 // back wall pad next to the blade notch, width (mm)
tab_out = 2.4;              // pad thickening outwards, beyond the back wall (mm)
tab_h = 14;                 // pad height from the drawer top (mm)
catch_t = 2.0;              // spring blade thickness (mm)
catch_gap = 0.8;            // blade top below the truss (mm)
catch_drop = 18;            // blade bottom below the tabletop (mm)
catch_side_gap = 1;         // blade to the edge of the back wall pad (mm)
catch_hook = 4.5;           // hook depth from the blade face (mm)
catch_max_strain = 0.015;   // bending strain allowed while the hook is pushed aside
notch_clear = 1;            // blade notch in the back wall: clearance (mm)

/* [Screws] */
screw_d = 3.8;              // hole for 3.5 mm countersunk wood screws (mm)
screw_head_d = 7.5;         // countersink diameter (mm)
screw_end = 15;             // first screw from each rail end (mm)

/* [Truss joining a rail pair] */
// The rail pair prints standing (rail length vertical): a bottom bar plus 45 deg zigzag
// struts, all flush with the tabletop, keep both rails at the right spacing.
bar_w = 10;                 // bottom bar width (mm)
strut_w = 8;                // zigzag strut width (mm)
bar_t = 2;                  // bar / strut thickness, flush with the tabletop (mm)
bar_overlap = 5;            // overlap onto each rail flange (mm)

rail_clear = 2;             // back wall below / beside the rails (mm)

/* [Print] */
foot_chamfer = 0.4;         // elephant foot chamfer (mm)
$fn = 48;

eps = 0.01;
s2 = sqrt(2);

// ---------------------------------------------------------------- derived values

// Profile (u: from the rail web towards the drawer wall, v: up, 0 = tabletop).
v_roof_top  = -top_clear;
v_roof_bot  = v_roof_top - roof_t;
v_arm_top   = v_roof_bot - slide_clear;       // = drawer top
v_arm_bot   = v_arm_top - arm_t;
v_shelf_top = v_arm_bot - slide_clear;
u_lip_out   = tip_gap + lip_t;                 // lip outer face
u_groove    = u_lip_out + slide_clear;        // groove outer edge (shelf top starts here)
v_groove    = v_shelf_top - lip_h - slide_clear;   // groove floor
v_shelf_bot = v_groove - groove_floor;
rail_bottom = v_shelf_bot - shelf_gusset;     // lowest rail point (v)
u_low = arm_reach - wall - lower_gap;         // shelf and roof reach
bearing = u_low - u_groove;                   // arm on the shelf top, across

H = hang_depth + v_arm_top;                               // drawer height
clear_top = hang_depth + rail_bottom - rail_clear;        // back wall top under the rails
x_rail_zone = arm_reach + web_t + rail_clear;             // low back wall, from each side
valance_drop = -v_arm_top - valance_clear;                // valance height below the tabletop
panel_z = ledge_t + ledge_w - panel_clear;                // MDF panel bottom on the chamfer

inner_w = panel_w + 2 * panel_clear;
inner_l = panel_l + 2 * panel_clear;

// Front drawer: panel short side across. Side drawers: panel long side across.
front_W = inner_w + 2 * wall;
front_L = inner_l + front_t + wall;
side_W = inner_l + 2 * wall;
side_L = inner_w + front_t + wall;

rail_x_max = space_width - bracket_width - rail_margin;  // rail web next to the bracket
front_rail_len = min(front_L - rail_front - 2, front_rail_max);
side_rail_len = min(side_L - rail_front - 2, rail_x_max - 1 - rail_front, side_rail_max);

// shortest rail that still carries the arm end when the drawer is fully open
function rail_min(L) = (1 - max_open_ratio) * L - rail_front + rail_min_margin;
assert(front_rail_len >= max(rail_min(front_L), 3 * screw_end),
       "front rails too short for the open drawer");
assert(side_rail_len >= max(rail_min(side_L), 3 * screw_end),
       "side rails too short for the open drawer");
assert(-v_arm_top >= bracket_drop + 2, "drawer top too close to the bracket");
assert(catch_drop + v_arm_top >= 5, "catch overlaps the back wall by less than 5 mm");
assert(catch_hook - catch_side_gap >= 3, "catch hook overlaps the back wall by less than 3 mm");
assert(bearing >= 5, "arm rests on less than 5 mm of shelf");
assert(lip_h > 2 * slide_clear + 1, "lip could rise out of the groove under the roof");
assert(grip_width - 2 * grip_depth + 2 * grip_round * tan(22.5) <= 20,
       "finger notch bottom wider than a 20 mm bridge");
assert(x_rail_zone - wall <= 20, "low back wall corner wider than a 20 mm bridge");

// Stop face of the catch hook, along the rail from its entrance: meets the back wall inner
// face when the drawer is open max_open_ratio.
function catch_y(L) = L - wall - max_open_ratio * L - rail_front;
// Bending strain of the free blade when the hook is pushed clear of the back wall.
function catch_strain(L) = 3 * catch_t * (catch_hook - catch_side_gap + 0.5)
                           / (2 * pow(catch_y(L) - bar_w, 2));
assert(catch_strain(front_L) <= catch_max_strain, "front catch blade too short (strain)");
assert(catch_strain(side_L) <= catch_max_strain, "side catch blade too short (strain)");

// Blade face towards the pad (drawer x), same for the rails and the drawer.
function catch_x(W) = W / 2 + tab_w / 2 + catch_side_gap;
// Blade notch in the back wall: from the pad edge to past the pushed-aside blade.
notch_w = catch_side_gap + catch_t + (catch_hook - catch_side_gap) + notch_clear;
notch_depth = catch_drop + notch_clear + v_arm_top;       // from the drawer top
assert(notch_w <= 20, "blade notch wider than a 20 mm bridge");

// ---------------------------------------------------------------- 2D profile helpers

// Rail profile: flange on the tabletop, web, roof and shelf (C channel open towards +u);
// the shelf has a groove along the web for the arm lip.
module rail_2d() {
    translate([-web_t - flange_w, -flange_t]) square([web_t + flange_w, flange_t]);   // flange
    translate([-web_t, rail_bottom]) square([web_t, -rail_bottom]);                 // web
    translate([-eps, v_roof_bot]) square([u_low + eps, roof_t]);                    // roof
    translate([-eps, v_shelf_bot]) square([u_groove + eps, groove_floor]);          // groove floor
    translate([u_groove - eps, v_shelf_bot]) square([u_low - u_groove + eps, v_shelf_top - v_shelf_bot]); // shelf
    polygon([[-eps, v_shelf_bot + eps], [shelf_gusset, v_shelf_bot + eps],
             [-eps, v_shelf_bot - shelf_gusset]]);                                  // gusset
}

// Free space of the C channel (part 0) and of the groove (part 1), opened by `open`
// (lead-in). Kept apart so each lead-in hull stays inside its own space.
module slot_2d(open = 0, piece = 0) {
    if (piece == 0)
        translate([0, v_shelf_top - open]) square([u_low + 1, v_roof_bot - v_shelf_top + 2 * open]);
    else
        translate([0, v_groove - open]) square([u_groove + open, v_shelf_top - v_groove + 1]);
}

// Drawer arm: horizontal, from the wall outer face to the tip, lip turned down at the tip.
module arm_2d() {
    translate([tip_gap, v_arm_bot]) square([arm_reach - tip_gap, arm_t]);
    translate([tip_gap, v_arm_bot - lip_h]) square([lip_t, lip_h + eps]);
}

// Teardrop pointing to +y (up when the rail prints standing).
module teardrop_up(d) {
    r = d / 2;
    hull() {
        circle(r = r);
        polygon([[-r * cos(45), r * sin(45)], [0, r * s2], [r * cos(45), r * sin(45)]]);
    }
}

// Extrude a 2D (u, v) profile along +y over [y0, y1]; u -> x, v -> z.
module along_y(y0, y1) {
    translate([0, y1, 0]) rotate([90, 0, 0]) linear_extrude(y1 - y0) children();
}

// ---------------------------------------------------------------- rail

function screw_ys(len) = len > 150
    ? [screw_end, len / 2, len - screw_end]
    : [screw_end, len - screw_end];

// Rail in its own frame: web inner face at x = 0, channel opens towards +x, entrance at
// y = 0, tabletop at z = 0 (the rail hangs below it).
module rail(len) {
    difference() {
        along_y(0, len) rail_2d();
        // lead-in: roof, shelf and groove chamfered at the entrance
        for (piece = [0, 1]) hull() {
            along_y(-1, 0) slot_2d(slot_lead, piece);
            along_y(lead_len, lead_len + eps) slot_2d(0, piece);
        }
        for (y = screw_ys(len)) translate([-web_t - flange_w / 2, y, 0]) {
            translate([0, 0, -flange_t - 1]) linear_extrude(flange_t + 2) teardrop_up(screw_d);
            translate([0, 0, -flange_t - eps])
                linear_extrude((screw_head_d - screw_d) / 2, scale = screw_d / screw_head_d)
                    teardrop_up(screw_head_d);
        }
    }
}

// Rail pair of a drawer joined by a truss (one printed part, sets spacing and parallelism).
// Drawer coordinates: tabletop at z = hang_depth, rails start at y = rail_front.
module drawer_rails(W, L, len) {
    x0 = arm_reach + web_t + flange_w - bar_overlap;     // truss edge on the left flange
    x1 = W - x0;                                         // truss edge on the right flange
    xs = x0 + strut_w / 2;                               // strut end on the left
    xm = W / 2;
    d = xm - xs;                                         // 45 deg: rise = run
    // Zigzag centre -> rails -> centre ... fitted to the rail: an odd number of steps, so it
    // starts on the bottom bar centre and ends on both far rail ends. Each step rises at
    // least d, so every strut is at 45 deg or steeper when the pair prints standing.
    span = len - bar_w;                                  // bottom bar centre to far end node
    fit = floor(span / d);
    steps = max(1, 2 * floor((fit - 1) / 2) + 1);
    dy = span / steps;
    assert(dy >= d, "truss struts would be shallower than 45 deg");
    module node(x, y) translate([x, y]) square(strut_w, center = true);
    translate([0, rail_front, hang_depth]) {
        translate([W - arm_reach, 0, 0]) rail(len);
        translate([arm_reach, 0, 0]) mirror([1, 0, 0]) rail(len);
        // truss, flush with the tabletop
        translate([0, 0, -bar_t]) linear_extrude(bar_t) intersection() {
            union() {
                translate([x0, 0]) square([x1 - x0, bar_w]);                    // bottom bar
                // zigzag: centre -> both rails -> centre -> ... -> both far rail ends
                for (i = [0 : steps - 1], xe = [xs, W - xs]) {
                    xa = i % 2 == 0 ? xm : xe;
                    xb = i % 2 == 0 ? xe : xm;
                    hull() { node(xa, bar_w / 2 + i * dy); node(xb, bar_w / 2 + (i + 1) * dy); }
                }
            }
            translate([x0, 0]) square([x1 - x0, len]);
        }
        // valance: hides the rails above the drawer front (lies on the bed when printing)
        if (valance) translate([0, 0, -valance_drop]) cube([W, valance_t, valance_drop]);
        // spring catch: blade rooted on the entrance bar, hook at its free end
        yc = catch_y(L);
        translate([catch_x(W), 0, -catch_drop]) {
            cube([catch_t, bar_w, catch_drop]);                                   // root
            cube([catch_t, yc, catch_drop - bar_t - catch_gap]);                  // blade
            linear_extrude(catch_drop - bar_t - catch_gap)                        // hook
                polygon([[eps, yc], [-catch_hook, yc], [eps, yc - catch_hook - eps]]);
        }
    }
}

// ---------------------------------------------------------------- drawer

// Arm on the +x side of a drawer of width W, in drawer coordinates (bottom at z = 0).
module arm_right(W, L) {
    translate([W - arm_reach, 0, hang_depth]) along_y(0, L) arm_2d();
}

// Pad on the back wall next to the blade notch, thickened outwards (the MDF panel still
// goes in from the top). It and the back wall take the hook when the drawer is open.
module back_pad(W, L) {
    translate([catch_x(W) - catch_side_gap - tab_w, L - eps, H - tab_h])
        cube([tab_w, tab_out + eps, tab_h]);
}

// Outer envelope of a drawer: rounded vertical corners, elephant-foot chamfer at the top
// (the drawer prints upside down, so its top is on the bed).
module drawer_clip(W, L) {
    module footprint(inset) {
        offset(r = corner_r) offset(delta = -corner_r - inset) square([W, L]);
    }
    hull() {
        translate([0, 0, -1]) linear_extrude(H + 1 - foot_chamfer) footprint(0);
        translate([0, 0, H - eps]) linear_extrude(eps) footprint(foot_chamfer);
    }
}

// Bottom ring: flat ring plus a 45 deg chamfer that carries the MDF panel (no overhang
// when the drawer prints upside down).
module ledge(W, L) {
    x0 = wall; x1 = W - wall; y0 = front_t; y1 = L - wall;
    h = ledge_t + ledge_w;
    difference() {
        translate([x0 - eps, y0 - eps, 0]) cube([x1 - x0 + 2 * eps, y1 - y0 + 2 * eps, h]);
        hull() {
            translate([x0 + ledge_w, y0 + ledge_w, -1])
                cube([x1 - x0 - 2 * ledge_w, y1 - y0 - 2 * ledge_w, ledge_t + 1]);
            translate([x0, y0, h]) cube([x1 - x0, y1 - y0, 1]);
        }
    }
}

// Drawer: front face at y = 0, bottom at z = 0, x in [0, W], top at z = H.
module drawer(W, L) {
    back_pad(W, L);
    intersection() {
    drawer_clip(W, L);
    difference() {
        union() {
            ledge(W, L);
            for (x = [0, W - wall]) translate([x, 0, 0]) cube([wall, L, H]);        // side walls
            // back wall: full height in the middle, under the rails at the sides
            translate([0, L - wall, 0]) cube([W, wall, clear_top]);
            translate([x_rail_zone, L - wall, 0]) cube([W - 2 * x_rail_zone, wall, H]);
            cube([W, front_t, H]);                                                  // front panel
            arm_right(W, L);
            translate([W, 0, 0]) mirror([1, 0, 0]) arm_right(W, L);
        }
        // finger notch at the top of the front panel: 45 deg sides, short flat bottom
        translate([W / 2, front_t + 1, 0]) rotate([90, 0, 0]) linear_extrude(front_t + 2)
            offset(r = grip_round) offset(delta = -grip_round)
                polygon([[-grip_width / 2 - 5, H + 5], [grip_width / 2 + 5, H + 5],
                         [grip_width / 2, H], [grip_width / 2 - grip_depth, H - grip_depth],
                         [-grip_width / 2 + grip_depth, H - grip_depth], [-grip_width / 2, H]]);
        // chamfer on the top front edge
        translate([-1, 0, 0]) multmatrix([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]])
            linear_extrude(W + 2)
                polygon([[-1, H - front_chamfer - 1], [-1, H + 1], [front_chamfer + 1, H + 1]]);
        // notch for the catch blade (it passes the back wall when the drawer goes in or out)
        translate([catch_x(W) - catch_side_gap, L - wall - 1, H - notch_depth])
            cube([notch_w, wall + 2, notch_depth + 1]);
    }
    }
}

// ---------------------------------------------------------------- fit test

// Short rail + short drawer wall with the arm, to check the arm sliding in the channel
// before printing a full drawer. Slide the coupon into the rail from the lead-in end.
test_len = 50;
test_wall_h = 25;           // coupon wall height below the arm (mm)

module fit_test() {
    // rail, printed standing like the real rails (entrance on the bed)
    rail_standing() rail(test_len);
    // coupon: arm + wall, printed upside down like the drawer (arm on the bed)
    translate([60, 0, v_arm_top]) rotate([0, 180, 0])
        along_y(0, test_len) {
            arm_2d();
            translate([arm_reach - wall, v_arm_top - test_wall_h]) square([wall, test_wall_h]);
        }
}

// MDF panel (for the assembly view only).
module panel(W, L) {
    color("Tan") translate([wall + panel_clear, front_t + panel_clear, panel_z])
        cube([W - 2 * wall - 2 * panel_clear, L - front_t - wall - 2 * panel_clear, panel_t]);
}

// ---------------------------------------------------------------- assembly

front_x_right = rail_x_max + arm_reach;      // front drawer right outer face
front_x0 = front_x_right - front_W;

module front_frame() { translate([front_x0, front_setback, -hang_depth]) children(); }

function side_y0(k) = front_setback + front_L + module_gap + k * (side_W + module_gap);
module side_frame(k) { translate([0, side_y0(k) + side_W, -hang_depth]) rotate([0, 0, -90]) children(); }

module drawer_set(W, L, rail_len, open) {
    color("WhiteSmoke") drawer_rails(W, L, rail_len);
    translate([0, -open * max_open_ratio * L, 0]) {
        color("SteelBlue") drawer(W, L);
        panel(W, L);
    }
}

module context() {
    %translate([-30, -10, 0]) cube([space_width + 230, desk_depth + 10, 25]);
    color("DimGray") translate([space_width - bracket_width, bracket_end_gap, -bracket_drop])
        cube([bracket_width + 60, desk_depth - 2 * bracket_end_gap, bracket_drop]);
    color("DimGray") translate([space_width, desk_depth / 2 - 35, -300]) cube([60, 70, 300]);
}

module assembly() {
    context();
    front_frame() drawer_set(front_W, front_L, front_rail_len, assembly_open);
    for (k = [0 : side_count - 1])
        side_frame(k) drawer_set(side_W, side_L, side_rail_len, k == 0 ? assembly_open : 0);
}

// Cross-section through the front drawer (closed), seen from the front.
module section() {
    intersection() {
        union() {
            front_frame() drawer_set(front_W, front_L, front_rail_len, 0);
            translate([-10, 0, 0]) cube([space_width + 70, desk_depth, 18]);
            color("DimGray") translate([space_width - bracket_width, 0, -bracket_drop])
                cube([bracket_width + 40, desk_depth, bracket_drop]);
            color("DimGray") translate([space_width, 0, -130]) cube([40, desk_depth, 130]);
        }
        translate([-20, 120, -150]) cube([space_width + 100, 2, 200]);
    }
}

// 2D close-up of the right rail and arm (u right, v up), for previews.
module profile() {
    color("LightGray") translate([-30, 0]) square([60, 3]);                       // tabletop
    color("DimGray") translate([1, -bracket_drop]) square([30, bracket_drop]);   // bracket
    color("SteelBlue") rail_2d();
    color("Orange") arm_2d();
    color("Orange") translate([arm_reach - wall, v_arm_top - 30]) square([wall, 30]);
}

// ---------------------------------------------------------------- print orientation

// Rails print standing: rail length vertical, entrance on the bed. The profile
// is then a plain 2D layer: no overhangs, smooth and accurate sliding faces.
// Input frame: rail entrance at y = 0, tabletop at z = 0.
module rail_standing() {
    rotate([90, 0, 0]) children();
}

module rails_print(W, L, len) {
    rail_standing() translate([0, -rail_front, -hang_depth]) drawer_rails(W, L, len);
}

// Drawers print upside down (open top on the bed), turned about y so the part is not
// mirrored.
module drawer_print(W, L) {
    translate([W, 0, H]) rotate([0, 180, 0]) drawer(W, L);
}

if (part == "assembly") assembly();
else if (part == "section") section();
else if (part == "profile") profile();
else if (part == "front_drawer") drawer_print(front_W, front_L);
else if (part == "front_rails") rails_print(front_W, front_L, front_rail_len);
else if (part == "side_drawer") drawer_print(side_W, side_L);
else if (part == "side_rails") rails_print(side_W, side_L, side_rail_len);
else if (part == "fit_test") fit_test();
echo(H = H, v_arm_top = v_arm_top, bearing = bearing, rail_bottom = rail_bottom,
     clear_top = clear_top, notch_w = notch_w, notch_depth = notch_depth);
echo(front_catch_y = catch_y(front_L), front_catch_strain = catch_strain(front_L),
     side_catch_y = catch_y(side_L), side_catch_strain = catch_strain(side_L));
