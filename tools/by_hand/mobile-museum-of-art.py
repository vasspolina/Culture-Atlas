"""Mobile Museum of Art, Langan Park, Mobile, Alabama (expansion by The Architects Group of Mobile, reopened 2002).

Plan: OpenStreetMap's outline for the walls at the ground, and an aerial photograph (Esri World Imagery) for the parts
inside it. The aerial is taken at a slant, so its roofs lie north of their walls by about half their height; they are
moved back here. Photographs on Wikimedia Commons show the entrance from the east ("Front-MMoA-2026", "Mobile Museum of
Art by Highsmith"), the long view from the east ("Mobile Museum of Art 01") and the south side ("02" and "Mobile Museum
of Art"): the glass drum behind a ring of columns with two bands, three brick walls that rise towards it, the tilted
glass canopy, the copper-coloured cone with its slanting glass top, the glass bay high on the south side and the low
porch. The architect and the date are from Wikipedia and the Encyclopedia of Alabama. No height is published: the drum
at 13.5 m, the main block at 13 m, the south wing at 6 m and the cone at 8.7 m are estimated from the photographs, by
doors and by the plan. The ground falls away on the north, which is not drawn. `e` runs east and `n` north of the
middle of the building.
"""
import math


def draw(h):
    s = h.site(90, 30.70455, -88.15475)

    def q(*pts):
        return s.ring([(e, -n) for e, n in pts])

    def skillion(ring, base, top, roof, down):
        return [[ring], base, top, roof, 'skillion', down, 0]

    part = h.part
    p = []
    # The main block of galleries.
    p.append(part(q((-30, 12), (8.5, 17), (30.5, 20), (30.5, -9), (-26.5, -17.5)), 0, 13.0))
    # The three brick walls of the entrance front, each stepping out and rising to the north.
    p.append(skillion(q((30.5, -9), (32.6, 0), (30.5, 0)), 0, 13.4, 1.4, 188))
    p.append(skillion(q((30.5, 0), (31.8, 0), (33.6, 10), (30.5, 10)), 0, 13.8, 1.4, 188))
    p.append(skillion(q((30.5, 9.5), (31.0, 9.5), (32.6, 19.5), (30.5, 19.5)), 0, 13.8, 1.4, 188))
    # The drum: glass, then the ring of columns round its lake side with two bands.
    ce, cn = 19.3, 27.2
    p.append(part(s.circle(ce, -cn, 10.7), 0, 12.6))
    for b, t in ((7.2, 8.7), (11.3, 13.5)):
        p.append(part(s.arc(ce, -cn, 11.3, 12.9, -145, 35, 30), b, t))
    for i in range(12):
        a = math.radians(-143 + 176 * i / 11)
        e, n = ce + 12.1 * math.cos(a), cn - 12.1 * math.sin(a)
        p.append(part(s.circle(e, -n, .45, 8), 0, 11.3))
    # The tilted glass canopy before the doors, high at its outer edge, and its two columns.
    p.append(skillion(q((32.6, 16.0), (41.0, 14.5), (42.8, 22.5), (32.8, 24.0)), 9.0, 11.6, 2.4, 278))
    for e, n in ((38.8, 16.2), (40.0, 21.6)):
        p.append(part(s.circle(e, -n, .45, 8), 0, 9.6))
    # The lower blocks on the north and west, behind the drum.
    p.append(part(q((-12, 14.5), (-10.8, 32.8), (0.4, 34.4), (0.1, 36.4), (5.6, 37.0), (9.0, 34.0), (8.5, 17)), 0, 8.8))
    p.append(part(q((-30, 12), (-27.6, 20.5), (-21, 27.5), (-11.1, 29), (-12, 14.5)), 0, 9.5))
    p.append(part(q((-33.7, 0.6), (-33.0, 6.5), (-30.6, 14.2), (-29.6, 14.2), (-28.2, 1.2)), 0, 9.5))
    p.append(part(q((-32.0, -8.5), (-26.8, -7.7), (-26.5, -17.5), (-22, -17.5), (-22, -19.3), (-26.2, -20.0)), 0, 6.0))
    # The low south wing with its long curved wall, and the bay of glass high on the main block above it.
    p.append(part(q((-18.6, -16.8), (-16.6, -26.8), (-2.6, -24.8), (-0.6, -35.6), (11.4, -33.8), (10.9, -30.2), (24.5, -28.2),
                    (30.8, -24.5), (33.4, -18.5), (34.9, -8), (34.0, 0.4), (32.6, 0), (30.5, -9)), 0, 6.0))
    p.append(part(q((-4.6, -14.2), (-4.3, -16.0), (7.8, -14.2), (7.6, -12.4)), 6.0, 13.5))
    # The porch on the south: a roof on six columns.
    p.append(part(q((-0.6, -35.6), (-0.1, -39.0), (11.9, -37.4), (11.4, -33.8)), 4.1, 6.0))
    for i in range(6):
        p.append(part(s.circle(0.5 + 10.8 * i / 5, 38.4 - 1.5 * i / 5, .3, 8), 0, 4.1))
    # The cone, cut by a slanting glass top that falls to the south.
    p.append(part(s.circle(28.0, 27.2, 4.4, 24), 0, 2.4))
    p.append(part(s.circle(28.0, 27.2, 4.05, 24), 2.4, 4.8))
    p.append(skillion(s.circle(28.0, 27.2, 3.7, 24), 4.8, 8.7, 2.9, 180))
    outline = q((-33.7, 0.6), (-33.0, 6.5), (-30.6, 14.2), (-27.6, 20.5), (-21, 27.5), (-10.8, 29), (-10.8, 32.8), (0.4, 34.4),
                (0.1, 36.4), (5.6, 37.0), (10, 36.2), (15, 39.4), (20, 40.1), (26, 38), (30.5, 33.5), (32.2, 27), (32.6, 19.5),
                (31.0, 9.5), (33.6, 10), (31.8, 0), (34.0, 0.4), (34.9, -8), (33.4, -18.5), (32.4, -26), (30, -31), (26, -31), (24, -28.2),
                (10.9, -30.2), (11.9, -37.4), (-0.1, -39.0), (-2.6, -24.8), (-16.6, -26.8), (-18.6, -16.8), (-22, -17.5), (-26.2, -20.0), (-32.0, -8.5),
                (-26.8, -7.7), (-28.2, 1.2))
    # The rising walls on the left, the canopy, and the drum with its columns and bands.
    mark = ['..#..#.....',
            '.##.##.####',
            '######.####',
            '######.#.#.',
            '###########',
            '######.####',
            '######.#.#.',
            '######.#.#.',
            '######.#.#.']
    return {'o': [outline], 'p': p, 'v': 285, 'g': mark}
