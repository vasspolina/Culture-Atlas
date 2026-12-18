"""National Museum of African American History and Culture, 1400 Constitution Avenue NW, Washington (Freelon Adjaye
Bond / SmithGroup; David Adjaye lead designer; opened 24 September 2016).

From the photograph from Madison Drive to the southwest (Wikimedia Commons, "National Museum of African American History
and Culture in February 2020.jpg"), the Smithsonian fact sheets and trade-press articles: a glazed ground floor carrying
the corona, three stacked tiers of bronze-coloured panels that each lean outward, an inverted step pyramid, and the
Porch, a flat canopy on the south side over the entrance. Published: about 100 ft (30.5 m) above grade, the corona 85 ft
(26 m) tall, each tier at 17 degrees. Estimated: the glazed base at 5.5 m, the three tiers alike, of equal height (8.3 m)
and equal width (their outer edges line up in the photograph, so each starts 2.5 m back inside the top of the one below),
the base set 1.5 m in from the corona's lowest edge, the Porch at 6 to 7 m with two
tapered piers. The square plan (about 60 m) and its place are OpenStreetMap's outline, which matches the corona's top
seen from above; the Porch ring is OpenStreetMap's (building=roof, 7 m). OpenStreetMap's single 18.1 m height is too low.
`along` runs east, `out` runs south; the corona is centred at along -0.2, out 0.9 from the pin.
"""
import math


def draw(h):
    s = h.site(90)
    part = h.part
    ca, co = -0.2, 0.9
    lean = math.tan(math.radians(17))

    def sq(half):
        return s.box(ca - half, ca + half, co - half, co + half)

    p = []
    # The glazed ground floor, set in under the corona.
    p.append(part(sq(26.0), 0, 5.5))
    # The corona: three like tiers, each wider at its top, so that each starts back inside the top of the one below.
    z, tier, top_half = 5.5, 25.0 / 3, 30.0
    for _ in range(3):
        bottom_half = top_half - tier * lean
        n = 3
        for i in range(n):
            f = (i + 1) / n
            p.append(part(sq(bottom_half + (top_half - bottom_half) * f), round(z + tier * i / n, 2), round(z + tier * f, 2)))
        z += tier
    # The Porch: a thin flat canopy on the south side, on two tapered piers.
    porch = [(-29.5, 43.2), (-24.8, 43.1), (21.1, 42.2), (28.9, 42.1), (25.4, 31.9), (25.0, 30.6), (-26.4, 31.4), (-26.8, 32.7)]
    p.append(part(s.ring(porch), 6.0, 7.0))
    p.append(part(s.box(-25.5, -23.5, 38.5, 41.5), 0, 6.0))
    p.append(part(s.box(23.0, 25.0, 38.0, 41.0), 0, 6.0))
    # The ground it covers: OpenStreetMap's outline of the building and of the Porch, east and north of the pin.
    outline = [(-30.8, 28.5), (-29.8, -31.5), (-26.4, -31.4), (20.1, -30.7), (25.0, -30.6), (29.7, -30.6), (30.1, -30.5),
               (30.1, -29.2), (29.2, 29.7), (10.9, 29.4), (-22.3, 28.7), (-24.6, 28.6)]
    o = [[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in outline]
    pr = s.ring(porch)
    # Its mark: the three like tiers, each wider at its top, over the glass, the Porch reaching out to one side.
    mark = ['###########',
            '.#########.',
            '..#######..',
            '###########',
            '.#########.',
            '..#######..',
            '###########',
            '.#########.',
            '..#######..',
            '..#########',
            '..#.#.#.#.#']
    # Seen from Madison Drive and the Washington Monument grounds: the camera looks north-northeast at the Porch side.
    return {'o': [o + [o[0]], pr], 'p': p, 'v': 25, 'g': mark}
