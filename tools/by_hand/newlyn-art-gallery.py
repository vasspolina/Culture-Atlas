"""Newlyn Art Gallery, New Road, Newlyn (Penzance): the Passmore Edwards Art Gallery of 1895 by James Hicks of Redruth,
granite, Grade II (Historic England 1245365), with the slate-hung pavilion added on its seaward side in 2007 (MUMA,
after a RIBA competition). The gallery's second venue, The Exchange in Penzance, is not drawn: the pin stands here.

Sources: the OpenStreetMap outline (way 1071709451, Grade II, wikidata Q26537911), which is a clean pair of rectangles
and matches the Esri aerial view (a light gabled roof with its ridge running from the road towards the sea, a darker
slate roof along its north-east side, and at the seaward end a slate pavilion with its ridge across); Wikipedia (the
pavilion: glazed ground floor, first floor in wet-laid Cornish slate under a gabled roof); Commons photographs: the
road gable with its four copper panels over the carved name (geograph 5127146), the entrance bay with its arched door
up a flight of steps and the two-storey north-east side ('NAG ext.jpg'), and the pavilion seen across Newlyn Green
('Newlyn (2022-07-17) 01.jpg', a chimney at the hall's rear gable behind it).
No heights are published: all are estimated from the photographs (the gable about 12.5 m to its apex from the lower
ground, the side range two storeys, the pavilion two storeys under a gabled roof). Plan positions are OSM's.

Frame: `along` runs from New Road towards the sea (bearing 128, south-east), from the road gable's north corner;
`out` runs square to it, to the south-west. The hall spans out 3.2 to 11.5, the side range out 0 to 3.2, the pavilion
along 16 to 23.
"""


def draw(h):
    s = h.site(128, 50.10799770, -5.54877209)
    P = h.part
    parts = [
        # the 1895 gallery hall: one tall top-lit room over a lower storey, gable to the road
        P(s.box(0, 16.5, 3.2, 11.5), 0, 12.5, 3.8, 'gabled'),
        # entrance bay beside the road gable, the arched door up the steps
        P(s.box(0, 4.6, 0, 3.2), 0, 9.5, 2.0, 'gabled'),
        # two-storey side range along the north-east, slate roof below the hall's eaves
        P(s.box(4.6, 16.0, 0, 3.2), 0, 7.5, 1.5, 'hipped'),
        # chimney stack on the hall's seaward gable
        P(s.box(15.4, 16.4, 6.8, 7.9), 10.0, 14.6),
        # the 2007 pavilion: glazed ground floor, slate-hung first floor, gabled slate roof, ridge across
        P(s.box(16.0, 23.0, 3.1, 15.8), 0, 8.8, 2.6, 'gabled'),
    ]
    o = [s.ring([(0, 0), (16.0, 0), (16.0, 3.1), (23.0, 3.1), (23.0, 15.8), (17.0, 15.8), (17.0, 11.6), (0, 11.5)])]
    g = [
        '...#.......',
        '..###......',
        '.#####.....',
        '#######....',
        '#.#.#.#....',
        '#######.###',
        '#######.#.#',
        '#######.#.#',
        '#.#.#.#.#.#',
        '#######.###',
        '###########',
    ]
    return {'o': o, 'p': parts, 'v': 135, 'g': g}
