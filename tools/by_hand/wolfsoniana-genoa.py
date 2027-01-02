"""Wolfsoniana, Via Serra Gropallo 4, Genoa Nervi: a plain three-storey block of 1957, built as a school by the city's technical office and refitted as
the museum in 2005 (arte.it). One long block on the lane under a low hipped roof, with a flat-roofed piece and a stair head behind it.

Measured, from Liguria's open building survey and the city's 1:1,000 map: the plan (the region's outline of this one building) and the eaves, 38.1 m above
the sea. Heights count from 27.6 m, the city survey's base level of the block (the yard behind is at 27.5): eaves 10.5. The lane falls about 2 m along the front.
The roof's hips, ridge line and the white stair head are placed from the city's 2021 aerial.
Photographs seen: the lane front with the museum's sign and the north end (whichmuseum.com), the lane (guidadigenova.it).
Estimated: the ridge (1.9 m above the eaves; it cannot be seen from the lane) and the stair head's top (level with the ridge).
Left out: the gabled hall joined on behind. OpenStreetMap counts it with the museum, but the region surveys it as a building of its own beside the
courts of the sports club at number 6, and no source seen gives it to the museum.

Frame: h.site(25, 44.382404, 9.044689): `along` runs north-north-east up the lane, `out` east-south-east; the front faces `out`.
"""


def draw(h):
    s = h.site(25, 44.382404, 9.044689)
    return {
        'o': [s.ring([(-20.7, 6.2), (8.8, 6.2), (8.8, -4.9), (4.4, -4.9), (4.4, -8.1), (-10.4, -8.1), (-10.4, -4.9), (-20.7, -4.9)])],
        'p': [
            h.part(s.box(-20.7, 8.8, -4.9, 6.2), 0, 12.4, 1.9, 'hipped'),     # the block on the lane
            h.part(s.box(-10.4, 4.4, -8.1, -4.9), 0, 10.5),                   # flat-roofed piece behind
            h.part(s.box(-6.3, -.7, -8.1, -1.5), 10.5, 12.4),                 # stair head
        ],
        'v': 245,
        'g': ['...........',
              '.#########.',
              '###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '###########',
              '#.#...#.#.#',
              '#.#...#.#.#'],
    }
