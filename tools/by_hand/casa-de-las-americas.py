"""Casa de las Américas, Calle 3ra y G (Avenida de los Presidentes), Vedado, Havana.

An existing building bought in 1947 and remade in a late Art Deco manner, 1948 to 1953, by Ramón del Busto: a long finned
block with a telescopic clock tower over the corner facing the Malecón. The tower's three stepped stages, the clock
shaft and its glass lantern are taken from two photographs on Wikimedia Commons: the view from the Malecón
("Casa de las Americas building in Havana, Cuba LCCN2010638943.tif", Carol Highsmith, the tower face-on with the wing
running back to the right) and the view along Calle 3ra ("Havana - Casa de las Americas.jpg", 2017, the wing face-on
with the tower at its end). An aerial image (Esri World Imagery) shows the red roof of the main block, the tower's square
top at the north corner and a lower roof at the southwest end and along the back.

No heights are published. All are estimates scaled from the Malecón photograph, with people at the door and the tower's
first stage (7.3 m wide, the width of the projection OpenStreetMap maps at the north corner) as the yardstick: the
two-storey base about 8.5 m, the finned main block 17 m, the tower stages 20 m and 25 m, the clock shaft 29 m and the
lantern 31.5 m (the mast above it is left out). The lower southwest end (11 m) and rear (8.5 m) are read from the aerial
image and the end of the Malecón view. The outline is OpenStreetMap's (way 350478203), which fits both photographs.

`along` runs northeast with Calle 3ra, from the building's west corner (along 0) to the corner on Avenida G (along 33.5);
`out` runs southeast from the Calle 3ra front (out 0) to the back (out 26.8). The tower's projection stands forward of
that front, out -6.5 to 0, at along 24 to 31.
"""


def draw(h):
    s = h.site(50, 23.1440515, -82.3957518)
    part = h.part
    # The ground the building covers, as OpenStreetMap maps it (along, out of each corner).
    outline = [(0.0, 0.0), (23.9, 0.0), (23.9, -6.5), (31.2, -6.5), (31.2, 0.4), (33.5, 0.4), (33.5, 8.4), (28.0, 8.4),
               (28.0, 12.6), (31.5, 12.7), (31.5, 17.5), (27.7, 17.5), (27.7, 20.9), (21.7, 20.9), (21.7, 16.9),
               (13.1, 16.9), (13.1, 22.7), (10.4, 22.7), (10.4, 26.8), (0.0, 26.8)]
    ring = s.ring(outline)
    p = []
    # The two-storey base over the whole plot: the back and the stepped side on Avenida G stay at this height.
    p.append(part(ring, 0, 8.5))
    # The lower southwest end, with its slanted fin and the entrance canopy on Calle 3ra.
    p.append(part(s.box(0, 7, 0, 26.8), 8.5, 11.0))
    # The finned main block behind the Calle 3ra front, under the red roof.
    p.append(part(s.box(7, 28, 0, 16.9), 8.5, 17.0))
    # Its higher piece beside the tower on the Avenida G side.
    p.append(part(s.box(28, 33.5, 0.4, 8.4), 8.5, 16.0))
    # The telescopic tower: three stages narrowing upward, then the clock shaft and the glass lantern.
    p.append(part(s.box(24.4, 30.8, -6.0, 2.0), 0, 20.0))
    p.append(part(s.box(25.2, 30.0, -5.2, 1.0), 20.0, 25.0))
    p.append(part(s.box(26.3, 28.9, -4.0, -1.4), 25.0, 29.0))
    p.append(part(s.box(26.9, 28.3, -3.4, -2.0), 29.0, 31.5))
    # Its mark: the stepped clock tower beside the long block, as seen from the Malecón.
    mark = ['....#......',
            '...###.....',
            '...###.....',
            '..#####....',
            '..#####....',
            '.#######...',
            '.##########',
            '.##########',
            '.##########',
            '###########',
            '###########']
    # Seen from the Malecón, as in the photograph: the camera looks southeast at the tower's face.
    return {'o': [ring], 'p': p, 'v': 140, 'g': mark}
