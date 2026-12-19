"""Museo de Arte Colonial: the Casa del Conde de Casa Bayona, San Ignacio 61, on the south side of the Plaza de la
Catedral, Old Havana, facing the cathedral across the square. A two-storey stone house of 1720 built for Governor Luis
Chacon, ranged round a central patio under hipped tiled roofs; museum since 1969.

Sources: the record (Historian's Office, Spanish Wikipedia, OnCuba); four Wikimedia Commons photographs of the plaza
front (2012 anagoria; "La Havane-Museo de Arte colonial"; Flickr 525533741; panoramio), which show a plain ashlar front
of five bays, blue doors below, five tall windows with iron balconies above, a carved stone portal in the middle and a
low hipped roof of red tiles behind a tiled eave, with San Ignacio running south past its west end; OpenStreetMap way
39328021 (tagged "Museo de Arte Colonial", San Ignacio 61, 2 levels), whose outline is kept as the footprint; and Esri
aerial imagery, rectified into this frame, which lines up with that outline (its roofs lean about 2 m south-east) and
shows four tiled ranges round a square patio with a gallery ring, hips at the outer corners, and behind the back range
a lower service part with a small second patio.
Published: the address, the date, two storeys, the patio plan. Measured from the outline and imagery: the 30 m plaza
front, the 38 to 48 m depth, the ranges and the patio (about 10 by 10 m open). Estimated: the eaves at 9.5 m (scaled
from the front photograph against the 30 m front), the roofs 2.5 m high, the galleries 8.5 m, the rear part 7 to 8 m,
and the low block in the south-east corner.
`along` runs east along the plaza front (bearing 75.1) and `out` south into the house, both from the north-west corner
of the front at the corner of San Ignacio. The pin (along 15.8, out 23.3) is at the back of the patio.
"""


def draw(h):
    s = h.site(75.1, 23.1405981, -82.3517287)
    part = h.part
    box = s.box
    p = []
    # The four ranges round the patio: front and back hipped across the full width, the sides gabled between them.
    p.append(part(box(0, 32.5, 0, 11), 0, 12.0, 2.5, 'hipped'))
    p.append(part(box(0, 32.2, 23, 30), 0, 11.5, 2.3, 'hipped'))
    p.append(part(box(0, 10.5, 11, 23), 0, 12.0, 2.5, 'gabled'))
    p.append(part(box(24.5, 32.5, 11, 23), 0, 11.5, 2.0, 'gabled'))
    # The gallery ring round the open patio (along 12 to 21.5, out 12 to 22).
    p.append(part(box(10.5, 24.5, 11, 12), 0, 8.5))
    p.append(part(box(10.5, 24.5, 22, 23), 0, 8.5))
    p.append(part(box(10.5, 12, 12, 22), 0, 8.5))
    p.append(part(box(21.5, 24.5, 12, 22), 0, 8.5))
    # The rear: a wing along San Ignacio, a range behind the small second patio, the low corner block.
    p.append(part(box(0, 11.5, 30, 37.8), 0, 8.0, 1.5, 'gabled'))
    p.append(part(box(4.8, 11.5, 37.8, 47.3), 0, 7.0, 1.5, 'gabled'))
    p.append(part(box(11.5, 26.2, 35.5, 45.0), 0, 7.0, 1.5, 'gabled'))
    p.append(part(box(19.5, 26.2, 30, 35.5), 0, 7.0))
    p.append(part(s.ring([(26.2, 30), (32.1, 30), (30.2, 38.8), (26.2, 39.3)]), 0, 5.0))
    # The ground it covers: OpenStreetMap's outline.
    o = s.ring([(0.0, 0.0), (32.5, -0.1), (32.1, 26.0), (32.0, 29.4), (30.2, 38.8), (26.1, 39.3), (26.2, 44.9),
                (5.0, 47.8), (4.6, 37.5), (-0.9, 38.1)])
    # Its mark: the plaza front, tiled roof over five balconied windows, doors below, the portal in the middle.
    mark = ['...........',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the plaza, looking south-south-east at the front.
    return {'o': [o], 'p': p, 'v': 165, 'g': mark}
