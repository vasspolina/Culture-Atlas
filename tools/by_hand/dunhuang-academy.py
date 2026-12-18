"""Dunhuang Academy at the Mogao Caves: the Nine-Storey Building (Jiucenglou), the timber front of Cave 96.

The record is the body that runs the Mogao Caves; its pin stands on the square in front of the Nine-Storey Building, the
site's emblem, which shelters the 35.5 m seated Maitreya carved and modelled in the cliff in 695. The front was first
four storeys, raised to five in 874-885 and again in 1898, and given its present nine-storey form in the 20th century
(English Wikipedia, "Mogao Caves"). Published: the height, 45 m (Ctrip and other Chinese guides), and the statue,
35.5 m. The footprint is OpenStreetMap's way 1308425685, named 九层楼 (Cave 96): about 21.5 m along the cliff and 27 m
from the front hall back into the cliff. Estimated from one photograph taken square to the front from the square
(Wikimedia Commons, "Jiucenglou of Mogao Caves.jpg"), scaled by the visitors at the door and corrected for the camera
looking up: the front hall (eaves at 6 m, ridge at 10 m, 19 m wide), and above it six tiers of storeys and flared eaves
that narrow and step back towards the cliff to the top roof at 45 m, set in the earth-coloured walls that close the
shaft on each side. `along` runs north up the cliff face (bearing 356.8, the front's own line); `out` runs east, away
from the cliff, so the front hall's face is at out = 0 and the cliff at out = -27.
"""


def draw(h):
    # The middle of the front, 23 m west of the pin, on OpenStreetMap's east edge of the building.
    pin = h.site(0)
    lon, lat = pin.at(-2.05, -23.4)
    s = h.site(356.8, lat, lon)
    part = h.part
    p = []
    # The earth-coloured walls that close the shaft round the statue, stepping in as they rise.
    p.append(part(s.box(-9.5, 9.5, -27, -8.0), 0, 24.0))
    p.append(part(s.box(-8.5, 8.5, -27, -9.0), 24.0, 34.0))
    p.append(part(s.box(-6.8, 6.8, -27, -10.0), 34.0, 40.5))
    # The front hall at the foot, with its broad hipped roof.
    p.append(part(s.box(-9.5, 9.5, -8.0, 0), 0, 6.0))
    p.append(part(s.box(-11.3, 11.3, -8.5, 1.5), 6.0, 10.0, 4.0, 'hipped'))
    # The storeys above: (bottom, eave, eave top, face, body half-width, eave half-width).
    tiers = [(10.0, 15.9, 17.9, -7.0, 8.0, 9.6),
             (17.9, 23.8, 25.8, -7.5, 7.5, 8.8),
             (25.8, 31.3, 33.9, -8.0, 6.5, 7.6),
             (33.9, 36.2, 38.6, -8.5, 5.8, 6.6),
             (38.6, 40.5, 42.5, -9.0, 5.3, 6.1)]
    for lo, eave, hi, face, body, wide in tiers:
        p.append(part(s.box(-body, body, -15.0, face), lo, eave))
        p.append(part(s.box(-wide, wide, -15.0, face + 1.6), eave, hi, hi - eave - 0.3, 'hipped'))
    # The top storey and its roof, to 45 m.
    p.append(part(s.box(-5.0, 5.0, -15.0, -9.5), 42.5, 43.5))
    p.append(part(s.box(-6.0, 6.0, -15.5, -8.0), 43.5, 45.0, 1.5, 'hipped'))
    # The ground it covers, as OpenStreetMap outlines it, in metres east and north of the pin.
    outline = [(-50.1, 7.2), (-48.9, -14.2), (-31.8, -13.3), (-22.8, -12.8), (-24.0, 8.7), (-33.4, 8.2)]
    o = [pin.at(n, e) for e, n in outline]
    # Its mark: tiers of flared eaves narrowing to the top roof, over the wide hall roof and its columns.
    mark = ['.....#.....',
            '...#####...',
            '....###....',
            '..#######..',
            '....###....',
            '..#######..',
            '...#####...',
            '.#########.',
            '...#####...',
            '###########',
            '.#.#.#.#.#.']
    # Seen from the square, as in the photographs: the camera looks west at the front.
    return {'o': [o + [o[0]]], 'p': p, 'v': 267, 'g': mark}
