"""RAW Material Company, Zone B, Villa 2A, Dakar (art centre founded by Koyo Kouoh in 2008; at this address since the
mid-2010s, in a 1950s house of modernist inspiration that the centre renovated; architect of the house not published).

The record's pin is OpenStreetMap's "Raw Material Company" node (5525482226). Google Maps places the centre 5 m from
it (14.6975917, -17.4553459), and the centre's own location map puts it in Zone B, just east of Rue 10 and north of
the Point E town hall. That point lies on a plot on the north side of Rue AAB-43, a street lined with large trees.
The plot holds two flat roofs in the Esri satellite view: a pale one to the west, set back from the street, and a
grey one to the east, nearer the street, which is where the pin falls. OpenStreetMap traces both as one rough block
(way 696850300, about 22 by 12 m), so the outline here is drawn from the satellite view instead.

Sources: the Esri World Imagery view at zoom 19 (plan positions and sizes); one street photograph, credited to RAW
Material Company and used on Contemporary And's page for the centre: a raw concrete garden wall along the street
with a barred gate in its middle, a whitewashed tree in front, a two-storey cubic block to the right of the gate
whose ground floor stands in the line of the wall, and a white building with a lattice opening behind the wall to the
left. The centre's own site and Contemporary And's listing for the use (gallery of about 100 m2, resource centre,
studios). Published: the address and the gallery's area only. Estimated: every height and size. The wall is about
3.2 m and the cube about 6 m, scaled from the gate in the photograph; the western block is taken to be about the same
height, as it shows above the wall at the left. The plan is measured off the satellite view, so it is good to about
a metre. The rooftop restaurant the centre once described is not visible in either source and is not drawn.

`along` runs east-south-east along Rue AAB-43 (bearing 105); `out` runs south-south-west, toward the street. The pin
is at 0, 0, on the eastern block; the garden wall stands on the street line at out = 4.5.
"""


def draw(h):
    s = h.site(105)
    part = h.part
    p = []
    # The western block, the house's main body, set back from the street (pale roof in the satellite view), with its
    # lower front range reaching toward the garden.
    p.append(part(s.box(-20.0, -9.5, -15.0, -2.0), 0, 6.5))
    p.append(part(s.box(-15.3, -5.6, -2.0, 2.3), 0, 6.0))
    # The eastern block (grey roof): two storeys, the cube to the right of the gate in the photograph; its ground floor
    # comes forward to the line of the garden wall, under a thin cornice slab.
    p.append(part(s.ring([(-6.0, -4.5), (5.0, -4.8), (6.4, 2.4), (-5.6, 2.3)]), 0, 6.0))
    p.append(part(s.box(-1.0, 6.5, 2.3, 4.5), 0, 3.4))
    p.append(part(s.box(-1.2, 6.7, 2.1, 4.7), 3.2, 3.5))
    # The raw concrete garden wall on the street, with the gate in it (left of the cube).
    p.append(part(s.box(-21.0, -4.2, 4.2, 4.5), 0, 3.2))
    p.append(part(s.box(-4.2, -1.0, 4.3, 4.4), 2.6, 3.2))
    p.append(part(s.box(-21.0, -20.7, -2.0, 4.5), 0, 3.2))
    # Its mark: the street front, the white block with its lattice behind the wall at left, the gate, and the cube.
    mark = ['####...####',
            '#.#....####',
            '###########',
            '####...####',
            '####...##.#',
            '####...####']
    outline = s.ring([(-20.0, -15.0), (-9.5, -15.0), (-9.5, -4.5), (5.0, -4.8), (6.5, 4.5), (-21.0, 4.5),
                      (-21.0, -2.0), (-20.0, -2.0)])
    # Looking north-north-east from Rue AAB-43 at the garden wall and the cube.
    return {'o': [outline], 'p': p, 'v': 15, 'g': mark}
