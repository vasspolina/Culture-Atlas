"""MuSaBa, Parco Museo Santa Barbara, Mammola: the Rosa dei Venti, the hexagonal stone hall built in 2008-2013 to show Nik Spatari's works, with two
floors on the downhill side and a low six-sided tiled roof. It is the building OpenStreetMap names MuSaBa and tags as the museum.

Plan: OpenStreetMap, on the satellite picture. Heights are read from two photographs (siviaggia.it, calabrianellanima.com), scaled on the mapped sides and
on the lower door, and agree only within about a metre: walls 6.0 on the downhill (east) side, tip of the roof 8.2. Calabria has no open survey heights.
Left out: the chimney at the tip, the open covered walk that leads off to the north-east, and the park's other buildings: the ruined monastery with its
church, the guest house and the chapel.

Frame: h.site(0, 38.34912, 16.2562): `along` runs north, `out` east.
"""


def draw(h):
    s = h.site(0, 38.34912, 16.2562)
    hexagon = [(-17.6, 27.1), (-10.3, 30.9), (-10.5, 40.6), (-17.8, 44.5), (-26.8, 40.6), (-26.6, 32.1)]
    return {
        'o': [s.ring(hexagon)],
        'p': [h.part(s.ring(hexagon), 0, 8.2, 2.2, 'pyramidal')],
        'v': 290,
        'g': ['.....#.....',
              '...#####...',
              '.#########.',
              '###########',
              '#.#.###.#.#',
              '#.#.###.#.#',
              '###########',
              '###########',
              '##.#####.##'],
    }
