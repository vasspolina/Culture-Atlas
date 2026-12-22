"""Eastside Projects, 86 Heath Mill Lane, Digbeth, Birmingham. Artist-led gallery founded in 2008 by six artists, in a
former industrial warehouse on the west side of the lane, next door to the Central Taxi Parts garage; refitted in
2017-18 with K4 Architects (reopened 2018). Birmingham City University holds the lease of the whole building from the
Custard Factory and sublets it to Eastside Projects (a-n, 2018), so the record stands for the whole building.

A plain brick front about 14.6 m wide with a flat parapet, two glass doors and two round windows, behind which a
single-storey shed runs some 27 m back from the lane under steel-truss roofs with skylights, carried on one row of
columns down the middle (so two spans, each with its ridge running back from the lane, hidden behind the parapet).
At the back, on the north-east side, the Second Gallery and the toilets stand out past the main shed.

Sources: the OpenStreetMap outline (way 137322605, "Eastide Projects Art Gallery", 86 Heath Mill Lane, 408 m2); the
gallery's Visitor's Access Guide (April 2022): a street photograph of the front, the floor plan (main gallery about
27 by 15 m with the column row; Second Gallery and bathroom at the rear north-east) and an interior photograph of the
trusses and skylights. No dimension is published. Estimated: front parapet 7.0 m (from the doors, about 2.2 m, in
the photograph), shed eaves 4.8 m and ridges 6.6 m (below the parapet, which hides them), the rear Second Gallery
about 7.5 by 7 m and 4.5 m high, from the plan's proportions. The steel scaffold frame on the front is left out.

Frame: along runs north-east along the lane front (bearing 32) from the front's south-west corner; out runs to the
south-east, so the building lies at negative out (out = minus the depth from the lane). The four main corners are
the mapped ones, converted with Site.of.
"""

BEARING = 32
A = [-1.8821665, 52.4765003]   # mapped corner: front, south-west


def draw(h):
    s = h.site(BEARING, A[1], A[0])
    # Mapped corners, (along, out): front SW, front NE, rear NE (via the kink at the garage's back), rear SW.
    fsw = s.of(A)
    fne = s.of([-1.8820539, 52.4766127])
    kink = s.of([-1.8822344, 52.4767049])
    rne = s.of([-1.8823589, 52.4767637])
    rsw = s.of([-1.8824948, 52.4766547])
    W = 14.6        # front width (mapped)
    D = 27.0        # depth from the lane (mapped, 26.6 to 28.0)
    PAR = 1.0       # thickness given to the brick front block

    p = []
    # The brick front with its parapet.
    p.append(h.part(s.ring([fsw, fne, (fne[0] - 0.2, fne[1] - PAR), (fsw[0] - 0.2, fsw[1] - PAR)]), 0, 7.0))
    # Two shed spans behind it, ridges running back from the lane; the column row splits the width in half.
    mid_f = ((fsw[0] + fne[0]) / 2, (fsw[1] + fne[1]) / 2)
    mid_r = ((rsw[0] + rne[0]) / 2, (rsw[1] + rne[1]) / 2)
    def toward_rear(pt, rear, d):
        f = d / D
        return (pt[0] + (rear[0] - pt[0]) * f, pt[1] + (rear[1] - pt[1]) * f)
    fsw1, mid_f1, fne1 = toward_rear(fsw, rsw, PAR), toward_rear(mid_f, mid_r, PAR), toward_rear(fne, rne, PAR)
    p.append([[s.ring([fsw1, mid_f1, mid_r, rsw])], 0, 6.6, 1.8, 'gabled', None, 0])
    p.append([[s.ring([mid_f1, fne1, kink, rne, mid_r])], 0, 6.6, 1.8, 'gabled', None, 0])
    # Second Gallery and toilets: a lower block standing out to the north-east at the rear, past the garage's back.
    ux, uy = (rne[0] - rsw[0]) / W, (rne[1] - rsw[1]) / W          # unit vector across, SW -> NE
    bx, by = (kink[0] - rne[0]), (kink[1] - rne[1])
    bl = (bx * bx + by * by) ** 0.5
    bx, by = bx / bl, by / bl                                     # unit vector from rear toward the lane
    g0 = rne
    g1 = (rne[0] + ux * 7.5, rne[1] + uy * 7.5)
    g2 = (g1[0] + bx * 7.0, g1[1] + by * 7.0)
    g3 = (rne[0] + bx * 7.0, rne[1] + by * 7.0)
    p.append(h.part(s.ring([g0, g1, g2, g3]), 0, 4.5))

    outline = s.ring([fsw, fne, kink, g3, g2, g1, rne, rsw])

    # Its mark: the brick front, flat parapet, two round windows high up, tall windows and two doors below.
    g = ["###########",
         "#.#.....#.#",
         "#.........#",
         "#.#.#.#.#.#",
         "#.#.#.#.#.#",
         "#.........#",
         "#.##...##.#",
         "#.##...##.#"]
    return {'o': [outline], 'p': p, 'v': 302, 'g': g}
