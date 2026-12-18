"""Hillary's Hut (TAE/IGY Hut A), Scott Base, Pram Point, Ross Island (Frank Ponder, Ministry of Works; built January 1957).

Only Hut A is drawn, not the rest of Scott Base. It is the base's first building (mess and radio office), a prefabricated
panel hut after the ANARE design, set on a grid of railway sleepers, with a flat roof (overclad with standing-seam panels
and orange battens in the 2016-17 conservation). OpenStreetMap maps it as way 946157790 ("TAE/IGY Hut", alt_name
"Hillary's Hut", source LINZ/AntarcticaNZ/ADD), on the south-western edge of the base, about 125 m south-west of the
record's pin, which is on the Scott Base place node.

Sources: the Antarctic Heritage Trust's conservation floor plan (hillarys-hut-floor-plan, 1:30) gives the published
plan figures: the hut 11.946 m long and about 6.03 m wide; on its north-west side, near the kitchen end, a canopy
2.4 m wide and 1.44 m deep, a covered walkway of curved corrugated iron 1.44 m long (about 1.45 m wide), and a junction
box 2.4 by 2.4 m with the outer door. The canopy starts 7.6 m from the mess (south-west) end. Photographs seen: the
Trust's views of the restored hut ("The completion of the TAE Hut restoration", looking south-west at the kitchen end
with Mount Discovery behind; the staff group in front of the kitchen end; the team at the walkway's arch; men on the
roof), the 1957 photograph of its completion (the north-west side), and Wikimedia Commons "Hut A, Scott Base.jpg"
(2008, before the conservation). The kitchen end, with three openings and the snow-melter hatch at the corner next to
the canopy, is the end that faces north-east. Estimated from the photographs (people and doors for scale): sleepers
0.3 m, roof edge 3.2 m, canopy 2.6 m, junction box 2.5 m, walkway arch 2.0 m, the tall kitchen flue about 2 m above the
roof and the roof ventilators 0.6 to 1 m. The OpenStreetMap outline (12.74 by 5.85 m, long axis 71.6 degrees) is kept
for its place and bearing; the plan's dimensions are used, centred on it.

`along` runs with the hut's long axis from the mess end (south-west, along = -5.97) to the kitchen end (north-east,
along = 5.97), bearing 71.6; `out` runs south-east, square to it; the north-west wall, with the canopy, walkway and
junction box, is at out = -3.01.
"""


def draw(h):
    s = h.site(71.6, -77.8499554, 166.7644819)
    part = h.part
    L, W = 11.946 / 2, 6.03 / 2
    p = []
    # The grid of sleepers under the hut, and the hut itself: one flat-roofed box of insulated panels.
    p.append(part(s.box(-L + 0.2, L - 0.2, -W + 0.2, W - 0.2), 0, 0.3))
    p.append(part(s.box(-L, L, -W, W), 0.3, 3.2))
    # On the north-west wall near the kitchen end: the canopy, the corrugated walkway and the junction box.
    c0, c1 = -L + 7.60, -L + 10.0
    p.append(part(s.box(c0, c1, -W - 1.44, -W), 0, 2.6))
    m = (c0 + c1) / 2
    p.append(part(s.box(m - 0.73, m + 0.73, -W - 2.88, -W - 1.44), 0, 2.0, 0.8, 'round'))
    p.append(part(s.box(c0, c1, -W - 5.28, -W - 2.88), 0, 2.5))
    # On the roof: the kitchen flue, tall, over the kitchen stove; the mess stove's flue; the ventilators.
    p.append(part(s.circle(-L + 9.7, -W + 2.2, 0.35, 12), 3.2, 4.0))
    p.append(part(s.circle(-L + 9.7, -W + 2.2, 0.15, 12), 4.0, 5.3))
    p.append(part(s.circle(-L + 5.8, W - 0.8, 0.35, 12), 3.2, 3.9))
    p.append(part(s.circle(-L + 5.8, W - 0.8, 0.22, 12), 3.9, 4.3))
    for a, o, r, top in ((-L + 1.6, -0.8, 0.3, 4.0), (-L + 3.8, -1.2, 0.3, 4.0), (-L + 7.6, 0.4, 0.3, 4.1),
                         (-L + 8.3, 0.4, 0.3, 4.1), (-L + 11.0, 1.4, 0.2, 3.7)):
        p.append(part(s.circle(a, o, r + 0.15, 12), 3.2, 3.6))
        p.append(part(s.circle(a, o, r, 12), 3.6, top))
    # The ground covered: the hut and, on its north-west side, the canopy, walkway and junction box.
    o = s.ring([(-L, -W), (c0, -W), (c0, -W - 1.44), (m - 0.73, -W - 1.44), (m - 0.73, -W - 2.88), (c0, -W - 2.88),
                (c0, -W - 5.28), (c1, -W - 5.28), (c1, -W - 2.88), (m + 0.73, -W - 2.88), (m + 0.73, -W - 1.44),
                (c1, -W - 1.44), (c1, -W), (L, -W), (L, W), (-L, W)])
    # Its mark: the kitchen end as in the Trust's photographs, flues on the flat roof, the junction box beside it.
    mark = ['......#....',
            '.#..##.#...',
            '########...',
            '#.##.###...',
            '#.##.######',
            '########.##',
            '########.##',
            '########.##',
            '#.#.#.#####']
    # The camera looks south-west, at the kitchen end and the north-west side with the walkway, as in the photographs.
    return {'o': [o], 'p': p, 'v': 225, 'g': mark}
