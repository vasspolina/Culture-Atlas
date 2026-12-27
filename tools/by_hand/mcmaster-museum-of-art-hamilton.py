"""McMaster Museum of Art, the Alvin A. Lee Building, McMaster University, Hamilton, Ontario (opened 1994 on the site of an
earlier part of Mills Memorial Library, to which it is attached: the museum's own site). Three storeys of pale stone facing
west: a plain bay, a slightly taller stair bay with three tall strips of glass, a lower middle over the porch, and a
larger plain block to the south.

Sources: OpenStreetMap way 183246593 (outline, with the steps of the west front); Natural Resources Canada's open lidar
(HRDEM, Hamilton Niagara flight of May 2021, 1 m); the Esri aerial (the roof levels); Flickr photographs of the west front,
straight on and from the south-west.

Measured (lidar): every roof level. Estimated from the photographs: the porch canopy and its height. Heights are counted
from the path in front, which lies about a metre above the ground behind. Mills Memorial Library, the taller block to the
east (18 m), is another building and is not drawn.

Frame: h.site(91) at the point below: `along` runs east, away from the front, `out` runs south, in metres.
"""

LAT, LON = 43.2627, -79.918


def draw(h):
    s = h.site(91, LAT, LON)
    part = h.part
    p = [
        part(s.box(-24.8, 3.3, -11.9, 2), 0, 10.7),          # north bay and the rooms behind it
        part(s.box(-25.8, -19, -3.3, 3), 0, 11.2),           # stair bay with the three strips of glass
        part(s.box(-24.4, -13, 3, 11.4), 0, 10.7),           # middle, over the porch
        part(s.box(-19, -11, -4.8, 11.4), 10.7, 11.9),       # raised roof behind the stair bay
        part(s.box(-13, 3.7, 2, 11.4), 0, 13.2),             # plant room on the roof
        part(s.box(-23.6, 4.4, 11.4, 21.2), 0, 11.8),        # south block
        part(s.box(1.4, 4.2, 21.2, 27.4), 0, 11.8),          # its narrow arm along the library
        part(s.box(-27.6, -24.4, 3, 12.5), 3.6, 4.2),        # porch canopy
        part(s.box(-27.2, -26.6, 3.4, 4), 0, 3.6),           # its posts
        part(s.box(-27.2, -26.6, 11.4, 12), 0, 3.6),
    ]
    o = [s.ring([(-24.8, -11.9), (3.3, -11.9), (4.4, 21.2), (4.2, 27.4), (1.4, 27.4), (1.4, 21.2), (-23.6, 21.2),
                 (-23.6, 12.5), (-27.6, 12.5), (-27.6, 3), (-25.8, 3), (-25.8, -3.3), (-24.8, -3.3)])]
    # Its mark: the west front: the stair bay's three strips of glass, the porch, the plain south block.
    mark = ['####...####',
            '###########',
            '#.#.##.#.##',
            '#.#.#######',
            '#.#.##.#.##',
            '#.#.#######',
            '#.#.#..####',
            '#####..####']
    # From the west, a little to the south, as the photographs are taken.
    return {'o': o, 'p': p, 'v': 75, 'g': mark}
