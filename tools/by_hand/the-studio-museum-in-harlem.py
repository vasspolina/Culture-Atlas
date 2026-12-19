"""The Studio Museum in Harlem, 144 West 125th Street (Adjaye Associates with Cooper Robertson; opened 15 November 2025).

A seven-level, 82,000 sq ft building of dark precast concrete and glass that runs through the block from 125th Street to
124th Street, on the site of the museum's old home (OpenStreetMap still maps the old lots: BIN 1057819 at 22.3 m and the
one-storey strip BIN 1085732 beside it; together they are the new building's ground). Sources: the photographs of the
125th Street front in Dezeen (10 Nov 2025, straight on and from the east and west), the roof-terrace photograph, Esri
World Imagery of the roof (mechanical plant under the top box at the front, the terrace behind it with its black
pyramid), the 2017 section from Lenox Avenue (Architectural Record), and press texts (through-block site, roof terrace
on the sixth level from the top box back to the 124th Street wall).
Published: through-block, seven levels, roof terrace on the sixth, 26 ft lobby. Estimated: every height, scaled from
the straight-on photograph by the lot's 22.9 m frontage (lower block 20.7 m, fifth-floor tier to the terrace at 26.3 m,
a recessed level, the top box from 29 m to 37.8 m); the top box's depth (about 25 m) from the roof imagery; the
pyramid's size; the 124th Street side drawn at terrace height, as in the section, since no photograph of it was seen.
`along` runs east along 125th Street from the lot's west corner (0) to its east corner (22.9); `out` runs south into
the block from the 125th Street front (0) to the 124th Street wall (about 61). The lot is a slight parallelogram, so
positions are spread between its four mapped corners.
"""

FW = (-73.9476239, 40.8085217)   # 125th Street, west corner
FE = (-73.9473912, 40.8084157)   # 125th Street, east corner
RE = (-73.9477386, 40.8079379)   # 124th Street, east corner
RW = (-73.9479785, 40.8080342)   # 124th Street, west corner
WIDE, DEEP = 22.9, 61.0


def at(a, o):
    """A point `a` m along the front and `o` m back from it, spread over the four corners."""
    u, v = a / WIDE, o / DEEP
    front = [FW[i] + (FE[i] - FW[i]) * u for i in (0, 1)]
    rear = [RW[i] + (RE[i] - RW[i]) * u for i in (0, 1)]
    return [round(front[i] + (rear[i] - front[i]) * v, 7) for i in (0, 1)]


def box(a0, a1, o0, o1):
    r = [at(a0, o0), at(a1, o0), at(a1, o1), at(a0, o1)]
    return r + [r[0]]


def draw(h):
    part = h.part
    p = []
    # The lower block: lobby, galleries and studios, the full lot from street to street, to 20.7 m.
    p.append(part(box(0, WIDE, 0, DEEP), 0, 20.7))
    # The fifth-floor tier, set back a little from 125th Street, with an open box at its east end; behind, the body
    # of the building rises to the terrace floor at 26.3 m.
    p.append(part(box(0, 16.5, 1.2, DEEP), 20.7, 26.3))
    p.append(part(box(16.5, WIDE, 5.0, DEEP), 20.7, 26.3))
    p.append(part(box(21.9, WIDE, 0.6, 5.0), 20.7, 26.3))
    # The terrace's parapet: along 124th Street and down both sides behind the top box.
    p.append(part(box(0, WIDE, DEEP - 0.4, DEEP), 26.3, 27.4))
    p.append(part(box(0, 0.4, 25.0, DEEP), 26.3, 27.4))
    p.append(part(box(WIDE - 0.4, WIDE, 25.0, DEEP), 26.3, 27.4))
    # The recessed level under the top box.
    p.append(part(box(1.0, 21.9, 2.5, 25.0), 26.3, 29.0))
    # The top box, the windowless "corona" that screens the plant: closed to the west, an open frame to the east.
    p.append(part(box(0.4, 14.2, 0.5, 25.0), 29.0, 37.8))
    p.append(part(box(14.2, 21.9, 4.5, 25.0), 29.0, 37.8))
    p.append(part(box(14.2, 21.9, 0.5, 4.5), 36.8, 37.8))
    p.append(part(box(21.2, 21.9, 0.5, 4.5), 29.0, 36.8))
    p.append(part(box(14.2, 21.9, 0.5, 4.5), 29.0, 29.8))
    # The black pyramid in the middle of the terrace, a skylight into the core.
    p.append(part(box(8.0, 15.0, 27.5, 34.5), 26.3, 32.3, 6.0, 'pyramidal'))
    o = box(0, WIDE, 0, DEEP)
    # Its mark: the stacked front on 125th Street, the open top box over the recessed level and the glazed ground floor.
    mark = ['########',
            '#..#####',
            '#..#####',
            '########',
            '.######.',
            '##.#####',
            '########',
            '###.####',
            '########',
            '###.####',
            '##....##']
    # The front faces 125th Street to the north-north-east: the camera looks south-south-west at it.
    return {'o': [o], 'p': p, 'v': 211, 'g': mark}
