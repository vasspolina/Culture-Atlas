"""Museum London, 421 Ridout Street North, London, Ontario (Raymond Moriyama, 1980: the museum's own site and
Wikipedia), at the forks of the Thames. Six long parallel barrel vaults over dark metal walls, their south ends stepping
forward one pair at a time, a glazed corner with two rounded canopies toward the river, a terrace sunk in the middle of
the roof, and a seventh, lower vault along the lawn on the Ridout Street side.

Sources: OpenStreetMap way 119065782 (outline); Natural Resources Canada's open lidar (HRDEM, Lake Erie flight of May 2017,
1 m), which gives the plan and height of every vault; the Esri aerial (six vaults, the terrace, the low vault); two Flickr
photographs (the south-west corner from the street below; the low vault across the east lawn). The Centre at the Forks, a
room added in 2018 after the flight, is not told apart.

Measured (lidar): crowns, valleys, the steps of the south ends, the terrace, the low vault. Estimated from the photograph:
the two levels of the glazed corner and its canopies. The ground falls about 6 m from the lawn (east) to the river road
(south-west); heights here are counted from the road at the glazed corner, so the lawn side stands taller than it is.

Frame: h.site(70) at the point below: `along` runs east-north-east, across the vaults, `out` runs south-south-east, with
them, toward the river road, in metres.
"""

LAT, LON = 42.9826, -81.2551
CROWN, VALLEY = 15.9, 12.8
W = 7.75                                     # one vault
SOUTH = [18.6, 18.6, 22.8, 22.8, 25.2, 25.2]  # where each vault ends, west to east
NORTH = -25.6


def draw(h):
    s = h.site(70, LAT, LON)
    part = h.part
    p = []
    for i, end in enumerate(SOUTH):
        a0 = -26.2 + i * W
        runs = [(NORTH, -7.3), (7.2, end)] if i in (2, 3) else [(NORTH, end)]
        for o0, o1 in runs:
            p.append(part(s.box(a0, a0 + W, o0, o1), 0, CROWN, CROWN - VALLEY, 'round'))
    west, east = -26.2 + 2 * W, -26.2 + 4 * W
    p.append(part(s.box(west, east, -7.3, 7.2), 0, 12.9))            # the terrace sunk between the vaults
    # The glazed corner toward the river, in two levels, each under a canopy that stands out.
    p.append(part(s.box(-27.2, -12.5, 1, 20.2), 0, 9.2))
    p.append(part(s.box(-28.8, -11.5, 0, 21.8), 5.4, 6.4))
    p.append(part(s.box(-28.2, -11.5, 0, 21.2), 9.2, 10.2))
    # The low vault along the lawn, and the glazed strip that joins it.
    p.append(part(s.box(20.3, 22.8, -8.4, 24.4), 0, 10.0))
    p.append(part(s.box(22.8, 30.8, -8.6, 24.6), 0, 11.6, 2.9, 'round'))
    o = [s.ring([(-26.2, NORTH), (20.3, NORTH), (20.3, -8.6), (30.8, -8.6), (30.8, 24.6), (20.3, 24.6), (20.3, 25.2),
                 (east, 25.2), (east, 22.8), (west, 22.8), (west, 21.8), (-28.8, 21.8), (-28.8, 0), (-26.2, 0)])]
    # Its mark: the vault ends in a row over the glazed corner.
    mark = ['.#...#...#.',
            '###.###.###',
            '###########',
            '#.###.###.#',
            '#.###.###.#',
            '###########',
            '#.#.#.#####',
            '#.#.#.#####']
    # From the river road to the south-west, as the photograph is taken.
    return {'o': o, 'p': p, 'v': 25, 'g': mark}
