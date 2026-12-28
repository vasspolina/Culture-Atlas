"""Forum Frohner, Krems-Stein: a windowless exposed-concrete exhibition hall of 2007 by Friedrich and Lukas Goebl (nextroom),
set in the garden of the former Minorite monastery and joined to it by a glass passage.

Measured: the plan, from OpenStreetMap, which agrees with Austria's open aerial (basemap.at): 22.7 by 11 m. The heights are
scaled from the architects' section, whose widths agree with the map to within 0.5 m: the hall stands 6.5 m above its own floor
and the monastery's door level, the passage 4.2 m. The garden to the north lies about 2 m higher, so from there only some
4.3 m of concrete shows; the map is flat, so the full wall is drawn.
Seen in photographs: the garden end, the passage from outside, the long side beside it, the monastery front on the square.
Left out: the monastery itself. Visitors come in through its front on Minoritenplatz, but it is shared with the Ernst Krenek
Forum and others. The roof lights seen from above are too low to draw.
Estimated: the thickness of the passage's roof.

`along` runs north-east across the hall (bearing 53); `out` runs south-east with its length, towards the square.
"""


def draw(h):
    s = h.site(53, 48.4039, 15.58452)
    part, ring = h.part, s.ring
    hall = [(-5.2, -11.0), (5.8, -10.9), (5.5, 11.8), (-5.5, 11.7)]
    p = [part(ring(hall), 0, 6.5),
         part(ring([(-1.4, 11.7), (1.8, 11.7), (1.8, 15.8), (-1.4, 15.8)]), 0, 3.5),
         part(ring([(-1.6, 11.7), (2.0, 11.7), (2.0, 15.8), (-1.6, 15.8)]), 3.5, 4.2)]
    outline = ring([(-5.2, -11.0), (5.8, -10.9), (5.5, 11.8), (2.0, 11.7), (2.0, 15.8), (-1.6, 15.8), (-1.6, 11.7), (-5.5, 11.7)])
    # Its mark: the closed concrete block and the open glass passage at its end.
    mark = ['...########',
            '...########',
            '...########',
            '###########',
            '#.#########',
            '#.#########',
            '#.#########']
    # From the garden, north-east of the hall: the long blank wall, with the passage at its far left end.
    return {'o': [outline], 'p': p, 'v': 215, 'g': mark}
