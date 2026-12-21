"""Queens Museum: the New York City Building, Flushing Meadows-Corona Park (Aymar Embury II, 1939, the city's pavilion
at the World's Fair and the UN General Assembly's hall 1946-50; renovated by Rafael Vinoly, 1994; enlarged into the
former ice rink by Grimshaw Architects with Ammann & Whitney, 2013).

From OpenStreetMap's outline (way 284856409, "Queens Museum", height 15.3), Esri satellite imagery of the roof, and
photographs on Wikimedia Commons: the east front with its colonnade facing the Unisphere ("Queens Museum of Art jeh.JPG",
"Queens Museum-1.jpg"), the north end ("Flushing Meadows Fair Grounds td (2018-05-26) 013") and the west side on the
Grand Central Parkway with Grimshaw's glass wall ("... 005", "Grand Central Pkwy td (2021-06-07) 14"). Published (the
building's Wikipedia article): the original block 360 by 120 ft (110 by 37 m), the hall 40 ft (12 m) inside, the
west glass wall about 200 ft wide and 27 ft (8.2 m) tall. Estimated from the photographs: the colonnade at 9.5 m with
the hall's louvred attic set back above it to 15.3 m (OpenStreetMap's height), the corner pavilions at 13.5 m, the
lettered band over the glass wall to 12.5 m, the low end bays at 6 m, the roof's two skylights 1 m proud.
`along` runs up the building's long axis to the north-northwest (bearing 338); `out` runs east-northeast, towards
the Unisphere; the outline is square to this frame, from along = -64 to 65 and out = -33 to 33.
"""
import math


def draw(h):
    s = h.site(338)
    part = h.part
    p = []

    def pavilion(a0, a1, side):
        """A corner pavilion from out 20 to 33 (side 1) or -20 to -33 (side -1), its outer face cut by a round planter."""
        c, r = (48.1 if a0 > 0 else -46.3), 4.8
        pts = [(a0, 20 * side), (a1, 20 * side), (a1, 33 * side)]
        pts += [(c + r * math.cos(math.radians(t)), side * (33 - 0.72 * r * math.sin(math.radians(t)))) for t in range(0, 181, 30)]
        return s.ring(pts + [(a0, 33 * side)])

    # The hall: the original block, its louvred attic the highest line of the building.
    p.append(part(s.box(-57, 58.5, -19, 20), 0, 15.3))
    # The east front: the colonnade facing the Unisphere, its glazed wall set back between the piers.
    p.append(part(s.box(-35.5, 36.8, 20, 27), 0, 9.5))
    # The west side on the parkway: Grimshaw's glass wall, with the lettered band above it.
    p.append(part(s.box(-35.5, 36.8, -27, -19), 0, 8.2))
    p.append(part(s.box(-32, 12, -20.5, -18.5), 8.2, 12.5))
    # The four corner pavilions.
    for a0, a1 in ((36.8, 58.8), (-57.3, -35.5)):
        for side in (1, -1):
            p.append(part(pavilion(a0, a1, side), 0, 13.5))
    # The low bays at the two ends.
    p.append(part(s.box(58.5, 65.0, -26.4, 23.2), 0, 6.0))
    p.append(part(s.box(-64.0, -57, -25.5, 24.1), 0, 6.0))
    # The roof's skylights over the galleries in the former rink.
    p.append(part(s.box(-24, -9, -4, 7), 15.3, 16.3))
    p.append(part(s.box(-2, 5, -3, 6), 15.3, 16.1))
    # The ground the building covers, as OpenStreetMap outlines it (along, out).
    outline = [(58.8, 23.3), (59.0, 32.6), (53.3, 32.7), (51.4, 29.9), (48.1, 28.9), (45.4, 29.7), (43.3, 32.4),
               (37.0, 32.5), (36.9, 26.6), (-35.2, 27.3), (-35.2, 33.0), (-41.0, 33.1), (-42.8, 30.8), (-46.0, 29.7),
               (-48.8, 30.4), (-51.0, 33.0), (-57.0, 33.1), (-57.1, 24.1), (-63.4, 24.1), (-64.0, -25.5), (-57.5, -25.6),
               (-57.6, -32.5), (-51.9, -32.5), (-49.9, -30.3), (-47.1, -29.3), (-43.7, -30.3), (-41.8, -32.6),
               (-35.7, -32.6), (-35.7, -26.8), (36.6, -27.5), (36.5, -32.8), (42.4, -32.9), (44.4, -30.7),
               (47.2, -29.8), (50.5, -30.8), (52.4, -33.0), (58.5, -33.1), (58.6, -26.4), (64.6, -26.4), (65.1, 23.2)]
    # Its mark: the east front, the attic over the colonnade between the corner pavilions.
    mark = ['..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the Unisphere: the camera looks west-southwest at the colonnade.
    return {'o': [s.ring(outline)], 'p': p, 'v': 248, 'g': mark}
