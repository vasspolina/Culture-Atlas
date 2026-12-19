"""Exploratorium, Pier 15, San Francisco (pier and shed 1931, bulkhead to the Embarcadero; refitted by EHDD with the
new Bay Observatory, opened 17 April 2013).

The museum fills the historic Pier 15: a two-storey stone bulkhead on the Embarcadero, with a pedimented central
pavilion and a great arch (lettered PIER 15), and behind it the long steel pier shed, nearly 800 ft out over the bay,
under one broad low roof covered with 5,874 solar panels and lit by clerestories along its sides. At the far end, on
the north side towards Pier 17, stands the only new building, a two-storey glass box (restaurant below, the Bay
Observatory gallery above, published as 6,000 sq ft).

Sources: OpenStreetMap's outline of the Pier 15 building (way 25478444, fetched from the OSM API), which matches the
shed and bulkhead on Esri satellite imagery and is kept as `o`; photographs on Wikimedia Commons (the bulkhead head-on
from the Embarcadero, its arch close up, the view from Telegraph Hill over Piers 17, 15 and 9 showing the roof and the
glass box, the plaza between Piers 15 and 17); Wikipedia and Architect magazine for the length, the panels and the
two-storey glass box; the SF Chronicle review for galleries about 30 ft to the rafters.
Published: the length (about 240 m; OSM's outline gives 251 m with the bulkhead), the Observatory's 6,000 sq ft and
two storeys. Estimated from the photographs (doors and people for scale): the bulkhead wings 10 m, the central
pavilion 19 m wide with corner piers at 12.8 m and its pediment at 15 m; the shed walls 9 m and its ridge 13.5 m; the
glass box 32 by 20 m (placed from the satellite image) and 11.5 m high.

`along` runs east-north-east out along the pier, from the Embarcadero facade (along = -17.6) to the bay end
(along = 233); `out` runs south-south-east, square to it, towards Pier 9. The pier's axis is out = -7.
"""


def draw(h):
    s = h.site(54.7, 37.8009, -122.39853)
    part = h.part
    o = [s.ring([(-17.6, -26.4), (-16.9, -0.6), (-17.6, 28.1), (-6.3, 28.8), (-5.9, 22.9), (11.9, 22.8), (11.9, 15.1),
                 (23.7, 18.6), (33.4, 20.3), (233.4, 20.3), (233.3, -17.2), (228.8, -17.1), (228.9, -35.6),
                 (207.1, -35.8), (207.1, -30.0), (193.8, -30.1), (193.8, -34.6), (181.7, -34.7), (10.9, -34.6),
                 (11.1, -26.9), (10.9, -17.2), (-10.3, -25.3), (-10.3, -26.6)])]
    p = []
    # The pier shed: walls to the clerestories' head, one broad low gable over the full width, ridge along the pier.
    p.append(part(s.box(11.0, 233.4, -34.6, 20.3), 0, 13.5, 4.5, 'gabled'))
    p.append(part(s.ring([(11.9, 15.1), (23.7, 18.6), (33.4, 20.3), (33.4, 15.1)]), 0, 9.0))
    # The bulkhead on the Embarcadero: two storeys of stone, flat-roofed behind a cornice.
    p.append(part(s.ring([(-17.6, -26.4), (-16.9, -0.6), (-17.6, 28.1), (-6.3, 28.8), (-5.9, 22.9), (11.9, 22.8),
                          (11.9, 15.1), (11.0, -17.2), (-10.3, -25.3), (-10.3, -26.6)]), 0, 10.0))
    # Its central pavilion over the arch: corner piers to 12.8 m and the pediment facing the street.
    p.append(part(s.box(-17.8, 4.0, -8.7, 10.3), 0, 15.0, 3.5, 'gabled'))
    p.append(part(s.box(-17.8, -12.0, -8.7, -5.0), 10.0, 12.8))
    p.append(part(s.box(-17.8, -12.0, 6.6, 10.3), 10.0, 12.8))
    # The Bay Observatory: the two-storey glass box at the bay end, on the north side of the pier.
    p.append(part(s.box(199.0, 231.0, -55.0, -35.0), 0, 11.5))
    p.append(part(s.box(208.0, 218.0, -50.0, -42.0), 11.5, 13.0))    # plant on its roof (white on the satellite image)
    # Its mark: the bulkhead pavilion, pediment and arch, between the two-storey wings.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '.#########.',
            '###########',
            '####...####',
            '###.....###',
            '###.....###',
            '###.....###',
            '###########']
    # Seen from the Embarcadero, looking out along the pier at the bulkhead's arch.
    return {'o': o, 'p': p, 'v': 55, 'g': mark}
