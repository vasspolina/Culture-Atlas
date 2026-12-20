"""Gudskul, Jalan Durian Raya 30A, Jagakarsa, South Jakarta.

The school and shared ground of ruangrupa, Serrum and Grafis Huru Hara, here since 2018 (founded that year, after
Gudang Sarinah). It is no single designed building but a compound of plain existing structures: a long white-roofed
hall at the back (the soundproofed auditorium), a narrower two-storey wing north of it (the second-floor common room
and library are described in a 2025 visit report), a two-storey brick block behind the street front carrying a rusted
billboard frame with the "30A" and Gudskul roundel sign, and at the street a low white one-storey building with a
steel-truss canopy over the driveway on its south side, which leads into a yard with containers and timber studios.

Sources: OpenStreetMap way 521159382 ("Gudskul", amenity arts_centre, Jalan Durian 30; a 16 x 31 m block, which is
shifted about 8 m west of the hall the aerial shows); Esri World Imagery and Bing aerial tiles at zoom 19 (about
0.3 m a pixel) for every footprint here; one street photograph from Jalan Durian looking west (Tokyo Art Beat
report, Oct 2025) for the street building, canopy and billboard block. No dimensions or heights are published:
every plan figure is measured off the aerial, every height is estimated from storeys (about 3.5 m a storey). The
yard's containers and sheds are left out.

`along` runs north, `out` runs east, both in metres from the OSM Gudskul block's centre.
"""


def draw(h):
    s = h.site(0, -6.31857, 106.81541)
    P = h.part
    parts = [
        # the hall (auditorium): white metal gable, ridge north-south
        P(s.box(-33.0, -1.6, 1.4, 13.4), 0, 8.5, 2.5, 'gabled'),
        # lower lean-to along its west side (grey roof on the aerial)
        P(s.box(-33.0, -1.6, -5.6, 1.4), 0, 5.0, 1.0, 'skillion'),
        # two-storey north wing (common room and library upstairs)
        P(s.box(-1.6, 19.9, 5.4, 13.4), 0, 7.5, 1.0, 'gabled'),
        # two-storey brick block behind the street front
        P(s.box(-7.6, 18.9, 15.9, 22.4), 0, 7.0),
        # billboard frame on its roof, facing the street
        P(s.box(8.0, 16.0, 21.6, 22.4), 7.0, 11.0),
        # white one-storey street building
        P(s.box(10.9, 18.4, 29.5, 39.5), 0, 3.8, 0.8, 'gabled'),
        # steel canopy over the driveway, south of it
        P(s.box(5.4, 10.9, 31.0, 40.5), 3.2, 4.6, 1.2, 'gabled'),
    ]
    o = [s.box(-33.0, -1.6, -5.6, 13.4), s.box(-1.6, 19.9, 5.4, 13.4),
         s.box(-7.6, 18.9, 15.9, 22.4), s.box(10.9, 18.4, 29.5, 39.5)]
    g = [
        '...........',
        '......####.',
        '......#..#.',
        '......####.',
        '.......#...',
        '.###...#...',
        '#...#.####.',
        '.#.#..#..#.',
        '.#.#..#..#.',
        '.#.#..####.',
        '###########',
    ]
    return {'o': o, 'p': parts, 'v': 270, 'g': g}
