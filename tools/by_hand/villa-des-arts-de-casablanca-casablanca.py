"""Villa des Arts, 30 boulevard Brahim Roudani, Casablanca (the villa "Les Jasmines" or Villa Roudani, Art Deco, 1934;
OpenStreetMap names Diego Jimenez as architect, which no other source seen here confirms).

The building is OpenStreetMap's way 1388403773 ("Villa des Arts", tourism=museum, owner Fondation Al Mada), right under
the pin, inside its walled garden between boulevard Brahim Roudani (south-east) and rue Abou Kacem Achchabi. The massing
is taken from two Wikimedia Commons photographs of the garden front ("Villa des arts Casablanca 01.jpg" from the street
gate, "Villa des arts Casablanca 02.jpg" from the forecourt fountain): a symmetric two-storey white block, its two end
pavilions standing forward of a centre whose shallow curved portico (four columns) carries a curved first-floor balcony,
a curved band at the cornice above it, a low flat-roofed veranda on columns at each side, and the whole raised on a
plinth reached by a broad flight of steps. Only that front is seen; the rear is drawn as plain mass to the same height.

Plan positions are from OpenStreetMap's outline, which shows the forward pavilions, the shallow bow of the portico and
the rounded right-hand veranda. No heights are published: all are estimates from the photographs, scaled by the
facade's mapped width (about 19.5 m between the pavilions' outer faces): plinth 1.6 m, balcony slab at 6.2 m, veranda
roofs at 5.5 to 6.0 m, cornice at 10.0 to 10.4 m, parapet 11.2 m, the raised centre of the roof terrace 11.7 m.

`along` runs north-east, with the garden front and boulevard Brahim Roudani; `out` runs south-east, towards the
boulevard and the gate; the pavilions' fronts are at out = 9.1.
"""
import math


def draw(h):
    s = h.site(39)
    part = h.part
    p = []
    # The portico's bow: an arc of radius 4.13 m centred on the bay's axis, reaching out = 8.9.
    ca, co, r = 0.4, 4.77, 4.13
    def bow(a0, a1, back, n=10):
        pts = [(a0, back), (a1, back)]
        for i in range(n + 1):
            a = a1 - (a1 - a0) * i / n
            pts.append((a, co + math.sqrt(max(0.0, r * r - (a - ca) ** 2))))
        return pts
    portico = bow(-2.7, 3.5, 6.0)
    terrace = [(-4.2, 6.0), (5.0, 6.0), (5.0, 7.5)] + bow(-2.7, 3.5, 6.0)[2:] + [(-4.2, 7.5)]
    # The main block, with the step in its rear wall, and the two pavilions standing forward of it.
    body = [(-9.6, -9.1), (-4.3, -9.1), (-4.3, -10.8), (8.2, -10.8), (8.2, -1.9), (10.1, -1.9), (10.1, 6.0), (-9.6, 6.0)]
    p.append(part(s.ring(body), 0, 10.0))
    for a0, a1 in ((-9.6, -4.2), (5.0, 10.1)):
        p.append(part(s.box(a0, a1, 6.0, 9.1), 0, 10.0))
    # The centre bay: the first-floor wall stands forward of the ground-floor wall behind the columns.
    p.append(part(s.box(-4.2, 5.0, 6.0, 7.0), 6.2, 10.0))
    # The plinth under the portico, the portico's four columns and the curved balcony they carry.
    p.append(part(s.ring(terrace), 0, 1.6))
    for d in (-2.8, -1.0, 1.0, 2.8):
        a = ca + d
        o = co + math.sqrt(r * r - d * d) - 0.4
        p.append(part(s.circle(a, o, 0.25, 12), 1.6, 6.2))
    p.append(part(s.ring(terrace), 6.2, 6.7))
    # The curved band that runs round the top of the centre bay.
    p.append(part(s.ring([(-4.2, 6.6), (5.0, 6.6), (5.0, 7.3)] + bow(-2.5, 3.3, 6.6)[2:] + [(-4.2, 7.3)]), 9.6, 10.4))
    # The broad flight of steps down to the forecourt.
    for out1, top in ((12.0, 0.55), (11.0, 1.1), (10.0, 1.6)):
        p.append(part(s.box(-3.4, 4.2, 8.6, out1), 0, top))
    # The cornice slab, overhanging a little all round, and the parapet of the roof terrace above it.
    p.append(part(s.ring([(-9.9, -9.4), (-4.0, -9.4), (-4.0, -11.1), (8.5, -11.1), (8.5, -2.2), (10.4, -2.2), (10.4, 9.4),
                          (4.7, 9.4), (4.7, 6.6), (-3.9, 6.6), (-3.9, 9.4), (-9.9, 9.4)]), 10.0, 10.4))
    p.append(part(s.ring(body), 10.4, 11.2))
    for a0, a1 in ((-9.6, -4.2), (5.0, 10.1)):
        p.append(part(s.box(a0, a1, 6.0, 9.1), 10.4, 11.2))
    p.append(part(s.box(-4.2, 5.0, 1.5, 6.0), 11.2, 11.7))
    # The verandas: a flat slab on columns at each end, on the plinth; the right-hand one rounded, as mapped.
    left = s.ring([(-9.6, 0.2), (-11.5, 1.9), (-11.5, 5.3), (-9.6, 7.0)])
    p.append(part(left, 0, 1.6))
    p.append(part(left, 5.5, 6.0))
    p.append(part(s.circle(-11.0, 4.8, 0.22, 12), 1.6, 5.5))
    right = s.ring([(10.1, -0.1)] + [(10.1 + 2.6 * math.sin(math.pi * i / 10), 2.8 - 2.9 * math.cos(math.pi * i / 10)) for i in range(11)] + [(10.1, 5.7)])
    p.append(part(right, 0, 1.6))
    p.append(part(right, 5.5, 6.0))
    p.append(part(s.circle(12.2, 3.6, 0.22, 12), 1.6, 5.5))
    # The ground the house covers, as OpenStreetMap outlines it.
    o = [[-7.629588, 33.5865393], [-7.6295131, 33.5864893], [-7.6295, 33.586503], [-7.6294843, 33.5864924],
         [-7.6294763, 33.5864969], [-7.6294671, 33.5864991], [-7.6294589, 33.5864991], [-7.629451, 33.5864972],
         [-7.6294422, 33.5864925], [-7.6294367, 33.586487], [-7.6294332, 33.5864803], [-7.6294321, 33.5864734],
         [-7.6294335, 33.5864657], [-7.6294378, 33.5864584], [-7.6294198, 33.586446], [-7.6294141, 33.5864331],
         [-7.6294393, 33.5864083], [-7.6294639, 33.586406], [-7.6294637, 33.5863984], [-7.6294655, 33.5863902],
         [-7.6294683, 33.5863821], [-7.6294736, 33.5863752], [-7.6294801, 33.5863709], [-7.6294881, 33.5863674],
         [-7.629497, 33.5863646], [-7.6295059, 33.5863628], [-7.6295037, 33.5863424], [-7.6295307, 33.5863182],
         [-7.6295871, 33.5863106], [-7.6296154, 33.5863297], [-7.6296165, 33.5863534], [-7.6296955, 33.586405],
         [-7.6296588, 33.5864426], [-7.6296723, 33.5864517], [-7.629588, 33.5865393]]
    # Its mark: the garden front, two pavilions either side of the columned portico and its balcony, the verandas low.
    mark = ['...#####...',
            '.#########.',
            '.#.#...#.#.',
            '.#########.',
            '.##.#.#.##.',
            '###.#.#.###',
            '.#..#.#..#.',
            '.##.#.#.##.',
            '###########']
    # Seen from the forecourt, as in the photographs: the front faces south-east, so the camera looks north-west.
    return {'o': [o], 'p': p, 'v': 309, 'g': mark}
