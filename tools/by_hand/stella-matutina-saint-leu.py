"""Musée Stella Matutina, Saint-Leu: the Stella Matutina sugar works (closed 1978), a museum since 1991, rebuilt
2011-2015: the tall steel factory shed under a pitched roof, higher at its south end, and along its whole west side
a lower wing, 116 m long, faced in timber slats; a square block at the south-east, and a low planted building
across the north end by the car park.

The plan follows the land registry outlines in OpenStreetMap and IGN's aerial picture. All heights are from IGN's
surface model less terrain (about 1 m rough): the shed 19 m at the eaves and 23 m at the ridge, its south end 24
and 27 m; the west wing 15.5 to 18 m beside the shed's north half and about 11 m south of that; the south-east
block 10 m; the north building 3.5 m. Photographs (image search: the museum's own drone picture on rentiles.fr,
filmfrance.net, guide-reunion.fr, imazpress.com, all captioned with the museum) show the slatted west side and the
shed above it. The red steel frame before the west side, the tanks and the tent roof are left out; the sheds to
the north-east are not drawn, as nothing ties them to the museum. The east side was seen only from the air.
`along` runs north with the long west front, `out` runs east, measured from the pin at the foot of that front.
"""


def draw(h):
    s = h.site(0, -21.202551, 55.295349)
    part, box = h.part, s.box
    p = [
        # The factory shed, and its higher south end (ridge north-south on both).
        part(box(-22, 27, 22, 48), 0, 23, 4, 'gabled'),
        [[box(-44, -22, 22, 48)], 0, 27, 3, 'gabled', None, 1],
        # The west wing: the high part beside the shed, its roof rising to the shed; the long low part.
        part(box(-7, 18, 3, 22), 0, 15.5),
        s.slope(((-7, 3), (18, 3)), ((-7, 22), (18, 22)), 15.5, 18),
        part(box(-98, -7, 3, 22), 0, 11),
        part(box(-103, -77, 22, 47), 0, 10),
        part(box(34, 43, -18, 47), 0, 3.5),
    ]
    mark = ['.......##..',
            '......####.',
            '.....######',
            '.....######',
            '###########',
            '#.#.#.#.###',
            '#.#.#.#.###',
            '###########']
    o = [s.ring([(-98, 3), (18, 3), (18, 22), (27, 22), (27, 48), (-44, 48), (-44, 22), (-77, 22), (-77, 47),
                 (-103, 47), (-103, 22), (-98, 22)]), box(34, 43, -18, 47)]
    return {'o': o, 'p': p, 'v': 90, 'g': mark}
