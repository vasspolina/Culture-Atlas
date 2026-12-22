"""Bangladesh National Museum, Shahbag, Dhaka: the museum building of 1983 by Syed Mainul Hossain.

A square of four gallery wings, about 97 m a side, round a courtyard, with a stepped block at each corner and a
four-storey cross-shaped block standing in the courtyard; it opened on 17 November 1983. Each wing is roofed by a row
of ten barrel vaults set across it, so the facades end in a line of half-round hoods over lunette windows: the
museum's mark. The main front faces north to the garden and the gate on Shahbag road.

Sources: OpenStreetMap's multipolygon (relation 7392256, "Bangladesh National Museum": the outer ring, the courtyard
and the inner block, way 934865271, four levels), taken as it is for every position; on Wikimedia Commons the aerial
view from the northeast ("Aerial View of Bangladesh National Museum.jpg"), the south side ("Bangladesh National Museum
southern side (01).jpg") and the north front from the road ("National Museum1.JPG"). Published: the date, the
architect and the four storeys. Estimated from the photographs: the wings' walls 18 m with vaults 6 m wide rising to
21 m (ten vaults on the 60 m wing), the corner blocks 23 m, the courtyard block 20 m with plant rooms to 23 m.

`along` runs east (bearing 90) from the pin, which stands on the courtyard block at the centre of the square; `out`
runs south, so the north front lies at out -48 and the south front at out +48.
"""


def draw(h):
    s = h.site(90, 23.7374837, 90.3944812)
    part = h.part

    def ring(pts):                       # OpenStreetMap corners in metres east, north of the pin
        return s.ring([(x, -y) for x, y in pts])

    def rot(pts, k):                     # the same corner turned k quarter turns about the pin
        for _ in range(k):
            pts = [(-y, x) for x, y in pts]
        return pts

    p = []
    # The four wings, each 60 m long and 18 m deep: walls to 18 m, then ten barrel vaults set across the wing.
    for k in range(4):
        p.append(part(ring(rot([(-30, 30), (30, 30), (30, 48), (-30, 48)], k)), 0, 18.0))
        for i in range(10):
            a = -30 + 6 * i
            p.append(part(ring(rot([(a, 30), (a + 6, 30), (a + 6, 48), (a, 48)], k)), 18.0, 21.0, 3.0, 'round'))
    # The corner blocks, stepped as OpenStreetMap outlines them, with their stair towers rising above the vaults.
    ne = [(30.1, 48.0), (30.1, 39.9), (33.2, 39.9), (33.2, 44.6), (41.7, 44.6), (41.7, 41.1), (46.7, 41.1), (46.7, 33.2),
          (43.0, 33.2), (43.0, 29.8), (48.6, 29.8), (48.6, 30), (30, 30), (30, 48)]
    for k in range(4):
        p.append(part(ring(rot(ne, k)), 0, 23.0))
    # The block in the courtyard, as OpenStreetMap outlines it: four storeys.
    inner = [(29.8, 11.4), (21.4, 11.3), (17.6, 7.0), (15.1, 6.9), (15.0, 10.2), (5.4, 19.6), (-1.7, 19.8), (-11.7, 9.7),
             (-21.1, 9.7), (-22.7, 7.4), (-29.8, 7.3), (-29.8, -7.3), (-22.7, -7.2), (-20.7, -9.6), (-11.4, -9.9),
             (-0.9, -19.5), (6.6, -19.3), (14.7, -10.2), (14.9, -6.9), (17.3, -7.1), (21.6, -12.1), (29.9, -12.1)]
    p.append(part(ring(inner), 0, 20.0))
    # Plant rooms on its roof, seen in the aerial view.
    p.append(part(ring([(-6, -6), (8, -6), (8, 6), (-6, 6)]), 20.0, 23.0))
    # The entrance canopy on the north front.
    p.append(part(ring([(-9, 48), (9, 48), (9, 56), (-9, 56)]), 4.0, 5.0))

    outer = [(46.7, 41.1), (46.7, 33.2), (43.0, 33.2), (43.0, 29.8), (48.6, 29.8), (48.6, -28.8), (41.9, -28.8),
             (41.9, -31.2), (45.9, -31.2), (45.9, -38.2), (40.9, -38.2), (40.9, -42.8), (32.6, -42.8), (32.6, -39.0),
             (30.1, -39.0), (30.1, -47.9), (-30.0, -47.9), (-30.0, -37.4), (-32.5, -37.4), (-32.5, -42.7),
             (-40.5, -42.7), (-40.5, -38.3), (-43.9, -38.3), (-43.9, -30.2), (-40.1, -30.2), (-40.1, -28.8),
             (-48.6, -28.8), (-48.6, 30.9), (-39.5, 30.9), (-39.5, 33.5), (-43.7, 33.5), (-43.7, 41.6), (-40.4, 41.6),
             (-40.4, 44.5), (-31.8, 44.5), (-31.8, 40.6), (-29.5, 40.6), (-29.5, 48.0), (30.1, 48.0), (30.1, 39.9),
             (33.2, 39.9), (33.2, 44.6), (41.7, 44.6), (41.7, 41.1)]
    # Its mark: the front with its row of half-round vault hoods over the wall and the colonnade.
    mark = ['...........',
            '.#.#.#.#.#.',
            '###########',
            '###########',
            '###########',
            '###########',
            '...........',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from the garden to the north: the camera looks south at the north front.
    return {'o': [ring(outer)], 'p': p, 'v': 180, 'g': mark}
