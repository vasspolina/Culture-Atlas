"""TAK Theater Liechtenstein (Theater am Kirchplatz), Reberastrasse 12, Schaan: the village's old gymnasium, a
two-storey hall under hipped roofs, turned into a theatre in the 1970s and later given a blue stage tower on its north
side, a white drum at the street that carries the letters of its name, and a grey foyer wing on the car-park side.

The outline is OpenStreetMap's (way 297737051); the parts are read from Esri's aerial picture laid over it and from
photographs on schaan.li, tak.li and freizeit-guru.li (street side with the drum, car-park side with the tower, and one
drone picture from the south-east). No height is published. Read from the photographs: the hall's eaves 7.5 m (a tall
ground floor and a low upper row of windows), its ridge 11.5 m, the drum 5 m (beside people and a van). Estimated: the
stage tower 14 m (some 2.5 m above the ridge in the drone picture), the foyer wing 7 m falling to 4.5 m.
`along` runs east-south-east (118.5 degrees), from the car park to Reberastrasse; `out` runs south-south-west.
"""


def draw(h):
    s = h.site(118.5)
    part, box = h.part, s.box
    p = [
        part(box(-6.4, 8.0, -14.5, -5.2), 0, 14.0),                        # stage tower
        part(box(-6.4, 5.0, -5.2, 7.2), 0, 11.5, 4.0, 'hipped'),           # the hall, ridge running to the tower
        part(box(-6.4, 8.3, 3.6, 10.7), 0, 11.5, 4.0, 'hipped'),           # its south end, ridge across
        part(box(-0.3, 1.1, -2.0, -0.6), 11.3, 12.6, 0.5, 'pyramidal'),    # ventilator on the ridge
        part(box(5.0, 9.8, -5.2, 3.6), 0, 4.2),                            # terrace block between hall and drum
        part(s.circle(12.0, -1.0, 2.5, 24), 0, 5.0),                       # the drum with the letters
        part(s.ring([(-8.3, -14.5), (-6.4, -14.5), (-6.4, -2.0), (-13.2, -2.0)]), 0, 7.0),   # grey foyer wing
        [[s.ring([(-13.2, -2.0), (-6.4, -2.0), (-6.4, 8.2), (-17.2, 8.2)])], 0, 7.0, 2.5, 'skillion', 208.5, 0],
    ]
    outline = [(-6.4, 8.2), (-17.2, 8.2), (-8.3, -14.5), (8.0, -14.5), (8.0, -5.2), (9.8, -5.2), (9.8, -2.4),
               (12.0, -3.5), (14.5, -1.0), (12.0, 1.5), (9.8, 0.4), (9.8, 3.6), (8.3, 3.6), (8.3, 10.7), (-6.4, 10.7)]
    # The tower behind the hipped hall, the drum at the street.
    mark = ['.....#####.',
            '.....#####.',
            '..#..#####.',
            '.#####.###.',
            '#######.##.',
            '#######.##.',
            '#.#.#.#.###',
            '#######.###',
            '#.#.#.#.###']
    return {'o': [s.ring(outline)], 'p': p, 'v': 300, 'g': mark}
