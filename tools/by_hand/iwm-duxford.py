"""Imperial War Museum Duxford, a former RAF airfield south of Cambridge: the American Air Museum at the west (Foster and Partners
with Ove Arup, 1995-97; Historic England 1468998), a shell of concrete cut from a torus with one glass wall towards the
runway; the three double-bay hangars of 1917-18 with their Belfast-truss roofs (Hangars 3, 4 and 5); Hangar 2; the
long-arched AirSpace, which grew out of Hangar 1; and the Land Warfare Hall, now closed, at the far south-west.

The outlines are OpenStreetMap's. All heights are measured on the Environment Agency's 1 m lidar surface model, above the ground
at each building (30 to 33 m): the American Air Museum 18.4 m at the top of its glass wall, AirSpace 22 m, Hangar 2 12 m, the
Belfast roofs 11.5 m. The shell is drawn from its height contours in the same survey, level by level, with the grass
bank it rises from. It was sized to hold a B-52 (61 m across, tail 16 m high). Checked against photographs of the
American Air Museum from the front and the back (manchesterhistory.net, AJ Buildings Library), of AirSpace in construction
(building.co.uk), and of the airfield, a hangar and the Land Warfare Hall (dark-tourism.com).
Estimated: the low doors at the ends of the Belfast hangars (3 m), and the width of the Land Warfare Hall's vault, where
dark roofs gave the laser few echoes; the blue trusses above its side roofs are left out. The control tower and the other small airfield buildings are left out.
Each building has a frame of its own at its middle: `along` runs with the front, `out` to the right of it.
"""


def draw(h):
    part = h.part
    p, outlines = [], []

    def lean(ring, base, top, roof, falls):
        return [[ring], base, top, roof, 'skillion', falls % 360, 0]

    def ridged(ring, base, top, roof, falls, shape='gabled'):
        return [[ring], base, top, roof, shape, falls % 360, 0]

    # The American Air Museum: the glass wall is at out = 23.6; half widths of the shell at each distance back from it.
    s = h.site(32.8, 52.092494, 0.125785)
    outs = (23.6, 15, 6, -4, -13, -21, -28, -34, -40, -45, -50, -55)
    levels = [  # (from, to, where the level ends at the back, half widths)
        (0, 2.5, -64.0, (42.5, 42.2, 41.7, 40.5, 39.3, 38.2, 36.0, 34.2, 31.5, 30.0, 27.2, 23.7)),
        (2.5, 4.0, -62.0, (40.3, 40.0, 39.5, 39.0, 37.5, 36.0, 33.7, 31.7, 29.5, 26.2, 23.7, 20.2)),
        (4.0, 5.5, -60.5, (38.8, 38.0, 38.2, 36.8, 36.0, 33.5, 31.2, 29.5, 26.5, 23.0, 19.7, 14.0)),
        (5.5, 7.0, -56.8, (36.8, 36.5, 35.7, 34.2, 32.5, 30.7, 29.0, 26.0, 22.7, 19.5, 15.0, 8.0)),
        (7.0, 8.5, -51.4, (34.3, 34.2, 33.7, 31.8, 30.2, 27.5, 25.0, 22.2, 19.2, 14.0, 4.6)),
        (8.5, 10.0, -45.6, (31.8, 31.5, 30.5, 28.8, 27.2, 24.0, 21.5, 17.7, 12.7)),
        (10.0, 11.5, -39.5, (28.8, 28.5, 27.7, 25.7, 23.5, 20.5, 16.2, 11.2)),
        (11.5, 13.0, -32.4, (25.8, 25.5, 24.5, 22.5, 19.7, 16.2, 9.5)),
        (13.0, 14.5, -23.6, (21.8, 21.5, 21.0, 18.0, 14.2, 7.2)),
        (14.5, 16.0, -14.6, (17.5, 16.8, 15.5, 12.2, 4.7)),
        (16.0, 17.2, -2.5, (12.2, 12.0, 9.0)),
        (17.2, 18.0, 7.0, (7.6, 6.3)),
        (18.0, 18.4, 14.0, (4.6,)),
    ]
    for lo, hi, back, half in levels:
        right = [(3.3 + w, o) for w, o in zip(half, outs)]
        left = [(3.3 - w, o) for w, o in zip(half, outs)]
        p.append(part(s.ring(right + [(3.3, back)] + left[::-1]), lo, hi))
    outlines.append(s.ring([(31.1, -36.3), (26.1, -42.6), (19.4, -48.3), (11.6, -52.4), (3.4, -53.8), (-2.9, -52.7), (-10.4, -49.1), (-17.6, -43.1), (-22.8, -36.4),
                            (-27.9, -27.3), (-31.7, -18.0), (-34.3, -9.3), (-37.1, 2.7), (-39.2, 23.7), (49.9, 23.6), (46.1, 1.2), (43.4, -9.2), (39.6, -20.0)]))

    # AirSpace: one long arch, built from a middle roof and two falling strips on each side.
    s = h.site(107.9, 52.09663, 0.136685)
    p += [
        ridged(s.box(-35, 35, -61.9, 61.9), 0, 22.1, 4.6, 107.9),
        lean(s.box(35, 44.5, -61.9, 61.9), 0, 17.5, 3.0, 107.9),
        lean(s.box(44.5, 51.5, -61.9, 61.9), 0, 14.5, 3.9, 107.9),
        lean(s.box(-44.5, -35, -61.9, 61.9), 0, 17.5, 3.0, 287.9),
        lean(s.box(-51.5, -44.5, -61.9, 61.9), 0, 14.5, 3.9, 287.9),
        part(s.box(-34.7, 37.3, 61.9, 64.7), 0, 10.0),
    ]
    outlines.append(s.box(-51.5, 51.5, -62.0, 64.7))

    # Hangar 2: two wide gables.
    s = h.site(76.3, 52.095725, 0.133167)
    p += [ridged(s.box(-37, 37, -38.8, 0), 0, 12.1, 3.4, 166.3), ridged(s.box(-37, 37, 0, 38.8), 0, 12.1, 3.4, 166.3)]
    outlines.append(s.box(-37, 37, -38.8, 38.8))

    # Hangars 3, 4 and 5: two shallow vaults side by side, and the lower doors at the sides.
    for bearing, lat, lon, a, o in ((60.7, 52.094943, 0.131027, 26.7, 33.4), (60.8, 52.094119, 0.1287, 25.9, 34.9), (61.0, 52.093739, 0.127517, 26.3, 32.1)):
        s = h.site(bearing, lat, lon)
        p += [ridged(s.box(-a, a, -o + 2, 0), 0, 11.6, 3.4, bearing + 90, 'round'), ridged(s.box(-a, a, 0, o - 2), 0, 11.6, 3.4, bearing + 90, 'round'),
              part(s.box(-a, a, -o, -o + 2), 0, 3.0), part(s.box(-a, a, o - 2, o), 0, 3.0)]
        outlines.append(s.box(-a, a, -o, o))

    # The Land Warfare Hall: flat roofs on both sides of a raised barrel vault, which runs out over the entrance at the east end.
    s = h.site(58.6, 52.090402, 0.122819)
    p += [part(s.box(-69.6, 69.6, -22.6, 22.6), 0, 5.8), ridged(s.box(-46.0, 77.7, -4.9, 5.1), 5.8, 9.9, 2.0, 148.6, 'round'),
          part(s.box(69.6, 74.5, -4.9, 5.1), 0, 5.8), part(s.box(69.6, 71.6, -7.9, 8.2), 0, 5.0)]
    p += [part(s.box(76.4, 77.2, o - 0.4, o + 0.4), 0, 7.9) for o in (-4.4, 4.6)]
    outlines.append(s.ring([(69.6, -22.6), (69.6, -7.9), (77.7, -7.9), (77.7, 8.2), (69.6, 8.2), (69.6, 22.6), (-69.6, 22.6), (-69.6, -22.6)]))

    # The American Air Museum from the runway: the shallow arch and its glass wall.
    mark = ['...........',
            '...#####...',
            '..#.#.#.#..',
            '.##.#.#.##.',
            '.#..#.#..#.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': outlines, 'p': p, 'v': 303, 'g': mark}
