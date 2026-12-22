"""Fire Station: Artist in Residence, Doha: the 1982 Civil Defence headquarters on Mohammed Bin Thani Street, Wadi
Al Sail, converted for Qatar Museums by Ibrahim Al Jaidah (Arab Engineering Bureau), opened 2015.

The complex, as photographs and the satellite view show it:
  - the main block: a slab of about six storeys behind its bronze "honeycomb" sun screen, with a grey concrete stair
    core rising above it; its short face, with the entrance, looks onto Mohammed Bin Thani Street;
  - the former fire-engine garage, two storeys with its yellow roller doors, now the 700 m2 Garage Gallery (AEB);
    flat roof with two rows of skylights;
  - the firemen's drill tower, free-standing in the plaza north of the garage, now clad in steel mesh with LEDs;
  - the 2014 annex, a U-shaped low building with a zinc roof round the plaza (workshops, cinema, Cafe 999).
Sources: OpenStreetMap ways 489425039 ("Fire Station", Kaart ground survey 2017: the main block and garage, kept as
mapped) and 489425040 (a rough trace of the annex, not used); Google and Esri satellite views (annex and tower
positions, measured on the image; OSM roads line up with it); photographs on firestation.org.qa, qm.org.qa (old Civil
Defence views and 2025 plaza views) and aeb-qatar.com. Published: the 700 m2 garage gallery and the 10,654 m2
built-up area. All heights are estimates: the slab from its storeys (about 24 m), the garage from its doors and
parapet (9.5 m), the tower from its shadow measured against the garage's (about 30 m), the annex about 9 m.

Frame: `along` runs east-north-east (bearing 70) with the street front, `out` runs square to it towards the street
(south-south-east); the origin is the record's pin, which stands on the garage roof.
"""


def draw(h):
    s = h.site(70)
    P = h.part
    parts = [
        # main block: the honeycomb slab, its podium end at the street, the stair core
        P(s.ring([(-14.7, -26.0), (-2.3, -26.0), (-2.3, 12.0), (-14.7, 12.0)]), 0, 24),
        P(s.ring([(-14.7, -29.1), (-2.3, -29.1), (-2.3, -26.0), (-14.7, -26.0)]), 0, 9),
        P(s.ring([(-14.7, 12.0), (-4.0, 12.0), (-4.0, 14.1), (-14.7, 14.1)]), 0, 9),
        P(s.box(-3.5, 1.5, -25.5, -18.5), 0, 27),
        # the garage (Garage Gallery) and the glazed entrance lobby where it meets the slab
        P(s.box(-4.0, 33.6, -18.0, 5.4), 0, 9.5),
        P(s.box(-2.3, -0.5, -18.0, 5.3), 0, 10.5),
        # the drill tower in the plaza
        P(s.box(33.5, 38.5, -38.5, -33.5), 0, 30),
        P(s.box(33.0, 39.0, -39.0, -33.0), 29, 30.6),
        # the annex: west, north and east wings round the plaza
        P(s.box(-21.0, 0.0, -92.0, -54.0), 0, 9),
        P(s.box(-24.0, 61.0, -117.0, -92.0), 0, 9),
        P(s.box(41.0, 63.0, -92.0, -60.0), 0, 9),
    ]
    outline = [
        s.ring([(-14.7, -29.1), (-2.3, -29.1), (-2.3, -18.1), (33.6, -18.0), (33.6, 5.4), (-4.0, 5.3), (-4.0, 14.1),
                (-14.7, 14.1)]),
        s.box(33.0, 39.0, -39.0, -33.0),
        s.ring([(-24.0, -117.0), (61.0, -117.0), (63.0, -92.0), (63.0, -60.0), (41.0, -60.0), (41.0, -92.0),
                (0.0, -92.0), (0.0, -54.0), (-21.0, -54.0), (-21.0, -92.0), (-24.0, -92.0)]),
    ]
    mark = [
        '........##.',
        '........##.',
        '.#####..##.',
        '.#.#.#..##.',
        '.#####..##.',
        '.#.#.#..##.',
        '.#####..##.',
        '.#.#.#..##.',
        '.#########.',
        '.#.#.#.#.#.',
        '.#########.',
    ]
    return {'o': outline, 'p': parts, 'v': 320, 'g': mark}
