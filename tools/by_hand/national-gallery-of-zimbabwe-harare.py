"""National Gallery of Zimbabwe (opened as the Rhodes National Gallery), 20 Julius Nyerere Way at Park Lane, beside
Harare Gardens (Montgomerie and Oldfield, winners of a Federation-wide competition; built from 1955, opened 16 July 1957).

There was no mapped file for this record. The outline is OpenStreetMap's way 297170048 "National Gallery of Zimbabwe",
a rectilinear ring written out below in metres. The massing comes from the two photographs in the Wikipedia article
(Wikimedia Commons, "National_Gallery_Zimbabwe.jpg", the street front seen from its east end, and
"Entrance_to_the_National_Gallery_of_Zimbabwe.jpg", the entrance colonnade and pool) and from Esri World Imagery seen
straight down. To the street: one long flat-roofed slab of two storeys, its upper floor a continuous band of louvres
and tall glazing with a mosaic panel at the west end; under the western part the ground floor is set back behind a row
of round columns and a pool, the entrance; under the eastern part a travertine wall. Behind the eastern part, the
double-height top-lit hall: seven long roof lanterns running back from the street, a flat strip in front of them and
behind. Behind the western part a small open court (paved) and, beyond it, a lower wing.
Published: the opening date and the architects. The plan sizes are OpenStreetMap's (front 72.2 m, eastern block 39.6 m
deep, western slab 18.5 m deep), which the imagery confirms. No heights are published; all are estimates from the
photographs, scaled by people at the entrance: ground floor 5 m, parapet 11.5 m, lanterns 2.5 m above the roof, the
rear wing 7.5 m. The lanterns' number and spacing (7 at about 5 m) are counted on the imagery; the column spacing
(about 5.5 m) is read from the entrance photograph.
`along` runs east-north-east along the street front from the building's west corner (beside Harare Gardens) towards
Jomo Kenyatta Lane; `out` runs square to it towards the street, so the building lies at negative out; the street front
is at out = 0, the building from along = 0 to 72.2.
"""

# OpenStreetMap's outline (way 297170048), as (along, out) in metres from the frame below.
OUTER = [(0.0, 0.0), (72.15, 0.05), (72.17, -39.63), (15.94, -39.67), (15.93, -29.41), (27.67, -29.40), (27.66, -18.49),
         (0.0, -18.5)]


def draw(h):
    # The frame's origin is the west corner of the street front.
    s = h.site(76.1, -17.8251577, 31.0485417)
    part = h.part
    p = []
    g1, top = 5.0, 11.5           # ground floor, parapet
    # The street slab's ground floor: in the west the glazed entrance hall set back behind the colonnade, in the east
    # the travertine wall, a little behind the upper floor's face.
    p.append(part(s.box(0, 28.5, -18.5, -4.5), 0, g1))
    p.append(part(s.box(28.5, 72.15, -39.6, -1.0), 0, g1))
    # The colonnade: round columns along the front under the overhang.
    for a in (2.5, 8.0, 13.5, 19.0, 24.5):
        p.append(part(s.circle(a, -2.2, 0.4, 12), 0, g1))
    # The upper floor along the whole front: the band of louvres and glazing with the mosaic at the west end.
    p.append(part(s.box(0, 72.15, -18.5, 0), g1, top))
    # The eastern block behind it: the double-height hall and its galleries, under one flat roof at the parapet.
    p.append(part(s.box(27.66, 72.15, -39.6, -18.5), g1, top))
    # The hall's seven roof lanterns, running back from the street, with a flat strip before and behind them.
    for i in range(7):
        a0 = 34.5 + i * 5.1
        p.append(part(s.box(a0, a0 + 4.3, -33.5, -9.5), top, top + 2.5, 2.5, 'gabled'))
    # Behind the open court: the lower rear wing.
    p.append(part(s.box(15.93, 27.66, -39.65, -29.4), 0, 7.5))
    o = s.ring(OUTER)
    # Its mark: the street front, the long glazed upper floor raised on columns in the west, the lanterns behind.
    mark = ['......#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#####',
            '#.#.#.#####',
            '###########']
    # Seen from Julius Nyerere Way: the camera looks north-north-west at the front, a little from its east end.
    return {'o': [o], 'p': p, 'v': 336, 'g': mark}
