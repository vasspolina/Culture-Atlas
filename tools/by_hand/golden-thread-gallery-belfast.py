"""Golden Thread Gallery, 23-29 Queen Street, Belfast: the former Corporation Gas Showroom (William Hastings, 1871;
front remodelled in the 1930s as an Art Deco stone screen; later the Craftworld shop, then derelict; restored for the
gallery, which opened here on 10 August 2024 over the ground and first floors of the whole building).

Organisation rule: the gallery is the building's only occupant (its own site and Belfast City Council: a venue over
two floors, lift to the first floor), so the building is drawn. Sources: the gallery's site and press (address,
dates, two floors), Archiseek (Hastings, 1871, the 1930s front) and its 1930s photograph of the front on Queen
Street: a flat-topped stone screen of four tall bays of windows between pilasters over a glazed shopfront with a
fascia, the word GAS in letters on the parapet, a three-storey Victorian building to its left (south) and the RUC
station to its right (north). OpenStreetMap maps the footprint (way 1414282812, unnamed; the gallery's node stands in
it): about 12.4 m of front on Queen Street and 15 m deep, with a 3.6 m step at the north-east corner and a small
jog at the back. The outline is taken as mapped.

Nothing about the height is published. Estimated from the photograph against the 12.4 m front: shopfront and fascia
to 5.5 m, the screen's top at 15.5 m. The depth of the tall front range and the height of the back (12 m) are
estimates: no aerial view was seen, and the back is drawn as one plain volume.

`along` runs north-north-east up Queen Street (bearing 8) from the south-east corner of the front; `out` runs
east-south-east, so the front is at out = 0 and the building lies at negative out, back to about out = -15.
The pin stands on the building.
"""

OUTLINE = [[-5.9334893, 54.598396], [-5.933433, 54.5983908], [-5.9334616, 54.5982805], [-5.933694, 54.5983024],
           [-5.9336772, 54.5983716], [-5.9337108, 54.5983747], [-5.9336996, 54.5984153], [-5.9334893, 54.598396]]

FRONT_TOP = 15.5     # top of the stone screen on Queen Street (estimate)
BACK_TOP = 12.0      # the rest of the building (estimate)
FASCIA = 5.5         # shopfront and fascia (estimate)


def draw(h):
    s = h.site(8, 54.5982805, -5.9334616)
    part = h.part
    pts = [s.of(p) for p in OUTLINE[:-1]]
    o_front = max(o for _, o in pts)
    p = []
    # The whole building to the height of the back.
    p.append(part(OUTLINE, 0, BACK_TOP))
    # The front range behind the stone screen, 5 m deep, to the screen's flat top.
    p.append(part(s.box(0.0, s.of(OUTLINE[1])[0], o_front - 5.0, o_front), BACK_TOP, FRONT_TOP))
    # The glazed shopfront set back under the fascia, and the fascia band.
    p.append(part(s.box(0.6, s.of(OUTLINE[1])[0] - 0.6, o_front - 0.6, o_front + 0.3), FASCIA - 0.8, FASCIA))
    # The two end pilasters standing a little proud of the screen and above it.
    for a0, a1 in ((0.0, 0.9), (s.of(OUTLINE[1])[0] - 0.9, s.of(OUTLINE[1])[0])):
        p.append(part(s.box(a0, a1, o_front - 1.0, o_front + 0.2), 0, FRONT_TOP + 0.6))
    # Its mark: the stone screen, four tall bays over the shopfront.
    mark = ['#########',
            '#.#.#.#.#',
            '#.#.#.#.#',
            '#.#.#.#.#',
            '#.#.#.#.#',
            '#.#.#.#.#',
            '#########',
            '#.......#',
            '#.......#']
    # Seen from Queen Street, looking west-north-west at the front.
    return {'o': [OUTLINE], 'p': p, 'v': 278, 'g': mark}
