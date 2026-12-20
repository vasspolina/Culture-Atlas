"""Villa Bílek (Bílkova vila), Mickiewiczova 233/1, Hradčany, Prague (František Bílek, his own design, 1910 to 1911).

From OpenStreetMap's footprint of the house (way 24449573, "Bílkova vila", taken from the Czech cadastre, RÚIAN) and
four photographs on Wikimedia Commons: "Bílkova vila (04).jpg" (from the south: the studio end under its deep cornice on
four sheaf columns, the curved garden front running away), "Bílkova vila (06).jpg" (from the northeast: the corner
pier, the first-floor gallery on the curved front), "Bilkovavila2.jpg" (the Mickiewiczova end on its stone base) and
"Praha Bílkova vila 2.jpg" (the plain convex back with the entrance). Published: two storeys, a flat roof, dark brick
with columns shaped as sheaves of grain carrying the cornices (Czech Wikipedia). The plan is a band bent into an arc:
both long sides of the cadastral outline fit circles round one centre, the concave garden front at 22.7 m radius, the
convex back at 32.3 m, so the band is about 9.7 m deep and runs through some 64 degrees. Estimated from the photographs:
the stone base 2.5 m above the street, the brick storeys to 11.2 m, the cornice to 11.8 m, the corner pier to 13 m,
the columns about 8.4 m tall, the cornice reaching some 3 m beyond the garden front and 2.6 m beyond the studio end.
Positions are in metres east (`e`) and north (`n`) of the outline's middle; the arc's centre is at e 22.7, n -12.1,
and angles are counted anticlockwise from east, so the garden front looks east-southeast across the garden and the
studio end looks south over Chotkova.
"""
import math


def draw(h):
    s = h.site(0, 50.0952055, 14.4083833)       # along = north, out = east
    part = h.part
    ce, cn = 22.7, -12.1                        # the centre both long sides curve round
    r_in, r_out = 22.7, 32.3                    # the garden front and the back

    def pol(r, deg):
        a = math.radians(deg)
        return (ce + r * math.cos(a), cn + r * math.sin(a))

    def ring(pts):                              # (east, north) pairs to a closed ring
        return s.ring([(n, e) for e, n in pts])

    def band(r0, r1, d0, d1, k=16):             # a piece of the arc between two radii
        outer = [pol(r1, d0 + (d1 - d0) * i / k) for i in range(k + 1)]
        inner = [pol(r0, d1 - (d1 - d0) * i / k) for i in range(k + 1)]
        return ring(outer + inner)

    def col(e, n, r=0.45):
        return s.circle(n, e, r, 12)

    # The house: the bent band, its north end square to Mickiewiczova (as the cadastre draws it).
    house = [pol(r_out, 183.4 - (183.4 - 130.5) * i / 14) for i in range(15)]
    house += [pol(r_in, 120.0 + (184.0 - 120.0) * i / 14) for i in range(15)]
    body = ring(house)
    p = []
    # The stone base, seen to the street; on the garden side it carries the terrace the columns stand on.
    p.append(part(body, 0, 2.5))
    p.append(part(band(19.2, r_in + 0.1, 124, 184), 0, 2.5))
    # In front of the studio end the terrace runs on round the corner.
    south = lambda r, t: (pol(r, 184.0)[0] - t * math.sin(math.radians(184.0)), pol(r, 184.0)[1] + t * math.cos(math.radians(184.0)))
    p.append(part(ring([south(19.2, 0), south(r_out, 0), south(r_out, 3.0), south(19.2, 3.0)]), 0, 2.5))
    # The two brick storeys, flat-roofed, and the parapet's cornice.
    p.append(part(body, 2.5, 11.2))
    p.append(part(ring([pol(r_out + 0.4, 183.6 - (183.6 - 130.3) * i / 14) for i in range(15)]
                       + [pol(r_in - 0.4, 119.5 + (184.4 - 119.5) * i / 14) for i in range(15)]), 11.2, 11.8))
    # The corner pier where Mickiewiczova meets the garden front, standing above the cornice.
    pe, pn = pol(r_in + 1.0, 121.0)
    p.append(part(s.box(pn - 1.4, pn + 1.4, pe - 1.4, pe + 1.4), 2.5, 13.0))
    p.append(part(s.box(pn - 1.7, pn + 1.7, pe - 1.7, pe + 1.7), 13.0, 13.4))
    # The garden front: the first-floor gallery with its balustrade, and the deep cornice the sheaf columns carry.
    p.append(part(band(20.3, r_in, 127, 172), 6.4, 7.6))
    p.append(part(band(19.6, r_in, 123, 184), 10.6, 11.6))
    for deg in (127, 136, 145, 154, 163, 172, 181):
        p.append(part(col(*pol(20.1, deg)), 2.5, 10.6))
    # The studio end: its cornice thrown forward on four columns.
    p.append(part(ring([south(19.6, 0), south(r_out + 0.3, 0), south(r_out + 0.3, 2.6), south(19.6, 2.6)]), 10.6, 11.6))
    for r in (22.0, 25.4, 28.8, 32.0):
        p.append(part(col(*south(r, 2.1)), 2.5, 10.6))
    # Its mark: the studio end under its cornice on columns, the curved wing running away behind.
    mark = ['########...',
            '.#..#..###.',
            '.#..#..#.##',
            '.#..#..#.#.',
            '.#..#..#.#.',
            '.#..#..#.#.',
            '.#..#..#.#.',
            '###########']
    # Seen from the garden to the southeast, as in the photograph from the south: the studio end and the curved front.
    return {'o': [body], 'p': p, 'v': 325, 'g': mark}
