"""Teatro Nacional de Cuba, Paseo y 39, Plaza de la Revolución, Havana (begun 1951, first stone 29 July 1952, the
technical direction by the firm Arroyo y Menéndez, Purdy & Henderson the contractors; left unfinished in 1959 and
completed for the inauguration of 3 September 1979).

The building is two fan-shaped halls set back to back on either side of a tall block that holds their stages and the
services: the large Sala Avellaneda (2,254 seats) opens south-east towards the plaza with a curved front, the small Sala
Covarrubias (805 seats) opens north-west, to the back.
Sources: OpenStreetMap, way 328266465 ("Teatro Nacional", 4 levels, skillion roof) with its part 755777808 (9 levels,
the central block); Esri aerial imagery, which lines up with that outline and shows the central block's shadow and
tall side wall, the Avellaneda's ribbed roof with a grey strip along its curved front, the Covarrubias's red roof with a
grey strip along its own curve, and a low white roof on the small block at the south-west corner; photographs on
Wikimedia Commons: "TeatroNacional de Cuba.JPG" and "Teatre Nacional de Cuba 2.JPG" (the Avellaneda front, head-on
and from the south: a stone parapet over a long curved band of ribbon windows that overhangs a glazed lobby two
storeys high, steps across the whole front), "Teatre Nacional de Cuba 1.JPG" (the same, obliquely),
"Lateral Teatro Nacional de Cuba.JPG" (the Covarrubias: a stone-clad hall with a yellow slanted portal and sloping
glass lobby, the white central block rising behind it), and "National Theatre of Cuba, Havana, Cuba.jpg" and .02
(the building under construction: the Avellaneda's stone side wall rising towards the front, the stage block
behind, the tall block seen from the air on the east side of Paseo).
Published: the seat counts, the dates, OpenStreetMap's level counts (4 for the halls, 9 for the central block).
Estimated: every height, from the photographs' proportions against the Avellaneda's mapped front (about 65 m across):
the Avellaneda's parapet 30 m, its window band 17.7 to 26 m, the glazed lobby under it, the hall's roof falling from
28 m at the front to 19 m at the stage (built as four steps for the skillion roof); the Covarrubias 15 to 19 m with a
10 m lobby along its curve; the central block 34 m (9 levels); the low south-west block 7 m. The footprints are
OpenStreetMap's outline; the curved fronts are arcs fitted to its curve points (Avellaneda: radius 60.4 m about a point
on the central block's face; Covarrubias: 47.6 m).
`along` runs east and `out` south, in metres from the middle of the mapped building (23.12576, -82.38814); the pin
of the record lies about 85 m to the south, in the car park in front of the Avellaneda.
"""
import math


def clip(poly, ux, uy, cx, cy, d0, d1):
    """The part of a polygon (east, north) whose distance along (ux, uy) from (cx, cy) lies between d0 and d1."""
    def cut(pts, keep):
        out = []
        for i, p in enumerate(pts):
            q = pts[(i + 1) % len(pts)]
            fp, fq = keep(p), keep(q)
            if fp >= 0:
                out.append(p)
            if (fp >= 0) != (fq >= 0):
                t = fp / (fp - fq)
                out.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t))
        return out
    def d(p):
        return (p[0] - cx) * ux + (p[1] - cy) * uy
    pts = cut(poly, lambda p: d(p) - d0)
    return cut(pts, lambda p: d1 - d(p))


def arc(cx, cy, r0, r1, b0, b1, n=20):
    """A band between two radii, from compass bearing b0 to b1, as (east, north) points."""
    t = [math.radians(b0 + (b1 - b0) * i / n) for i in range(n + 1)]
    return ([(cx + r1 * math.sin(x), cy + r1 * math.cos(x)) for x in t] +
            [(cx + r0 * math.sin(x), cy + r0 * math.cos(x)) for x in reversed(t)])


def draw(h):
    s = h.site(90, 23.12576, -82.38814)
    part = h.part
    def ring(pts):          # (east, north) to the frame (along = east, out = south)
        return s.ring([(e, -n) for e, n in pts])
    p = []
    # OpenStreetMap's points, in metres east and north of the middle.
    curve_a = [(67.6, 1.2), (66.7, -12.6), (63.4, -25.0), (56.6, -38.4), (47.2, -50.2), (41.9, -53.7), (36.6, -56.1)]
    curve_c = [(-54.3, 11.4), (-51.9, 21.1), (-48.7, 28.7), (-43.8, 36.2), (-38.5, 42.3), (-31.3, 46.9)]
    block = [(18.5, 16.8), (14.0, 8.5), (3.0, -11.8), (-0.9, -19.0), (-22.6, -7.2), (-6.9, 21.3), (-3.2, 28.6)]
    hall_a = [(14.0, 8.5), (19.5, 5.6)] + curve_a + [(7.3, -14.0), (3.0, -11.8)]
    hall_c = [(-28.5, 4.7)] + curve_c + [(-14.3, 25.2), (-6.9, 21.3), (-22.6, -7.2)]
    low = [(-22.6, -7.2), (-32.1, -26.7), (-42.3, -21.3), (-28.5, 4.7)]

    # The central block: the stages, dressing rooms and offices, 9 levels.
    p.append(part(ring(block), 0, 34.0))

    # Sala Avellaneda: the hall's roof falls from the curved front to the stage, in four steps.
    ca, ra, ba = (7.1, -4.0), 60.4, 118.0
    ux, uy = math.sin(math.radians(ba)), math.cos(math.radians(ba))
    for d0, d1, top in ((-99, 20, 19.0), (20, 31, 22.0), (31, 41, 25.0), (41, 50, 28.0)):
        p.append(part(ring(clip(hall_a, ux, uy, ca[0], ca[1], d0, d1)), 0, top))
    # Its front: the glazed lobby set back under the curved band of windows, the stone parapet above, set back again.
    p.append(part(ring(arc(*ca, 46.0, 56.5, 86.0, 149.5)), 0, 17.7))
    p.append(part(ring(arc(*ca, 51.0, ra, 85.1, 150.5)), 17.7, 26.0))
    p.append(part(ring(arc(*ca, 44.0, 55.0, 90.0, 145.0)), 26.0, 30.0))
    # The steps across the whole front, under the band.
    p.append(part(ring(arc(*ca, 56.5, ra, 90.0, 146.0)), 0, 1.2))

    # Sala Covarrubias, at the back: its roof falls towards the stage too; a lower glazed lobby along the curve.
    cc, rc, bc = (-6.9, 6.3), 47.6, 302.5
    ux, uy = math.sin(math.radians(bc)), math.cos(math.radians(bc))
    for d0, d1, top in ((-99, 22, 15.0), (22, 32, 17.0), (32, 42, 19.0)):
        p.append(part(ring(clip(hall_c, ux, uy, cc[0], cc[1], d0, d1)), 0, top))
    p.append(part(ring(arc(*cc, 40.0, rc, 276.1, 329.0)), 0, 10.0))

    # The low block at the south-west corner, towards Paseo.
    p.append(part(ring(low), 0, 7.0))

    outline = [(-31.3, 46.9), (-14.3, 25.2), (-6.9, 21.3), (-3.2, 28.6), (18.5, 16.8), (14.0, 8.5), (19.5, 5.6)] + curve_a + \
              [(7.3, -14.0), (3.0, -11.8), (-0.9, -19.0), (-22.6, -7.2), (-32.1, -26.7), (-42.3, -21.3), (-28.5, 4.7)] + curve_c[:-1]
    # Its mark: the Avellaneda front as seen from the plaza, the central block rising behind on the left:
    # the stone parapet, the band of ribbon windows, the glazed lobby, the steps.
    mark = ['###........',
            '###........',
            '###.######.',
            '###.######.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '###########']
    # The camera looks north-west at the Avellaneda's curved front, as from the plaza.
    return {'o': [ring(outline)], 'p': p, 'v': 298, 'g': mark}
