"""Old Mill Cultural Centre, Canefield, Dominica: the 18th-century sugar works of the Canefield estate, single-storey
ranges of rough stone under red hipped roofs, with the square stone chimney of the boiling house standing at the
inner corner on the road side. The north block is the widest; a narrower wing with arched, shuttered openings
runs south from it to the car park, where its end wall carries the centre's sign.

Sources: OpenStreetMap way 361451995 (named) for the outline, checked on the Esri aerial; photographs from the road
(dom767.com, internationalsteam.co.uk), of the chimney (travel.domnik.net), of the wing's garden side (dom767.com)
and of the sign end (mindtrip.ai).

No height is published. Read from the photographs: walls one storey, about 4.2 m under the wing's eaves (arched
openings about 2.8 m), ridges about 7 and 8 m, the chimney about twice the ridge, 14 m. The exact spot of the
chimney within the corner is placed from the photographs, not measured.

along runs east by south along the north wall (bearing 101) from the north-west corner; out runs south by west.
"""


def draw(h):
    a = h.site(90).at(-3.8, -18.6)
    s = h.site(100.9, a[1], a[0])
    P = [
        h.part(s.box(0, 21.2, 0, 13.4), 0, 8, 3.5, 'hipped'),          # north block
        h.part(s.box(6.05, 14.5, 13.4, 37.1), 0, 7, 2.8, 'hipped'),    # south wing
        h.part(s.box(0, 6.05, 13.4, 20.45), 0, 3.6),                   # low room in the corner
        h.part(s.box(0.6, 2.8, 18.0, 20.2), 0, 9),                     # chimney, drawn in a little higher up
        h.part(s.box(0.8, 2.6, 18.2, 20.0), 9, 14),
    ]
    o = s.ring([(0, 0), (21.2, 0), (21.2, 13.4), (14.5, 13.4), (14.5, 37.1), (6.05, 37.1), (6.05, 20.45), (0, 20.45)])
    return {
        'o': [o],
        'p': P,
        'v': 75,            # from the road, at the chimney
        'g': ['..##.......',
              '..##.......',
              '..##.......',
              '..##.......',
              '..##..####.',
              '.###.######',
              '###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#'],
    }
