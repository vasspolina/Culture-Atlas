"""21st Century Museum of Contemporary Art, Kanazawa, 1-2-1 Hirosaka (SANAA: Kazuyo Sejima and Ryue Nishizawa, 2004).

A one-storey glass drum, 112.5 m across, with a flat roof; the galleries are white boxes of different heights that stand
up through the roof. Sources: the museum's own architectural data (diameter 113 m, maximum height 14.9 m, corridor
ceiling 3.955 m), ArchEyes (diameter 112.5 m, galleries 4 to 12 m high), OpenStreetMap (way 197980653, the drum,
a near-perfect circle of radius 56.4 m; building:parts 878889743-759, the boxes' plans, without heights), the GSI
seamless aerial photograph, and Wikimedia Commons photographs: "金沢21世紀美術館001.jpg" (from the City Hall to the
west, looking east over the whole roof), "21st Century Museum of Contemporary Art, Kanazawa001.jpg" and "...002.jpg"
(from the lawns). The OpenStreetMap boxes sit about 2.7 m west of where the aerial photograph puts them (after its lean
is taken out), so they are moved east by that much. One mapped part (east of the north-east boxes) does not rise above
the roof in the aerial photograph and is left out. The four open courts and the pool court are not cut out of the roof.

Published: the diameter and the 14.9 m maximum, given to the two tallest boxes (north-east and south-east), which the
photographs show at one height. Estimated from the City Hall photograph, with a camera fitted to the drum: the drum's
roof at 4.4 m, and the other boxes, from 6 m (small service boxes) to 11.5 m (the skylit gallery north-west).
`along` runs a little south of east (bearing 97.3, the boxes' grid); `out` runs to its right, a little west of south;
the frame's origin is the centre of the circle.
"""


def draw(h):
    s = h.site(97.3, 36.560848, 136.658212)
    part = h.part
    p = []
    # The glass drum and its flat roof.
    drum = s.circle(0, 0, 56.25, 60)
    p.append(part(drum, 0, 4.4))
    # The boxes, from OpenStreetMap's plans (moved 2.7 m east), with heights from the photographs.
    boxes = [
        ([(9.7, -43.8), (9.9, -34.0), (25.7, -34.4), (25.4, -44.2)], 6.5),     # north, skylit
        ([(-5.3, -43.6), (4.6, -43.8), (4.8, -34.4), (-5.1, -34.2)], 6.5),     # north, plain roof
        ([(-33.6, -31.5), (-6.7, -31.5), (-6.7, -19.0), (-33.6, -19.0)], 11.5),  # north-west, skylit gallery
        ([(-50.0, -16.0), (-23.3, -16.3), (-22.9, 10.7), (-49.6, 11.0)], 6.3),   # west, the broad low flat box
        ([(12.3, -30.8), (25.2, -31.0), (25.4, -19.9), (12.5, -19.7)], 14.9),  # north-east, the tallest
        ([(21.9, -19.1), (34.5, -19.3), (34.6, -7.9), (22.0, -7.7)], 7.5),     # east, skylit
        ([(-17.8, -16.4), (-8.6, -16.5), (-8.5, -7.4), (-17.7, -7.3)], 7.5),   # middle, small skylit
        ([(-43.4, 19.8), (-31.5, 19.7), (-31.5, 31.9), (-43.3, 32.0)], 9.5),   # south-west, Turrell's room
        ([(-28.1, 14.1), (-10.1, 13.9), (-9.5, 45.2), (-28.4, 45.6)], 8.0),    # south, long flat box
        ([(-4.4, 14.0), (4.5, 13.9), (4.5, 19.5), (-4.3, 19.6)], 6.5),         # small box
        ([(6.1, 14.1), (26.3, 13.5), (26.9, 32.2), (6.7, 32.8)], 14.9),        # south-east, the other tallest
        ([(28.6, 13.8), (34.8, 13.7), (35.2, 31.9), (29.0, 32.0)], 11.0),      # beside it, narrow skylit
        ([(8.6, 34.9), (26.8, 34.5), (27.0, 44.1), (8.8, 44.5)], 7.0),         # south, skylit
        ([(-4.3, 38.4), (4.9, 38.0), (5.2, 44.1), (-4.0, 44.5)], 7.0),         # south, small skylit
        ([(-3.9, 47.3), (2.0, 47.1), (2.2, 52.5), (-3.7, 52.7)], 6.0),         # by the south entrance
    ]
    for pts, top in boxes:
        p.append(part(s.ring(pts), 4.4, top))
    # The round gallery in the middle, a drum of 15.7 m across.
    p.append(part(s.circle(8.9, 3.4, 7.87, 24), 4.4, 8.0))
    # Its mark on the map: the plan, a circle with the boxes standing in it.
    mark = ['...#####...',
            '.##.....##.',
            '.#.##.##.#.',
            '#..##.##..#',
            '#.........#',
            '#.##.#.##.#',
            '#.##...##.#',
            '#.........#',
            '.#.##.##.#.',
            '.##.....##.',
            '...#####...']
    # Seen as from the City Hall to the west: the camera looks a little south of east, over the roof.
    return {'o': [drum], 'p': p, 'v': 100, 'g': mark}
