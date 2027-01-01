"""HOTA, Home of the Arts, Gold Coast: the HOTA Gallery of 2021 (ARM Architecture), the precinct's art museum: a
six-storey tower wrapped in coloured cells at the north-west end of a long, low gallery wing with a dark roof.

Only the gallery is drawn. HOTA Central, the theatre building of 1986 that the record's pin stands beside, lies
about 110 m to the north and is left as mapped.

The plan of the wing is OpenStreetMap's (way 1318916918, "Home of the Arts", tourism=gallery), which Esri's aerial
pictures agree with: about 100 m long and 30 to 35 m wide, with a small court cut into its north-east side and the
loading dock at the south-east end. The tower, about 22 m square and turned with the wing, and the low dark piece
on its lawn side are placed from the aerial picture, corrected for the lean of the tower in it; they are good to
about 4 m. Photographs: architectureau.com, hansenyuncken.com.au, indesignlive.com, australiandesignreview.com
(the building seen from the car park to the south-west and from the air).

No height is published. The tower is six storeys (Arup, City of Gold Coast): 30 m at about 5 m a gallery floor.
The wing stands a third as high as the tower in the photographs: 10 m. The south-east block (7 m) and the piece
on the lawn side of the tower (5 m) are estimates. The tower's top is faceted and one corner leans out as a
lookout; it is drawn as a plain block.

`along` runs east, `out` runs south, from a point in the wing at -28.002668, 153.416305.
"""


def draw(h):
    s = h.site(90, -28.002668, 153.416305)
    P = h.part
    tower = [(-50, -30), (-34, -47), (-18, -32), (-34, -15)]
    lawn = [(-34, -47), (-24, -57), (-8, -42), (-18, -32)]
    link = [(-35.5, -9.6), (-34, -15), (-18, -32), (-12, -35)]
    wing = [(-35.5, -9.6), (-12, -35), (-2.6, -30.7), (1.8, -24.2), (14.0, -6.4), (12.9, -5.6), (14.9, -3.1),
            (8.3, 1.3), (14.7, 11.8), (22.6, 6.9), (28.7, 15.2), (27.5, 16.4), (40.0, 34.0), (23.1, 44.4),
            (16.6, 49.0), (5.0, 32.5), (-3.5, 38.2), (-4.5, 36.7)]
    dock = [(23.1, 44.4), (40.0, 34.0), (53.2, 52.5), (33.9, 60.3)]
    outline = [(-50, -30), (-34, -47), (-24, -57), (-8, -42), (-12, -35), (-2.6, -30.7), (1.8, -24.2), (14.0, -6.4),
               (12.9, -5.6), (14.9, -3.1), (8.3, 1.3), (14.7, 11.8), (22.6, 6.9), (28.7, 15.2), (27.5, 16.4),
               (53.2, 52.5), (33.9, 60.3), (23.1, 44.4), (16.6, 49.0), (5.0, 32.5), (-3.5, 38.2), (-4.5, 36.7),
               (-35.5, -9.6), (-34, -15)]
    return {
        'o': [s.ring(outline)],
        'p': [
            P(s.ring(tower), 0, 30.0),      # the tower
            P(s.ring(lawn), 0, 5.0),        # the low dark piece towards the lawn
            P(s.ring(link), 0, 10.0),       # the entrance between tower and wing
            P(s.ring(wing), 0, 10.0),       # the gallery wing
            P(s.ring(dock), 0, 7.0),        # the loading dock end
        ],
        'v': 40,
        'g': [
            '.####......',
            '######.....',
            '#.##.#.....',
            '##..##.....',
            '#.##.#.....',
            '##..##.....',
            '#.##.#.....',
            '##..#######',
            '#.##.#.#.#.',
            '##..#.#.#.#',
            '###########',
        ],
    }
