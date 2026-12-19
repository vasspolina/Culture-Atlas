"""Tate Liverpool's temporary venue: the Longitude Building, Mann Island, Liverpool (Broadway Malyan, built 2008 to
2013 as one of the three Mann Island Buildings). Tate Liverpool's own home, a warehouse block of the Royal Albert Dock,
has been closed for refurbishment since 2023; meanwhile Tate shows its collection in the RIBA North galleries on the
ground floor of the Longitude Building (OpenStreetMap nodes "Tate Liverpool", noted as a temporary gallery located in
RIBA North, and "RIBA North", both inside this building on its west side). The pin stands on it. The floors above are
apartments; the building is drawn because it is the one the gallery occupies now.

The Longitude Building is the eastern of the two black-glass residential wedges on Mann Island; the Latitude Building
(west) mirrors it across Equator House, the glass atrium between them, and the glass office tower No. 1 Mann Island
stands to the east. Neither of those is drawn here. In plan it is a triangle: a straight west wall on the atrium,
about 78 m long, running north from the Canning Dock side; a 46 m south front on the dock; and a long diagonal east
wall closing to a 10 m wide end at the north. Over a glazed ground floor the black mass rises full height along the
west wall, then its roof, clad like the walls, slopes down eastward almost to the ground-floor roof at the south-east
corner, so from the dock the building reads as a tall wedge. Sources: OpenStreetMap (way 1426659207 and its parts,
outline taken as mapped; its roof direction of 315, falling north-west, disagrees with the photographs and is not
used); Wikipedia, "Mann Island Buildings" (three buildings of 13 storeys, 42.2, 43.2 and 52.9 m); photographs on
Wikimedia Commons: "Mann Island Buildings - geograph.org.uk - 5869004" (from Canning Dock, south), "Latitude and
Longitude Buildings, Liverpool - geograph.org.uk - 6429604" (from the Albert Dock, south-east), "RIBA North
2026011401" and "2026011403" (the atrium and the Latitude wedge), "Liverpool (50338157826)" (the Latitude roof).

Published: the heights of the two residential blocks, 42.2 and 43.2 m (which is which is not stated; 43 m used). The
52.9 m block is taken to be the office tower, which OpenStreetMap maps as the tallest. Estimated from the photographs:
the glazed ground floor 7 m (as OpenStreetMap maps it), the flat strip along the west wall about 8 m wide before the
slope starts, and the low edge of the slope at the south-east corner about 12 m.

`along` runs north (bearing 0) up the west wall from its south-west corner, which is the origin; `out` runs east,
across the building. The south front is at along = 0 (falling to -1.7 at the south-east corner), the north end at
along = 77.5, the west wall at out = 0 to 1.6.
"""

TOP = 43.0       # the residential blocks: 42.2 and 43.2 m published
GLASS = 7.0      # the glazed ground floor, RIBA North and Tate
LOW = 12.0       # the low edge of the roof slope, at the south-east corner
STRIP = 8.0      # the flat top along the west wall


def draw(h):
    s = h.site(0, 53.403151, -2.993707)
    part = h.part
    # The mapped corners, in metres: south-west, west wall, north-west, north-east, south-east.
    sw, w, nw, ne, se = (0.0, 0.0), (32.1, 0.2), (77.5, 1.6), (77.6, 11.3), (-1.7, 46.1)
    outline = s.ring([sw, w, nw, ne, se])

    def east_wall(a):
        """`out` of the diagonal east wall at `along` = a."""
        return se[1] + (ne[1] - se[1]) * (a - se[0]) / (ne[0] - se[0])

    def south_front(o):
        return sw[0] + (se[0] - sw[0]) * o / se[1]

    p = []
    # The glazed ground floor under the whole block.
    p.append(part(outline, 0, GLASS))
    # The flat-topped strip along the west wall, full height.
    a_n = 77.55
    p.append(part(s.ring([sw, w, nw, (a_n, STRIP), (south_front(STRIP), STRIP)]), GLASS, TOP))
    # The rest, its roof sloping down to the east, to the low corner at the south-east.
    slope = part(s.ring([(south_front(STRIP), STRIP), (a_n, STRIP), ne, se]), GLASS, TOP, TOP - LOW, 'skillion')
    slope[5] = 90
    p.append(slope)
    g = [
        '####.......',
        '######.....',
        '#######....',
        '########...',
        '#########..',
        '##########.',
        '###########',
        '###########',
        '...........',
        '#.#.#.#.#.#',
        '###########',
    ]
    return {'o': [outline], 'p': p, 'v': 345, 'g': g}
