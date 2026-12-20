"""Amon Carter Museum of American Art, 3501 Camp Bowie Boulevard, Fort Worth (Philip Johnson, 1961; addition behind it
by Philip Johnson and Alan Ritchie, 2001, which replaced the 1964 and 1977 wings).

From the building's Wikipedia article (a two-storey portico of five arches on tapered piers, in Texas shellstone, facing
east over terraces toward downtown; the 2001 addition built behind it, on the old wings' footprint), Wikimedia Commons
photographs ("Amon Carter Museum East.jpg", "Amon Carter Museum (16132145825).jpg", "Amon Carter Museum of American Art,
facade.jpg", "Fort Worth Cultural District June 2016 03 (Amon Carter Museum of American Art).jpg", the atrium's
pleated ceiling) and an aerial image. OpenStreetMap's outline (way 178613283) is right: the 1961 block in front, 39 m
wide, the dark granite addition filling the triangular lot to the west, its north side stepped along the boulevard.
No heights are published: the portico's 10 m comes from its proportion in the photographs (about one to four against
its 39 m front), the addition's 14 m from its standing a little above the portico in views from the plaza and from the
shadows in the aerial image, the atrium's low faceted dome (22 m across in the aerial image) at about 18.5 m from its
crown just showing over the portico. The link between the two and the rooftop plant box are estimates.

`along` runs north along the portico's front (bearing 1); `out` runs east, toward the plaza and downtown; the frame is at
the pin, which sits on the addition near the dome. The portico's front is at out = 40.5, its glass wall at about 37.
"""


def draw(h):
    s = h.site(1.0)
    part = h.part
    lat, lon = h.pin
    k = s.k

    def en(pts):
        """Rings in metres east and north of the pin, as this frame's along/out."""
        return [s.of([lon + e / k, lat + n / 111320]) for e, n in pts]

    def ring(pts):
        return s.ring(en(pts))

    # The ground as OpenStreetMap outlines it, in metres east and north of the pin.
    outline = [(17.1, 31.4), (16.6, 20.9), (23.2, 20.8), (23.3, 26.0), (40.8, 25.6), (40.1, -13.0), (22.8, -12.6),
               (22.9, -7.7), (16.2, -7.6), (15.9, -23.3), (-73.6, -21.5), (-73.5, -14.6), (-60.4, -9.6), (-60.2, -6.8),
               (-53.4, -6.6), (-27.0, 6.7), (-26.4, 9.8)]
    p = []
    # The 2001 addition: one dark granite block over the whole triangle behind, with the plant box and the atrium dome.
    addition = [(17.1, 31.4), (23.3, 26.0), (23.2, 20.8), (16.6, 20.9), (16.2, -7.6), (15.9, -23.3), (-73.6, -21.5),
                (-73.5, -14.6), (-60.4, -9.6), (-60.2, -6.8), (-53.4, -6.6), (-27.0, 6.7), (-26.4, 9.8)]
    p.append(part(ring(addition), 0, 14.0))
    p.append(part(ring([(-51.5, -6.2), (-39.8, -6.2), (-39.8, -18.3), (-51.5, -18.3)]), 14.0, 16.5))
    da, do = en([(-8.0, -3.0)])[0]
    p.append(part(s.circle(da, do, 11.0, 16), 14.0, 14.8))
    p.append(part(s.circle(da, do, 10.6, 16), 14.8, 18.5, 3.7, 'dome'))
    # The low link between the addition and the 1961 building.
    p.append(part(ring([(16.6, 20.9), (23.2, 20.8), (22.9, -7.7), (16.2, -7.6)]), 0, 10.0))
    # The 1961 building: the shellstone box behind the glass wall, its solid end walls running out to the front.
    a0, a1 = -12.9, 25.8          # its north-south extent, along
    front, glass = 40.5, 37.0
    p.append(part(s.box(a0, a1, 23.0, glass), 0, 10.0))
    p.append(part(s.box(a0, a0 + 1.4, glass, front), 0, 10.0))
    p.append(part(s.box(a1 - 1.4, a1, glass, front), 0, 10.0))
    # The portico: five arches on four free-standing tapered piers, the arches drawn as piers that widen at the spring,
    # under a deep beam and the roof slab.
    bay = (a1 - a0 - 2.8) / 5
    for i in range(1, 5):
        c = a0 + 1.4 + bay * i
        p.append(part(s.box(c - 0.5, c + 0.5, glass + 0.6, front), 0, 5.6))
        p.append(part(s.box(c - 1.2, c + 1.2, glass + 0.6, front), 5.6, 7.0))
        p.append(part(s.box(c - 2.4, c + 2.4, glass + 0.6, front), 7.0, 7.9))
    p.append(part(s.box(a0, a1, glass, front), 7.9, 10.0))
    o = [s.at(*q) for q in en(outline)]
    # Its mark: the five arches of the portico, the dome showing behind.
    mark = ['...#####...',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the plaza, as in the photographs: the camera looks west at the portico.
    return {'o': [o + [o[0]]], 'p': p, 'v': 271, 'g': mark}
