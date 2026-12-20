"""Haus Rabe, Ebertstraße 26, Zwenkau (Adolf Rading, 1929 to 1931; interior art by Oskar Schlemmer).

A doctor's house and practice in the form of a nearly cubic white block with a flat roof, three storeys round a
two-storey living hall. Sources: the street view from Ebertstraße (Wikimedia Commons, "Zwenkau Haus Rabe von 1930.jpg")
and the six garden and side views "Außenaufnahmen Haus Rabe 01" to "06" there; German Wikipedia ("Haus Rabe") for the
plan: almost square facades, the practice on the ground floor, a winter garden on an Altan before the living hall on
the garden side with a stair down into the garden. The footprint is OpenStreetMap's way 472064547 (tagged with the
house's Wikidata item, Q72207231), 11.7 m along the street by 11.2 m deep, and is kept as mapped. No heights are
published: the 9.8 m to the parapet is estimated from the photographs (three storeys, a facade a little lower than it is
wide); the street canopy on its posts (about 3 m up, reaching past the east corner), the Altan and the glazed winter
garden (about 3.3 m to 9.4 m, the left half of the garden front) and the garden stair are placed from the photographs.
`along` runs east along the street front from the house's northwest corner; `out` runs south, into the garden; the
street front is at out = 0, the garden front at out = 11.24.
"""


def draw(h):
    s = h.site(91.6, 51.218084, 12.3342121)   # the northwest corner of the mapped outline
    part = h.part
    W, D, H = 11.68, 11.24, 9.8
    p = []
    # The cube.
    p.append(part(s.box(0, W, 0, D), 0, H))
    # The street front: a thin flat canopy over the practice entrance at the east end, on three slender posts,
    # running on a little past the corner along the east side.
    p.append(part(s.box(6.4, W + 2.2, -2.6, 1.6), 2.85, 3.1))
    for a in (6.7, 10.0, W + 1.9):
        p.append(part(s.box(a - 0.15, a + 0.15, -2.45, -2.15), 0, 2.85))
    # The garden front: the Altan (a slab on the ground-floor ceiling) with the glazed winter garden on it,
    # and the straight stair that runs down from it to the east.
    p.append(part(s.box(1.8, 7.3, D, D + 2.2), 2.7, 3.3))
    p.append(part(s.box(2.4, 7.0, D, D + 1.9), 3.3, 9.4))
    for i in range(4):
        a = 7.3 + i * 0.8
        p.append(part(s.box(a, a + 0.8, D + 1.2, D + 2.2), 0, 3.0 - i * 0.75))
    o = [s.box(0, W, 0, D)]
    g = [
        '.##########',
        '.##########',
        '.####....##',
        '.##########',
        '.###.....##',
        '.###.....##',
        '.###.....##',
        '.##########',
        '######.####',
        '#.#.#.#####',
        '#.#.#.#####',
    ]
    # The street front faces north: the camera looks south.
    return {'o': o, 'p': p, 'v': 180, 'g': g}
