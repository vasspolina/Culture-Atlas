"""Lenbachhaus, Luisenstrasse 33, Munich: the villa of the painter Franz von Lenbach (Gabriel von Seidl, 1887 to 1891),
its studio wing (1888) and gallery wing (1929), and the extension by Foster + Partners (opened 2013), a block clad in
gold-coloured copper-aluminium tubes along Richard-Wagner-Strasse.

The ochre villa and its wings stand round a garden court open to the east; the new building runs the length of the
street front on the west, with its widest and tallest volume, the gold "cube", at the south end towards Koenigsplatz
and the entrance on its east side, off a piazza south of the studio wing. Between the new block and the villa's west
wall runs a tall top-lit atrium. Sources: OpenStreetMap (outline and the parts of the villa, studio wing, gallery wing,
link and the 2013 building, with storey counts and dates), Dezeen's report of May 2013 (three storeys, the entrance
off a piazza, the long skylight beside the villa) and its photographs: the cube from the piazza, and the street front
seen north along Richard-Wagner-Strasse.

Published: the dates and storey counts. Estimated from the photographs: the gold cube 17 m (a glazed ground floor about
4.5 m high under two gallery storeys); the gold street wing 15 m; the old part at the north end of the street front
10.5 m; the villa's main block 18 m with a low pyramidal roof (OpenStreetMap: 17.8 m); the studio wing 11 m and the
gallery wing 11.5 m, both with hipped roofs; the link between them 9.5 m. Plan positions are OpenStreetMap's, read off
in this frame (its corners are nearly all square to it).

`along` runs north-north-east (bearing 22.6), with Richard-Wagner-Strasse; `out` runs east-south-east, into the garden
court, so the street front is at out = -12.7 and the gallery wing's east end at out = 53.6. The origin is the pin,
which stands on the new building just south of the villa.
"""


def draw(h):
    s = h.site(22.6)
    part = h.part

    outline = s.ring([(39.6, -12.7), (39.5, 53.6), (24.8, 53.6), (24.8, 16.1), (28.2, 16.1), (28.2, 10.3),
                      (18.5, 10.3), (18.5, 12.6), (1.6, 12.5), (1.4, 9.4), (-3.6, 9.4), (-3.5, 48.0), (-17.0, 48.0),
                      (-17.1, 15.4), (-13.4, 15.4), (-13.4, 12.6), (-40.9, 12.3), (-40.8, -12.5)])

    p = []
    # Foster + Partners, 2013: the gold cube at the south end, and the gold wing along the street.
    p.append(part(s.box(-40.8, -16.0, -12.6, 12.3), 0, 17.0))
    p.append(part(s.box(-16.0, 1.3, -12.6, 5.0), 0, 15.0))
    p.append(part(s.box(1.3, 18.4, -12.6, -3.9), 0, 15.0))
    p.append(part(s.box(18.4, 39.6, -12.7, 5.6), 0, 10.5))
    # The villa's main block, with its low pyramidal roof.
    p.append(part(s.box(1.3, 18.5, -3.9, 12.6), 0, 18.0, 3.5, 'pyramidal'))
    # The studio wing (Atelierfluegel, 1888) running east along the south of the court, and its join to the villa.
    p.append(part(s.box(-17.0, -3.5, 15.4, 48.0), 0, 11.0, 2.5, 'hipped'))
    p.append(part(s.ring([(-16.0, 5.0), (1.4, 5.0), (1.4, 9.4), (-3.6, 9.4), (-3.6, 15.4), (-13.4, 15.4),
                          (-13.4, 10.7), (-16.0, 10.8)]), 0, 10.0))
    # The gallery wing (Galeriefluegel, 1929) on the north of the court, and the link to the villa.
    p.append(part(s.box(24.8, 39.5, 16.1, 53.6), 0, 11.5, 3.0, 'hipped'))
    p.append(part(s.ring([(18.5, 5.6), (39.5, 5.6), (39.5, 16.1), (28.2, 16.1), (28.2, 10.3), (18.5, 10.3)]),
                  0, 9.5))

    g = ['...........',
         '.......#...',
         '......###..',
         '####.#####.',
         '####.#.#.#.',
         '####.#####.',
         '####.#.#.#.',
         '####.#####.',
         '###########']
    # The camera looks west-north-west across the garden court at the villa, the gold block behind it.
    return {'o': [outline], 'p': p, 'v': 292.6, 'g': g}
