"""Tallinn Art Hall (Tallinna Kunstihoone), Vabaduse valjak 8, on the north side of Freedom Square (Anton Soans with
Edgar Johan Kuusik, opened 15 September 1934; a side building of 1953, a superstructure by Kuusik of 1962; renovated by
KUU Architects, Juhan Rohtla, closed March 2021, reopened 13 November 2026).

This is the 1934 hall on the square, the building the pin stands on, not the Lasnamae Pavilion the institution used
while it was closed. It stands in the row of the square's north side, between the taller block at Vabaduse valjak 10
(west) and Vabaduse valjak 6 (east), so only its front to the square and its roof are free. Two parts: a block of six
storeys on the square, 21 m wide and 14 m deep, with a flat front (the tall glazed bay of 1934, later covered, is
flush with the wall), a recessed entrance with two round columns between two shallow canopies, and a stair or lift
housing on the roof at its east end; behind it a lower wing of three storeys of galleries, 11.5 m wide, running 23.5 m
back into the block, with a rounded north-west corner.

Sources: OpenStreetMap (way 200852811, wikidata Q18625817, and its two parts 1186163338, six levels, and 1186163339,
three levels), whose outline is taken as it is; Estonian Wikipedia for the dates; Wikimedia Commons photographs
"Tallinna Kunstihoone 2018. aasta kevadel..jpg" (the front, from the square), "Tallinna Kunstihoone.jpg" (the front in
1934) and "Elamu Vabaduse valjak 10 3094-Tallinna kunstihoone 3093.jpg" (the row from Harjumagi). Published: nothing in
metres beyond the mapped plan. Estimated from the photographs: the front block 24 m to its parapet (six rows of windows,
lower than its western neighbour, mapped at 28 m; OpenStreetMap's 28 m for the hall is taken as too high), the roof
housing 2.5 m above it, the entrance recess 2.5 m deep and 4.5 m high, the canopies at 4.3 m, the gallery wing 14 m.

`along` runs east along the front to the square (bearing 86.9), from the front's west corner (along 0) to its east
corner (along 21); `out` runs south, towards the square, so the front is at out = 0 and the back of the gallery wing at
out = -39.7.
"""

BEARING = 86.93
ORIGIN = (59.4342404, 24.744537)     # the front's west corner on the square

FRONT = [[24.744537, 59.4342404], [24.7449073, 59.4342505], [24.7449046, 59.4343743], [24.7448136, 59.4343728],
         [24.7448122, 59.4343921], [24.744612, 59.4343882], [24.7446125, 59.4343666], [24.7445315, 59.4343656],
         [24.744537, 59.4342404]]
WING = [[24.744612, 59.4343882], [24.7448122, 59.4343921], [24.7448086, 59.4344432], [24.7448025, 59.4345168],
        [24.7447891, 59.4346041], [24.744567, 59.434597], [24.7445435, 59.4345914], [24.7445319, 59.4345822],
        [24.7445291, 59.434574], [24.7445352, 59.4345647], [24.7445476, 59.4345564], [24.7445513, 59.434533],
        [24.7446003, 59.4344983], [24.744612, 59.4343882]]
OUTLINE = [[24.7448025, 59.4345168], [24.7447891, 59.4346041], [24.744567, 59.434597], [24.7445435, 59.4345914],
           [24.7445319, 59.4345822], [24.7445291, 59.434574], [24.7445352, 59.4345647], [24.7445476, 59.4345564],
           [24.7445513, 59.434533], [24.7446003, 59.4344983], [24.744612, 59.4343882], [24.7446125, 59.4343666],
           [24.7445315, 59.4343656], [24.744537, 59.4342404], [24.7447458, 59.4342467], [24.7449073, 59.4342505],
           [24.7449046, 59.4343743], [24.7448136, 59.4343728], [24.7448122, 59.4343921], [24.7448086, 59.4344432],
           [24.7448025, 59.4345168]]

TOP = 24.0           # parapet of the block on the square
WING_TOP = 14.0      # the gallery wing behind
DOOR = 4.5           # height of the entrance recess
RECESS = 2.5


def draw(h):
    s = h.site(BEARING, *ORIGIN)
    P = h.part
    parts = [
        # the block on the square: above the entrance, and the ground floor either side of it
        P(FRONT, DOOR, TOP),
        P(s.ring([(0.4, -13.9), (5.0, -13.8), (5.1, -16.2), (16.5, -16.0), (16.4, -13.9), (21.6, -13.8),
                  (21.3, -6.5), (0.2, -6.5)]), 0, DOOR),
        P(s.box(0.0, 4.8, -6.5, 0.0), 0, DOOR),
        P(s.box(17.0, 21.15, -6.5, 0.0), 0, DOOR),
        P(s.box(4.8, 17.0, -6.5, -RECESS), 0, DOOR),
        # two round columns in the entrance
        P(s.circle(8.9, -0.6, 0.3, 12), 0, DOOR),
        P(s.circle(12.9, -0.6, 0.3, 12), 0, DOOR),
        # the canopies over the shop fronts either side
        P(s.box(-0.2, 5.6, 0.0, 1.2), 4.1, 4.35),
        P(s.box(16.3, 21.3, 0.0, 1.2), 4.1, 4.35),
        # stair or lift housing on the roof, east end
        P(s.box(16.5, 20.0, -9.0, -4.5), TOP, TOP + 2.5),
        # the gallery wing behind
        P(WING, 0, WING_TOP),
    ]
    g = ['###########',
         '#.#.#.#.#.#',
         '#.........#',
         '#..#####..#',
         '#.##...##.#',
         '#..#####..#',
         '#.##...##.#',
         '#..#####..#',
         '###########',
         '#..#...#..#',
         '#..#...#..#']
    return {'o': [OUTLINE], 'p': parts, 'v': 357, 'g': g}
