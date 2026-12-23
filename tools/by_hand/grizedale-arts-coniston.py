"""Lawson Park, Coniston (a Lake District hill farm above the east shore of Coniston Water, first recorded under Furness
Abbey in the 13th century; bought by John Ruskin in the late 19th century; refurbished by Sutherland Hussey Architects
2007-09 as the residency and base of Grizedale Arts).

The record stands for the farmhouse range: a long two-storey range of rubble slate stone under a slated gabled roof
with three ridge chimneys and roof lights, its front facing south-south-east over the garden, a small gabled porch on
that front, and at its west end a taller gabled block that projects forward toward the garden. The back of the east
half is deeper, drawn as a lean-to. The two small outbuildings to the south-west (one of them "The Black Shed") are
separate and not drawn.

Sources: OpenStreetMap way 128929005 "Lawson Park" (amenity=arts_centre, Wikidata Q6504995), whose outline is kept as
`o` and from whose corners every part is laid out; Wikipedia "Lawson Park" (history only, no dimensions); the one
photograph seen, Wikimedia Commons "Lawsonpark2009.jpg" (the south front from the garden, west block at the left).
No dimensions or heights are published. Estimated from the photograph: range about 5.5 m to the eaves and 8.5 m to the
ridge, west block 6 m and 9.5 m, chimney positions within a few metres.

Frame: h.site(80) at (54.3468, -3.0519): `along` runs east-north-east with the range, `out` runs south-south-east
toward the garden, in metres; the front wall stands at out = -1.1.
"""

LAT, LON = 54.3468, -3.0519

# OpenStreetMap way 128929005 in the frame (along, out).
OUTLINE = [(-21.8, 5.1), (-15.5, 5.1), (-15.5, -1.0), (17.0, -1.2), (16.9, -10.7), (-4.9, -10.6), (-4.9, -7.7),
           (-21.8, -7.6)]


def draw(h):
    s = h.site(80, LAT, LON)
    part, box = h.part, s.box
    p = [
        # The long range, one slated gabled roof.
        part(box(-15.5, 17.0, -7.6, -1.1), 0, 8.5, 3.0, 'gabled'),
        # Deeper back of the east half, as a lean-to.
        part(box(-4.9, 17.0, -10.7, -7.6), 0, 5.0, 1.5, 'skillion'),
        # The taller west block projecting toward the garden, ridge running north-south.
        part(box(-21.8, -15.5, -7.6, 5.1), 0, 9.5, 3.5, 'gabled'),
        # Porch on the garden front.
        part(box(-1.5, 1.5, -1.1, 0.6), 0, 3.2, 1.0, 'gabled'),
        # Ridge chimneys.
        part(box(3.0, 4.2, -4.9, -3.8), 7.0, 10.0),
        part(box(10.5, 11.7, -4.9, -3.8), 7.0, 9.6),
        part(box(14.2, 15.4, -4.9, -3.8), 7.0, 9.6),
    ]
    mark = ['.#.........',
            '###....#.#.',
            '####...#.#.',
            '#####......',
            '###########',
            '###########',
            '###########',
            '###########']
    # From the garden, looking north-north-west at the south front, the west block at the left.
    return {'o': [s.ring(OUTLINE)], 'p': p, 'v': 350, 'g': mark}
