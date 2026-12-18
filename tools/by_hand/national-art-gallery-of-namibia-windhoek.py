"""National Art Gallery of Namibia, corner of John Meinert Street and Robert Mugabe Avenue, Windhoek.

A modernist flat-roofed block on the north side of the National Theatre of Namibia, whose dark fly tower rises behind
it. No architect, date or dimension was found in the sources. OpenStreetMap maps the building (way 751008591, no name,
no height) right around the record's pin and a "National Art Gallery of Namibia" gallery point inside it; the theatre
is the next way to the south. The outline is taken from OpenStreetMap as it stands: it matches the roofs in Esri aerial
imagery. The aerial view shows two main roofs: a west hall under a sawtooth roof of seven east-west skylight ribs, with
a narrow flat strip on its east side, projecting about 6 m further north to the street, and a flat-roofed block to the
east, set back, with a lower flat strip along the south side joining the theatre. A Panoramio photograph on Wikimedia
Commons (taken from John Meinert Street, looking south-southwest) shows the east block's north face: two storeys,
white and rendered red with the gallery's name, its ground on a low plinth, and a curved canopy over the steps in the
corner against the taller stone-clad hall, whose east face has tall narrow windows. All heights are estimates from that
photograph: the east block about 9 m, the stone hall about 11 m with its ribs to 12 m, the south strip about 5 m.

`along` runs a little north of east (bearing 87), along the John Meinert Street front, from the pin; `out` runs south,
towards the theatre.
"""


def draw(h):
    s = h.site(87)
    part = h.part
    ring = s.ring([(-15.7, -11.1), (1.4, -11.1), (1.4, -4.7), (18.2, -4.7), (18.2, 9.0), (3.6, 9.0), (3.6, 13.8),
                   (-15.7, 13.8)])
    p = []
    # The stone-clad west hall, forward to the street, and the flat strip on its east side.
    p.append(part(s.box(-15.7, -3.2, -11.1, 9.6), 0, 11.0))
    p.append(part(s.box(-3.2, 1.4, -11.1, 9.6), 0, 11.3))
    # Its sawtooth roof: seven skylight ribs running east-west.
    for i in range(7):
        o0 = -10.6 + i * 2.9
        p.append(part(s.box(-15.2, -3.6, o0, o0 + 2.2), 11.0, 12.0, 1.0, 'skillion'))
    # The two-storey east block, set back from the street, its red north face carrying the name.
    p.append(part(s.box(1.4, 18.2, -4.7, 9.0), 0, 9.0))
    p.append(part(s.box(1.6, 18.0, -4.5, 8.8), 9.0, 9.4))          # white parapet band
    p.append(part(s.box(9.0, 11.5, 0.0, 2.0), 9.4, 10.2))            # roof plant
    # The low strip along the south side, joining the theatre.
    p.append(part(s.box(-15.7, 3.6, 9.6, 13.8), 0, 5.0))
    # The curved canopy over the entrance steps, in the corner against the hall.
    p.append(part(s.box(1.5, 4.8, -8.4, -4.7), 2.8, 4.3, 0.9, 'round'))
    # Its mark: the east block's north face with its big window, the canopy, and the taller stone hall at the right.
    mark = ['...........',
            '........###',
            '........###',
            '#######.###',
            '#..####.###',
            '#..####.###',
            '#######.###',
            '#.####...##',
            '#.####.#.##',
            '#.####.#.##',
            '###########']
    # Seen from John Meinert Street: the camera looks south-southwest at the north faces.
    return {'o': [ring], 'p': p, 'v': 195, 'g': mark}
