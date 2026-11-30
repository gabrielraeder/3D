// Under-desk drawers v2.5 - drawers hanging from printed rails (no housing).
//
// v2.5: stronger hook. The v2.4 fit test held a straight pull but the lip slipped past
// the fence with a slight tilt. Lip 4 -> 7 mm tall and 2 -> 2.4 mm thick, fence 2 -> 3 mm,
// bridge 2.4 -> 3 mm. The side walls end 3.2 mm lower; the stop and the notch are unchanged.
//
// v2.4: hooked arm. In v2.3 the arm only rested on the 45 deg lower plate: the load pushed
// the arm down and outwards along the slope, and only the stiffness of the drawer walls kept
// it in (with weight the walls spread and the drawer fell out). Now the arm tip turns up
// into a vertical lip that runs in a closed groove of the rail (web + bridge + fence): the
// fence takes the outward push, so the arm can no longer slide out of the slot.
// The rail detent (tooth + bump) is gone: it did not let the arm in from the rail end. The
// drawer now slides in freely; a tab on its back wall clicks past a spring catch built into
// the rail pair (no extra hole in the desk) and stops on it when the drawer is 70 % open.
// Finger notch 40 x 15 -> 60 x 22 mm.
//
// v2.2: rail web 2.5 -> 4 mm (FEA: half the web stress, rail mouth deflection with a 2 kg
// drawer 70 % open 1.31 -> 0.58 mm). The web grows away from the slot: slot fit unchanged.
// v2.3: the truss zigzag is fitted to the rail length and ends on the far rail ends (no
// struts cut off in the air); struts at 45 deg or steeper, fewer of them. Rails shortened
// to 140 mm (front) and 100 mm (side): the arm needs only the rail entrance when open.
//
// Each drawer hangs from two rails screwed to the underside of the tabletop. The top of
// each drawer side wall turns inwards at 45 deg into an "arm" that slides in a 45 deg slot
// of the rail. The drawer bottom is a 150 x 210 x 3 mm MDF panel resting on a ledge.
//
//   - front drawer: opens to the front
//   - side drawers: open to the outer side edge of the desk
//
// The rail next to the leg column stays on the wood, just before the metal bracket (aba);
// the drawer passes under the bracket (everything there is >= 9 mm below the tabletop).
//
// Print: rails standing (rail length vertical, entrance on the bed), drawers on their bottom,
// No supports anywhere.

/* [Part to render] */
// assembly | section | front_drawer | front_rails | side_drawer | side_rails | fit_test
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
ledge_w = 4;                // ledge that carries the MDF panel (mm)
ledge_t = 1.2;              // ledge thickness (mm)
top_gap = 1;                // front panel top to tabletop (mm)
grip_width = 60;            // finger notch width (mm); v2.3 was 40
grip_depth = 22;            // finger notch depth (mm); v2.3 was 15

/* [Rail and arm profile] */
arm_reach = 12;             // drawer wall outer face to rail web (mm)
top_clear = 9;              // rail top over the slot below the tabletop (bracket 7 + 2) (mm)
plate_t = 2.4;              // rail plates, measured across (mm)
arm_t = 2.0;                // drawer arm, measured across (mm)
slide_clear = 0.5;          // gap arm <-> rail plates (across) and lip <-> fence (mm)
web_t = 4;                  // rail web (mm); v2.1 was 2.5
flange_w = 16;              // mounting flange width beyond the web (mm)
flange_t = 3;               // mounting flange thickness (mm)
tip_gap = 1;                // arm lip to rail web (mm)
// Hook (v2.4): vertical lip on the arm tip, running in a closed groove of the rail.
lip_t = 2.4;                // lip thickness (mm); v2.4 was 2
lip_h = 7;                  // lip height above the arm top face = hook engagement (mm); v2.4 was 4
lip_top_clear = 1;          // lip top to groove ceiling (mm)
bridge_t = 3;               // rail bridge over the groove (mm); v2.4 was 2.4
fence_t = 3;                // rail fence outboard of the lip (mm); v2.4 was 2
fence_lead = 0.8;           // fence lead-in at the rail entrance (mm)
lower_gap = 0.8;            // rail lower plate to drawer wall (mm)
rail_front = 3;             // rail starts this far behind the drawer front face (mm)
lead_len = 4;               // length of the fence lead-in (mm)
// Rails shorter than the drawer save filament: fully open, the arm uses only the first
// (1 - max_open_ratio) * drawer length of the rail; the hook keeps it from tipping.
front_rail_max = 140;       // front rail pair length, at most (mm)
side_rail_max = 100;        // side rail pair length, at most (mm)
rail_min_margin = 15;       // rail length kept beyond the arm end when fully open (mm)

/* [Stop: spring catch in the rail pair] */
// v2.4: no detent in the rail slot (the drawer slides in freely from the rail entrance).
// A tab on the back wall meets a spring catch: a thin blade hanging from the truss entrance
// bar, with a hook at its free end. Going in, the tab pushes the hook aside on its 45 deg
// ramp and the blade springs back; coming out, the tab hits the flat face of the hook at
// max_open_ratio. That push runs along the blade towards its root and turns the hook further
// into the tab, so it holds. To take the drawer out, push the blade aside with a finger.
max_open_ratio = 0.7;       // fraction of the drawer length that comes out
tab_top_clear = 10;         // tab top below the tabletop (under the bracket: 7 + 3) (mm)
tab_w = 30;                 // tab width (mm)
tab_out = 2.4;              // tab thickening outwards, beyond the back wall (mm)
catch_t = 2.0;              // spring blade thickness (mm)
catch_gap = 0.8;            // blade top below the truss (mm)
catch_drop = 16;            // blade bottom below the tabletop (mm)
catch_side_gap = 1;         // blade to the side of the tab (mm)
catch_hook = 4.5;           // hook depth from the blade face (mm)
catch_max_strain = 0.015;   // bending strain allowed while the hook is pushed aside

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

rail_clear = 2;             // back wall top below the lowest rail point (mm)

/* [Print] */
foot_chamfer = 0.4;         // elephant foot chamfer (mm)
$fn = 48;

eps = 0.01;
s2 = sqrt(2);

// ---------------------------------------------------------------- derived values

// Profile lines v = c - u (u: towards the drawer wall, v: up, 0 = tabletop).
v_groove_top = -top_clear - bridge_t;        // groove ceiling (v)
v_lip_top = v_groove_top - lip_top_clear;    // lip top (v)
u_lip_out = tip_gap + lip_t;                 // lip outer face (u)
u_fence_in = u_lip_out + slide_clear;        // fence inner face (u)
u_fence_out = u_fence_in + fence_t;          // fence outer face (u)
c_arm_top = v_lip_top - lip_h + u_lip_out;   // arm top face meets the lip lip_h below its top
c_up_bot  = c_arm_top + slide_clear * s2;    // fence bottom
c_arm_bot = c_arm_top - arm_t * s2;
c_low_top = c_arm_bot - slide_clear * s2;
c_low_bot = c_low_top - plate_t * s2;
u_low = arm_reach - wall - lower_gap;        // lower plate reach
rail_bottom = c_low_bot - u_low;             // lowest rail point (v)
wall_top = hang_depth + c_arm_top - arm_reach;          // side wall top (drawer z)
clear_top = hang_depth + rail_bottom - rail_clear;      // back wall top, under the rails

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
assert(hang_depth - tab_top_clear > clear_top + 5, "no room for the stop tab");
assert(catch_drop - tab_top_clear >= 5, "catch overlaps the tab by less than 5 mm");
assert(catch_hook - catch_side_gap >= 3, "catch hook overlaps the tab by less than 3 mm");

// Stop face of the catch hook, along the rail from its entrance: meets the back wall inner
// face when the drawer is open max_open_ratio.
function catch_y(L) = L - wall - max_open_ratio * L - rail_front;
// Bending strain of the free blade when the hook is pushed clear of the tab.
function catch_strain(L) = 3 * catch_t * (catch_hook - catch_side_gap + 0.5)
                           / (2 * pow(catch_y(L) - bar_w, 2));
assert(catch_strain(front_L) <= catch_max_strain, "front catch blade too short (strain)");
assert(catch_strain(side_L) <= catch_max_strain, "side catch blade too short (strain)");

// ---------------------------------------------------------------- 2D profile helpers

// Band between lines v = c1 - u and v = c2 - u (c1 > c2), for u in [u0, u1].
module band(c1, c2, u0, u1) {
    polygon([[u0, c1 - u0], [u1, c1 - u1], [u1, c2 - u1], [u0, c2 - u0]]);
}

module rail_2d() {
    translate([-web_t - flange_w, -flange_t]) square([web_t + flange_w, flange_t]);   // flange
    translate([-web_t, c_low_bot]) square([web_t, -c_low_bot]);                     // web
    band(c_low_top, c_low_bot, -eps, u_low);                                        // lower plate
    translate([-eps, v_groove_top]) square([u_fence_out + eps, bridge_t]);          // bridge
}

// Fence outboard of the lip: hangs from the bridge, 45 deg bottom parallel to the arm.
// `open` moves the inner face outwards (lead-in at the rail entrance).
module fence_2d(open = 0) {
    u0 = u_fence_in + open;
    polygon([[u0, v_groove_top + eps], [u_fence_out, v_groove_top + eps],
             [u_fence_out, c_up_bot - u_fence_out], [u0, c_up_bot - u0]]);
}

// Drawer arm: 45 deg band from the wall top up to the tip, which turns straight up into
// the lip (the hook). Prints without supports: 45 deg underside, vertical lip on top.
module arm_2d() {
    polygon([[tip_gap, c_arm_bot - tip_gap], [tip_gap, v_lip_top],
             [u_lip_out, v_lip_top], [u_lip_out, c_arm_top - u_lip_out],
             [arm_reach, c_arm_top - arm_reach], [arm_reach, c_arm_bot - arm_reach]]);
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

// Rail in its own frame: web inner face at x = 0, slot opens towards +x, entrance at y = 0,
// tabletop at z = 0 (the rail hangs below it).
module rail(len) {
    difference() {
        union() {
            along_y(0, len) rail_2d();
            // fence with a lead-in at the entrance
            hull() {
                along_y(0, eps) fence_2d(fence_lead);
                along_y(lead_len, lead_len + eps) fence_2d();
            }
            along_y(lead_len, len) fence_2d();
        }
        for (y = screw_ys(len)) translate([-web_t - flange_w / 2, y, 0]) {
            translate([0, 0, -flange_t - 1]) linear_extrude(flange_t + 2) teardrop_up(screw_d);
            translate([0, 0, -flange_t - eps])
                linear_extrude((screw_head_d - screw_d) / 2, scale = screw_d / screw_head_d)
                    teardrop_up(screw_head_d);
        }
    }
}

// ---------------------------------------------------------------- drawer

// Arm on the +x side of a drawer of width W, in drawer coordinates (bottom at z = 0).
module arm_right(W, L) {
    translate([W - arm_reach, 0, hang_depth]) along_y(0, L) arm_2d();
}

// Stop tab in the middle of the back wall, rising above the back wall (which stays under the
// rails) to tab_top_clear below the tabletop. Thickened outwards only, so the MDF panel still
// goes in from the top; the outward step starts with a 45 deg chamfer (no overhang).
module stop_tab(W, L) {
    z0 = clear_top - eps;
    z1 = hang_depth - tab_top_clear;
    intersection() {
        translate([W / 2 - tab_w / 2, L - wall - 1, z0]) cube([tab_w, wall + tab_out + 2, z1 - z0]);
        // side profile: back wall thickness plus the outward thickening
        translate([-1, 0, 0]) multmatrix([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]])
            linear_extrude(W + 2)
                polygon([[L - wall, z0], [L, z0], [L + tab_out, z0 + tab_out],
                         [L + tab_out, z1], [L - wall, z1]]);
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
        // spring catch: blade rooted on the entrance bar, hook at its free end
        yc = catch_y(L);
        xb = W / 2 + tab_w / 2 + catch_side_gap;            // blade face towards the tab
        translate([xb, 0, -catch_drop]) {
            cube([catch_t, bar_w, catch_drop]);                                   // root
            cube([catch_t, yc, catch_drop - bar_t - catch_gap]);                  // blade
            linear_extrude(catch_drop - bar_t - catch_gap)                        // hook
                polygon([[eps, yc], [-catch_hook, yc], [eps, yc - catch_hook - eps]]);
        }
    }
}

// Outer envelope of a drawer: rounded vertical corners, elephant-foot chamfer at the base.
module drawer_clip(W, L, H) {
    module footprint(inset) {
        offset(r = corner_r) offset(delta = -corner_r - inset) square([W, L]);
    }
    hull() {
        linear_extrude(eps) footprint(foot_chamfer);
        translate([0, 0, foot_chamfer]) linear_extrude(H + 1) footprint(0);
    }
}

// Drawer: front face at y = 0, bottom at z = 0, x in [0, W].
module drawer(W, L) {
    H = hang_depth - top_gap;
    notch = min(grip_depth, H / 3);
    stop_tab(W, L);
    intersection() {
    drawer_clip(W, L, H);
    difference() {
        union() {
            // ledge ring carrying the MDF panel
            difference() {
                hull() {
                    translate([foot_chamfer, foot_chamfer, 0])
                        cube([W - 2 * foot_chamfer, L - 2 * foot_chamfer, ledge_t]);
                    translate([0, 0, foot_chamfer]) cube([W, L, ledge_t - foot_chamfer]);
                }
                translate([wall + ledge_w, front_t + ledge_w, -1])
                    cube([W - 2 * wall - 2 * ledge_w, L - front_t - wall - 2 * ledge_w, ledge_t + 2]);
            }
            // side walls (up to the arms)
            for (x = [0, W - wall]) translate([x, 0, 0]) cube([wall, L, wall_top]);
            // back wall, kept under the rails
            translate([0, L - wall, 0]) cube([W, wall, clear_top]);
            // front panel, up to just under the tabletop: hides the rails
            cube([W, front_t, H]);
            // arms
            arm_right(W, L);
            translate([W, 0, 0]) mirror([1, 0, 0]) arm_right(W, L);
        }
        // finger notch at the top of the front panel
        translate([W / 2, -1, H - notch])
            rotate([-90, 0, 0]) linear_extrude(front_t + 2)
                hull() {
                    translate([-grip_width / 2 + notch / 2, -notch / 2]) circle(d = notch);
                    translate([grip_width / 2 - notch / 2, -notch / 2]) circle(d = notch);
                    translate([-grip_width / 2, -notch - 1]) square([grip_width, 1]);
                }
        // chamfer on the top front edge
        translate([-1, 0, 0]) multmatrix([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]])
            linear_extrude(W + 2)
                polygon([[-1, H - front_chamfer - 1], [-1, H + 1], [front_chamfer + 1, H + 1]]);
    }
    }
}

// ---------------------------------------------------------------- fit test

// Short rail + short drawer wall with the hooked arm, to check the lip sliding in the groove
// before printing a full drawer. Slide the coupon into the rail from the lead-in end.
test_len = 50;

module fit_test() {
    // rail, printed standing like the real rails (entrance on the bed)
    rail_standing() rail(test_len);
    // coupon: drawer wall + arm, standing on a small foot (same orientation as the drawer)
    v0 = c_arm_top - arm_reach - 20;                     // wall bottom (v)
    translate([45, 0, -v0]) {
        along_y(0, test_len) {
            arm_2d();
            translate([arm_reach - wall, v0]) square([wall, c_arm_top - arm_reach - v0]);
            translate([arm_reach - 8, v0]) square([16, 2]);
        }
    }
}

// MDF panel (for the assembly view only).
module panel(W, L) {
    color("Tan") translate([wall + panel_clear, front_t + panel_clear, ledge_t])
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

if (part == "assembly") assembly();
else if (part == "section") section();
else if (part == "front_drawer") drawer(front_W, front_L);
else if (part == "front_rails") rails_print(front_W, front_L, front_rail_len);
else if (part == "side_drawer") drawer(side_W, side_L);
else if (part == "side_rails") rails_print(side_W, side_L, side_rail_len);
else if (part == "fit_test") fit_test();
echo(front_catch_y = catch_y(front_L), front_catch_strain = catch_strain(front_L),
     side_catch_y = catch_y(side_L), side_catch_strain = catch_strain(side_L));
