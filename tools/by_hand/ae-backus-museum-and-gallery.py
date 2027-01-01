"""A.E. Backus Museum & Gallery, 500 North Indian River Drive, Fort Pierce, Florida.

A single-storey gallery building beside the Indian River, opened in 1961 and enlarged in 2016: a broad square block
under a low hipped metal roof with a flat deck in the middle, a smaller hipped wing on its south side and a small room
at the north-west corner. Since 2016 the east front, towards the river walk, is a plain parapet wall hung with
reproductions of paintings, with a taller pier at its north end.

Sources: OpenStreetMap way 779006336 (named Backus Museum) for the wall lines, which fit the Esri aerial; the roofs
from the aerial; photographs of the east front and of the older teal entrance side (backusmuseum.org booking page,
whichmuseum.com, wqcs.org, Tripadvisor), each with the museum's sign.
Heights are read from the photographs by the doors and the single storey, none is published: eaves 3.4, roof 5.8,
south wing 5.2, east parapet 4.6, pier 6.4.
Left out: the tent canopies on the south-east terrace, the flat deck in the middle of the roof.

The frame stands at the middle of the building (27.452526, -80.323715), about 40 m east of the record's pin.
`along` runs east-south-east (bearing 102), towards the river; `out` runs south-south-west.
"""


def draw(h):
    s = h.site(102, 27.452526, -80.323715)
    p = []

    def box(a0, a1, o0, o1, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), 0, top, roof, shape))

    box(-14.6, 13.2, -15.3, 8.2, 5.8, 2.4, 'hipped')
    box(-8.5, 4.3, 8.2, 17.9, 5.2, 1.8, 'hipped')
    box(-15, -8, -20.3, -15.3, 4.2, 0.8, 'hipped')
    # east parapet wall and its pier
    box(13.2, 13.8, -11.6, 8.2, 4.6)
    box(10.6, 14.4, -15.8, -11.6, 6.4)
    o = [(-14.6, -15.3), (-15, -15.3), (-15, -20.3), (-8, -20.3), (-8, -15.3), (10.6, -15.8), (14.4, -15.8), (14.4, -11.6), (13.8, -11.6),
         (13.8, 8.2), (4.3, 8.2), (4.3, 17.9), (-8.5, 17.9), (-8.5, 8.2), (-14.6, 8.2)]
    return {'o': [s.ring(o)], 'p': p, 'v': 282, 'g': [
        '...#####...',
        '.#########.',
        '###########',
        '#.#.#.#.#.#',
        '###########']}
