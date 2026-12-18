"""Zeitz MOCAA, Silo District, V&A Waterfront, Cape Town (grain silo 1921-24; converted by Heatherwick Studio, 2014-17).

The record's mapped outline (tools/by_hand/mapped/zeitz-mocaa.json) is the Nedbank office some 90 m to the north-west,
and the pin stands on the Silo District's yellow picture frame on the square west of the building, about 65 m from
its middle. The silo is OpenStreetMap way 36852808 ("Zeitz Museum of Contemporary Art Africa (MOCAA)", Wikidata
Q28003638): a block 61.3 m east-west by 33 m north-south, with a strip 17.4 m wide reaching 3.9 m further south at its
west end. That outline matches the building's base on Esri aerial imagery, and is used here as it is.

Sources: the aerial view (the tower at the west end with the hotel's pool on its roof, about 20 m by 35-37 m; the
lower bins to the east, with a raised flat roof over their eastern part and two round tube tops standing on the lower
western part), the Wikipedia photographs "Silo at the Port of Cape Town 1.jpg" (from the south-west, during
conversion: the tall elevator tower in front, the row of cylinders behind it to the east) and "Zeitz Museum of
Contemporary Art Africa, Cape Town (1050775).jpg" (from the harbour: blank concrete below, five storeys of pillowed
glass, an open concrete frame on top with chamfered corners). Published: the tower 57 m (Wikipedia; Skyscraper Center
gives 58 m); 42 tubes 5.5 m across; the cylinder structure and atrium 27 m high (Dezeen); the tubes 33 m tall
(Engineering News), taken here as the top of the bins' raised roof. Estimated: the tower 21 m wide (the outline gives
the bins 40.3 m, seven tubes; the aerial gives the tower about 20 m), the tubes as seven along by six across, the glass
band from 29 to 52 m (five storeys counted in the photograph, about 4.6 m each), the crown 52-57 m (a deck and a thin
wall on each edge), the boxes on the tower's roof (from the aerial view and the harbour photograph), the raised roof's
extent and the 3 m tube tops.

`along` runs east (bearing 84.2) along the north face from the tower's north-west corner; `out` runs south.
"""


def draw(h):
    s = h.site(84.2, -33.9082787, 18.4226528)
    part = h.part
    p = []
    tw = 21.0                                       # the tower's width; the bins run from here to along = 61.1
    # The elevator tower: blank concrete to 29 m, the hotel's five storeys of pillowed glass (a hair proud), the open
    # concrete crown with chamfered corners to 57 m. Its plan is the outline's west end, the strip to the south included.
    tower = [(0, 0), (tw, 0), (tw, 33), (17.4, 33), (17.4, 36.9), (0, 36.9)]
    p.append(part(s.ring(tower), 0, 29.0))
    glass = s.ring([(-0.3, -0.3), (tw + 0.3, -0.3), (tw + 0.3, 33.3), (17.7, 33.3), (17.7, 37.2), (-0.3, 37.2)])
    for k in range(5):                              # one part a storey, so the floors show as lines
        p.append(part(glass, 29.0 + 4.6 * k, 29.0 + 4.6 * (k + 1)))
    crown = [(2.5, 0), (tw - 2.5, 0), (tw, 2.5), (tw, 31), (19.0, 33), (17.4, 33), (17.4, 34.4), (14.9, 36.9),
             (2.5, 36.9), (0, 34.4), (0, 2.5)]
    p.append(part(s.ring(crown), 52.0, 53.0))       # the roof deck
    # The crown's open frame: a thin wall on each edge of the deck, 53 to 57 m.
    for (a0, o0), (a1, o1) in zip(crown, crown[1:] + crown[:1]):
        L = ((a1 - a0) ** 2 + (o1 - o0) ** 2) ** 0.5
        na, no = -(o1 - o0) / L * 0.8, (a1 - a0) / L * 0.8     # inward, for a ring that runs clockwise on the map
        p.append(part(s.ring([(a0, o0), (a1, o1), (a1 + na, o1 + no), (a0 + na, o0 + no)]), 53.0, 57.0))
    # On the deck, inside the frame: the hotel's rooftop pavilion by the pool and two plant rooms.
    p.append(part(s.box(5.5, 14.0, 5.0, 15.0), 53.0, 56.0))
    p.append(part(s.box(4.0, 9.0, 21.0, 26.0), 53.0, 55.5))
    p.append(part(s.box(11.0, 16.0, 24.0, 30.0), 53.0, 55.5))
    # The bins: 42 tubes, seven along by six across, their outline the half-round of each outer tube, to 27 m.
    r, da, do = 2.75, 5.75, 5.5
    ca = [tw + da * (i + 0.5) for i in range(7)]   # tube middles along
    co = [r + do * j for j in range(6)]             # and out
    from math import cos, sin, radians
    def arc(a, o, t0, t1, n=8):
        return [(a + r * cos(radians(t0 + (t1 - t0) * k / n)), o + r * sin(radians(t0 + (t1 - t0) * k / n))) for k in range(n + 1)]
    ring = [(tw, co[0])]
    for a in ca[:-1]:                               # north face, west to east
        ring += arc(a, co[0], 180, 360)
    ring += arc(ca[-1], co[0], 180, 450, 12)        # the north-east tube, round to the east face
    for o in co[1:-1]:                              # east face, north to south
        ring += arc(ca[-1], o, 270, 450)
    ring += arc(ca[-1], co[-1], 270, 540, 12)       # the south-east tube, round to the south face
    for a in reversed(ca[:-1]):                     # south face, east to west
        ring += arc(a, co[-1], 0, 180)
    ring.append((tw, co[-1]))
    p.append(part(s.ring(ring), 0, 27.0))
    # The raised flat roof over the eastern bins (the head house, with the sculpture garden), to 33 m.
    p.append(part(s.box(37.0, 59.5, 2.0, 31.0), 27.0, 33.0))
    # Two cut tubes standing a little above the lower roof by the tower.
    for a in ca[:2]:
        p.append(part(s.circle(a, co[1], r, 24), 27.0, 30.0))
    outline = [[18.4226528, -33.9082787], [18.422693, -33.9086086], [18.4228807, -33.9085929], [18.4228764, -33.9085579],
               [18.4233493, -33.9085183], [18.4233133, -33.9082233], [18.4226528, -33.9082787]]
    # Its mark: the tall tower with its grid of glass storeys on the left, the fluted bins and raised roof to the right.
    mark = ['#####......',
            '#.#.#......',
            '#####......',
            '#.#.#......',
            '#####......',
            '#####..####',
            '###########',
            '#####.#.#.#',
            '#####.#.#.#',
            '#####.#.#.#',
            '###########']
    # Seen from the square to the south-west, as in the photograph: the tower's west face in front, the bins beyond.
    return {'o': [outline], 'p': p, 'v': 45, 'g': mark}
