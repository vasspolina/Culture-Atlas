"""Hagley Museum and Library: the Henry Clay Mill, the museum's visitor centre and main exhibit building, 200 Hagley
Creek Road, on the west bank of the Brandywine (built 1813-15 as the Duplanty, McCall & Co. cotton-spinning mill; a metal
keg shop from 1884; restored 1954-57 and opened as the museum in May 1957).

The record's pin sits on this building, the one OpenStreetMap tags as the museum (way 317023775, "Henry Clay Factory").
The library and Eleutherian Mills, the du Pont house, stand elsewhere on the grounds. Sources: the National Register
photographs of Eleutherian Mills (1971, "western and southern (front) elevations, the Henry Clay Mill") and of the Hagley
inventory (S-3, the south gable seen across the creek), and Esri aerial imagery, which shows the roof and the shadow that
the tower casts. Published: three storeys of stone; the first mill 73 by 44 ft (13.4 m wide). Today's length (33 m) is
the mapped outline, which the aerial matches; the photographs show one plain gabled roof the whole way. Estimated from
the photographs and the shadow lengths: eaves at 12 m, ridge at 16.8 m; the square stone tower at the north gable end,
centred on the ridge and 2.5 m proud of the wall, stone to 16 m; its white stuccoed stage to 19 m under a low hipped
roof; the belfry to 21 m and its pyramid to 23.2 m. `along` runs north-northeast down the mill from the south gable
(the front, with its central door bay) to the tower; `out` runs east, towards the creek.
"""


def draw(h):
    # The middle of the mapped outline; its long sides run at 13.3 degrees.
    s = h.site(13.3, 39.774901, -75.577844)
    part = h.part
    p = []
    # The mill: three storeys of stone under one gabled roof, ridge along its length.
    p.append(part(s.box(-16.5, 16.5, -6.7, 6.7), 0, 16.8, 4.8, 'gabled'))
    # The tower at the north gable: stone to just under the ridge.
    p.append(part(s.box(13.0, 19.0, -3.0, 3.0), 0, 16.0))
    # Its white stuccoed stage above the roof, under a low hipped roof.
    p.append(part(s.box(13.3, 18.7, -2.7, 2.7), 16.0, 19.0, 0.6, 'hipped'))
    # The belfry and its pyramid.
    p.append(part(s.box(14.4, 17.6, -1.6, 1.6), 19.0, 21.0))
    p.append(part(s.box(14.2, 17.8, -1.8, 1.8), 21.0, 23.2, 2.2, 'pyramidal'))
    # The ground it covers, as OpenStreetMap maps it.
    o = [[-75.5778834, 39.7750597], [-75.5777158, 39.7750292], [-75.5778044, 39.7747416], [-75.5779721, 39.7747722],
         [-75.5778834, 39.7750597]]
    # Its mark: the long west side, three rows of windows, the belfry tower over the north end.
    mark = ['..#........',
            '.###.......',
            '.###.......',
            '#####......',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the southwest, as in the National Register photograph: the south gable and the west side, the tower beyond.
    return {'o': [o], 'p': p, 'v': 40, 'g': mark}
