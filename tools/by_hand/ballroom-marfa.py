"""Ballroom Marfa, 108 East San Antonio Street (US 90), Marfa, Texas: a 1927 dance hall, converted into a
contemporary art space in 2003.

The building: OpenStreetMap way 294589810, named "Ballroom Marfa", on the south side of San Antonio Street near Dean
Street, about 15 m along the street by 33 m deep. Marfa Public Radio (KRTS) is its neighbour to the west, as mapped.
The record's pin lies about 95 m west, at the corner of Highland Street; the building is drawn where it is mapped.

Sources: that outline; the Frankenthaler Climate Initiative's photographs (2013 facade, seen from the north across the
street; the courtyard, seen from the west): one tall storey of white stucco, a stepped parapet on the north front in
three steps, a big glazed door, a low-pitched metal gable roof running back from the parapet, and a walled gravel
courtyard on the west side. Published: the date, the use, the address. Estimated from the photographs, scaled by the
15 m front: eaves 5 m, ridge 6.5 m, parapet shoulders 7.5 m, the middle steps 8.1 m and 8.8 m; courtyard wall 2.4 m.

Frame: h.site(74) at the north-west corner of the mapped outline: `along` runs east along San Antonio Street, `out`
runs south, away from the street, so the hall lies at along 0..15.3, out 0..32.8; the courtyard at along -13..0.
"""

NW = (30.309661, -104.019379)


def draw(h):
    s = h.site(74, *NW)
    L, D = 15.3, 32.8
    parts = [
        h.part(s.box(0, L, 0.8, D), 0, 6.5, 1.5, 'gabled'),          # the hall under its metal gable
        h.part(s.box(0, L, 0, 0.8), 0, 7.5),                          # the north front up to the parapet shoulders
        h.part(s.box(3.6, L - 3.6, 0, 0.8), 7.5, 8.1),                # first step
        h.part(s.box(5.6, L - 5.6, 0, 0.8), 8.1, 8.8),                # top step
        h.part(s.box(-13.0, 0, 0, 0.4), 0, 2.4),                      # courtyard wall on the street
        h.part(s.box(-13.0, -12.6, 0.4, D), 0, 2.4),                  # courtyard wall, west
        h.part(s.box(-12.6, 0, D - 0.4, D), 0, 2.4),                  # courtyard wall, south
    ]
    g = [
        '...........',
        '....###....',
        '..#######..',
        '###########',
        '###########',
        '#.#######.#',
        '###########',
        '###.....###',
        '###.....###',
        '###.....###',
        '###########',
    ]
    return {'o': [s.box(0, L, 0, D)], 'p': parts, 'v': 164, 'g': g}
