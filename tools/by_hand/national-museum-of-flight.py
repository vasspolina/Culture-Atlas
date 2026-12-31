"""National Museum of Flight, East Fortune: the four Second World War hangars of the airfield, used as the museum's halls.

Drawn: the Concorde hangar with the curved hut and passage joined to its side, the Civil Aviation hangar, the Military
Aviation hangar and the Conservation hangar, which can be visited on the daily talks. The museum's smaller wartime huts, the cafe
and the aircraft outside are not drawn.
Measured: all plans and levels (Scottish Government 50 cm lidar, phase 3, each hangar above the ground at its own doors), which
agrees with the Esri aerial: Concorde hangar 74.8 by 38.5 m, ridge 12.0 m, eaves 9.0; Civil 58 by 31.8, 8.6 and 6.9; Military
58.3 by 31.7, 8.5 and 6.8; Conservation 59.1 by 32.5, 8.5 and 6.9; hut 4.3, passage 3.3. OpenStreetMap's outlines are right to
1 or 2 m. The field rises about 9 m from the Concorde hangar to the Conservation hangar; here all four stand on one level.
Seen: the long side and door end of the Concorde hangar, the other hangars in close views and from the air.
A guess: nothing in the main shapes; that the hut's roof is a half circle comes from photographs.
Left out: the door rails sticking out at the corners, doors, windows, roof seams, plant behind the Concorde hangar.

Each building has its own frame: `along` runs with its ridge, `out` to the right of it, in metres.
"""


def draw(h):
    part = h.part
    p, o = [], []

    def hall(lat, lon, b, a0, a1, o0, o1, top, roof, shape='gabled'):
        s = h.site(b, lat, lon)
        q = part(s.box(a0, a1, o0, o1), 0, top, roof, shape)
        q[5] = (b + 90) % 360                   # the roof falls square to the ridge
        p.append(q)
        o.append(s.box(a0, a1, o0, o1))
        return s

    concorde = hall(55.9963, -2.71733, 131.9, -45.0, 29.8, -24.8, 13.7, 12.0, 3.0)
    hall(55.9963, -2.71733, 131.9, -.6, 29.0, 31.4, 39.2, 4.3, 3.9, 'round')
    p.append(part(concorde.box(9.2, 13.3, 13.7, 31.8), 0, 3.3))
    o.append(concorde.box(9.2, 13.3, 13.7, 31.8))
    hall(55.99505, -2.71877, 129.4, -20.5, 37.5, -12.8, 19.0, 8.6, 1.7)      # Civil Aviation
    hall(55.996, -2.7214, 104.4, -25.5, 32.8, -13.0, 18.7, 8.5, 1.7)         # Military Aviation
    hall(55.9952, -2.72365, 85.2, -35.5, 23.6, -12.2, 20.3, 8.5, 1.6)        # Conservation
    mark = ['...........',
            '...........',
            '.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '#.........#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '...........']
    # From the south, over the car park.
    return {'o': o, 'p': p, 'v': 345, 'g': mark}
