"""National Transport Museum, Ruse: the old riverside railway station. A long single-storey stone range under a low metal
roof that runs on over the platform on timber posts; a two-storey house with a tiled gable roof set in it; west of the
house the higher stretch with the museum's name; and a white hipped-roof pavilion at the west end.

No measured heights are open for Bulgaria. The heights were solved from five photographs taken together (three from the
street, one from the slope behind it, one from the tracks): house eaves 9.5 m and ridge 12.9, the named stretch 6.0 at
the eaves and 7.2 at the ridge, the low ranges 4.7 and 4.5, the platform roof's edge 4.5, pavilion eaves 5.0; each to
0.3-0.5 m, above the pavement at the house. The plan comes from four dated Esri aerials, which lie 1-3 m apart, and the
same photographs. OpenStreetMap's outline (way 238323896) has the right size but lies about 2 m further south.
Estimated: the wall under the platform roof, the posts' places west of the house, the pavilion's west and north sides.
The carriages, the chimneys and the free-standing brick stack are left out.

`along` runs east-north-east with the tracks, `out` runs south-south-east towards the street.
"""


def draw(h):
    s = h.site(72, 43.86085, 25.96404)
    b, ring, part = s.box, s.ring, h.part

    def lean(r, base, top, roof, d):
        q = part(r, base, top, roof, 'skillion')
        q[5] = d
        return q

    p = [
        # The low ranges either side, and the roof they share with the platform.
        part(b(-29.6, 35.4, -3.6, 7.7), 0, 4.4),
        part(ring([(-30.8, -11), (39.6, -11), (39.6, 8.5), (29.2, 8.5), (29.2, 7.6), (12.7, 7.6), (12.7, 8.5), (-30.8, 8.5)]), 4.4, 6.3, 1.7, 'hipped'),
        # The higher stretch with the museum's name.
        part(b(-6.7, 12.7, -1.2, 7.8), 0, 5.7),
        lean(b(-7.2, 13.2, 3.2, 8.7), 5.7, 7.2, 1.2, 162),
        lean(b(-7.2, 13.2, -1.2, 3.2), 5.7, 7.2, .9, 342),
        # The house, its balcony and its roof.
        part(b(12.7, 29.2, -3.6, 7.7), 0, 4.6), part(b(12.75, 29.15, -3.55, 7.6), 4.6, 9.4),
        part(b(19, 24.1, 7.6, 8.8), 3.1, 3.4),
        part(b(11.9, 29.9, -4.5, 8.5), 9.4, 12.9, 3.4, 'gabled'),
        # The pavilion at the west end.
        part(b(-48.2, -31.8, -2.6, 8.9), 0, 4.8),
        part(b(-48.6, -31.4, -3, 9.3), 4.8, 6.9, 1.9, 'hipped'),
    ]
    # The platform posts.
    p += [part(b(a - .18, a + .18, -9.98, -9.62), 0, 4.5) for a in (37.2, 31.1, 25, 18.9, 12.8, 6.7, .6, -5.5, -11.6, -17.7, -23.8, -29.6)]
    return {
        'o': [ring([(-48.2, -2.6), (-48.2, 8.9), (-31.8, 8.9), (-29.6, 7.7), (35.4, 7.7), (39.6, 7.7), (39.6, -10.6), (-30.4, -10.6), (-31.8, -2.6)])],
        'p': p,
        'v': 5,
        'g': ['...........',
              '...........',
              '......##...',
              '......##...',
              '......##...',
              '...#####...',
              '...#####...',
              '###########',
              '###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#'],
    }
