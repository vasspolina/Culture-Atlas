"""Liljestrand House, 3300 Tantalus Drive, Honolulu: Vladimir Ossipoff, designed 1948, built 1952.

A long, narrow wood-frame house on a ridge of Mount Tantalus, on two terraces: carport, entrance and the main floor
on the uphill (mauka) terrace; a lower storey (playroom, open pavilion under the bedrooms, boys' room, photo
workshop) opens onto the downhill lawn. Low-pitched roofs with deep eaves; a separate gabled porte cochere on the
driveway side; a sharp balcony juts from the living-room end towards Diamond Head; the master-bedroom wing at the
other end is angled (to keep a stand of eucalyptus).

Sources: OpenStreetMap way 486891894 ("The Liljestrand House", wikidata Q6547924), whose long axis (342.5 degrees)
and length (about 34 m) are used; the published upper and lower floor plans (liljestrandhouse.org, with a 20 ft
scale bar), from which every ring is taken; Wikimedia Commons photographs of the makai elevation from the lawn, the
driveway side and the house from far downhill; English Wikipedia for the two terraces and the lower storey. The
OSM outline is a rough trace (its east lobe does not match the plan), so the outline here is the plan's.

Published: the plan shapes and their dimensions (scale bar). Estimated: storey heights (2.9 m each), roof rises
(about 1 to 1.3 m, from the photographs), the porte cochere's height. The house stands on a slope; here the lower
storey is drawn from the ground everywhere, as seen from the lawn.

Frame: `along` runs along the house's long axis, from the living-room end (south-south-east) towards the master
bedroom (north-north-west); `out` runs to its right, uphill towards the driveway (east-north-east). Plan pixels
(x, y) of the upper-level drawing map straight onto it, x to along, y to out.
"""

S = 0.034          # metres per plan pixel (20 ft = 170 px, fitted to the mapped length)
X0, A0 = 10, -18.2  # plan x of the balcony tip, and its along
Y0, O0 = 190, -4.5  # plan y of the bedroom balcony edge, and its out

L1, L2 = 2.9, 5.8  # top of the lower storey, top of the walls of the main floor


def draw(h):
    s = h.site(342.5)

    def P(pts):
        return s.ring([(A0 + (x - X0) * S, O0 + (y - Y0) * S) for x, y in pts])

    def grow(pts, m):
        """A plan box (x0, y0, x1, y1) grown by m metres for the eaves."""
        x0, y0, x1, y1 = pts
        d = m / S
        return [(x0 - d, y0 - d), (x1 + d, y0 - d), (x1 + d, y1 + d), (x0 - d, y1 + d)]

    living = (115, 60, 345, 400)
    kitchen = (130, 400, 330, 580)
    bar = (345, 215, 800, 375)
    master = [(800, 215), (900, 160), (1062, 390), (1055, 445), (895, 520), (830, 375)]
    master_eave = [(790, 195), (905, 135), (1085, 385), (1075, 460), (885, 545), (815, 390)]

    def box(b):
        x0, y0, x1, y1 = b
        return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]

    p = []
    # lower storey: playroom and photo workshop under living and kitchen, pavilion under the bar, boys' room
    p.append(h.part(P(box((115, 70, 345, 560))), 0, L1))
    p.append(h.part(P(box((345, 190, 830, 375))), 0, L1))
    p.append(h.part(P(master), 0, L1))
    # main floor walls
    p.append(h.part(P(box(living)), L1, L2))
    p.append(h.part(P(box(kitchen)), L1, L2 - 0.3))
    p.append(h.part(P(box(bar)), L1, L2 - 0.3))
    p.append(h.part(P(master), L1, L2 - 0.3))
    # roofs with deep eaves
    p.append(h.part(P(grow(living, 0.9)), L2, L2 + 1.3, 1.3, 'hipped'))
    p.append(h.part(P(grow(kitchen, 0.7)), L2 - 0.3, L2 + 0.8, 1.1, 'gabled'))
    p.append(h.part(P([(345, 175), (800, 175), (800, 400), (345, 400)]), L2 - 0.3, L2 + 0.8, 1.1, 'gabled'))
    p.append(h.part(P(master_eave), L2 - 0.3, L2 + 0.8, 1.1, 'hipped'))
    # balconies: the bedroom balcony along the makai side, and the sharp one off the living room
    p.append(h.part(P([(345, 190), (905, 190), (905, 215), (345, 215)]), L1 - 0.3, L1))
    p.append(h.part(P([(10, 15), (210, 30), (115, 270), (85, 300)]), L1 - 0.3, L1))
    # porte cochere: four posts and a gabled roof
    for x, y in ((412, 515), (545, 515), (412, 745), (545, 745)):
        p.append(h.part(P(box((x - 6, y - 6, x + 6, y + 6))), 0, 4.6))
    p.append(h.part(P(box((380, 495, 600, 760))), 4.6, 5.6, 0.8, 'gabled'))

    outline = [(115, 60), (345, 60), (345, 190), (800, 190), (900, 160), (1062, 390), (1055, 445), (895, 520),
               (830, 375), (330, 375), (330, 580), (130, 580), (130, 400), (115, 400)]
    return {
        'o': [P(outline)],
        'p': p,
        'v': 72,
        'g': [
            '...........',
            '...........',
            '..#########',
            '###########',
            '.#.#.#.#.#.',
            '.#########.',
            '###########',
            '.#..#..#..#',
            '.#..#..#..#',
            '###########',
            '...........',
        ],
    }
