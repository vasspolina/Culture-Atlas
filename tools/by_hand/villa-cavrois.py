"""Villa Cavrois, 60 avenue John-Fitzgerald-Kennedy, Croix (Robert Mallet-Stevens, built 1929 to 1932 for the
industrialist Paul Cavrois; restored by the State from 2008 and opened in 2015).

One long block of yellow brick with flat terrace roofs, about 60 m end to end, on a slope: on the garden side (south-
south-east) a garden storey under a terrace on pillars, then the ground and first floors; on the entrance side (north-
north-west) the ground floor stands at the forecourt. In the middle a taller block holds the hall-salon, and against
its east side rises the stair tower, a square shaft with a cylinder on its garden face, the highest point of the house.
The west half carries a pergola on its roof and, at its end, one second-floor room with its chimney; the east half
(the parents' wing) is level, with a balcony and the long terrace in front of it. The swimming pool (27 m) and the
water mirror lie in the garden and are not drawn.

Sources: the OpenStreetMap outline (way 85286611, "Villa Cavrois", cadastre), the mapped garden terrace (way 741295214)
and entrance canopy (way 741677508); Wikipedia (fr) and the Merimee notice IA59001908 for the 60 m length, the flat
terraces and the floors; photographs on Wikimedia Commons ("Croix villa cavrois vue SE.jpg", "Villa Cavrois facade
nord.jpg", "Villa Cavrois facade sud.JPG", "Villa Cavrois maquette arriere quart (Croix).png").

Published: the length (about 60 m; the cadastre outline gives 57.7 m) and the number of floors. No height is
published: all heights are estimated from the south photograph, scaled by the length, measured from the garden level:
wings 12.5 m, the hall-salon block 15.5 m, the cylinder 19.5 m, the tower shaft 21.5 m, the west end's low part 8 m,
the second-floor room 15 m and its chimney 16.5 m, the pergola at 14.4 m, the garden terrace 3 m (as mapped), the
entrance canopy at 6 m (the forecourt taken as 2.5 m above the garden). The plan is the mapped outline; the tower,
the cylinder (at the outline's curve), the pergola and the second-floor room are placed from the photographs.

`along` runs east-north-east (bearing 62), with the long garden front; `out` runs south-south-east, towards the
garden, so the entrance front is at out = -7 to -8 and the garden front at out = 6 to 9. The origin is the pin, which
stands inside the house; the hall-salon block is at along = 0.5 to 14.5.
"""

WING = 12.5
CENTRE = 15.5


def draw(h):
    s = h.site(62)
    part = h.part
    outline = s.ring([
        (-26.8, 6.0), (-13.2, 5.5), (-13.3, 6.5), (-12.9, 7.2), (-12.0, 7.4), (-11.5, 7.0), (-11.4, 5.6),
        (0.5, 5.6), (0.6, 8.6), (9.2, 8.5), (10.2, 8.7), (10.9, 8.9), (11.6, 8.7), (12.0, 8.3), (12.3, 7.6),
        (12.4, 7.2), (14.3, 7.1), (14.5, 6.3), (30.9, 6.1), (30.8, -4.7), (14.6, -4.5), (14.4, -6.9),
        (9.8, -7.1), (9.6, -8.0), (0.6, -8.2), (0.4, -6.9), (-26.6, -7.2)])
    p = []
    # The garden terrace on pillars in front of the east half and the hall (as mapped, 3 m).
    p.append(part(s.ring([
        (-10.8, 10.8), (36.8, 10.9), (36.9, 5.1), (30.9, 5.0), (30.9, 6.1), (14.5, 6.3), (14.3, 7.1),
        (12.4, 7.2), (12.0, 8.3), (11.1, 8.9), (10.2, 8.7), (9.2, 8.5), (0.6, 8.6), (0.5, 5.6), (-10.7, 5.6)]), 0, 3.0))
    # The whole house to the low west end's roof.
    p.append(part(outline, 0, 8.0))
    # The west wing above it, east of the low end, and the east wing.
    p.append(part(s.ring([(-20.0, 5.8), (-13.2, 5.5), (-11.4, 5.6), (0.5, 5.6), (0.5, -7.0), (-20.0, -7.1)]), 8.0, WING))
    p.append(part(s.box(14.5, 30.8, -4.6, 6.2), 8.0, WING))
    # The hall-salon block.
    p.append(part(s.ring([(0.5, 5.6), (0.6, 8.6), (9.2, 8.5), (12.4, 7.2), (14.3, 7.1), (14.5, 6.3), (14.6, -4.5),
                          (14.4, -6.9), (9.8, -7.1), (9.6, -8.0), (0.6, -8.2), (0.4, -6.9)]), 8.0, CENTRE))
    # The stair tower: the square shaft and the cylinder on its garden face.
    p.append(part(s.box(11.0, 14.5, -3.5, 1.0), CENTRE, 21.5))
    p.append(part(s.circle(10.8, 6.6, 2.2, 24), 0, 19.5))
    # The second-floor room at the west end, its chimney, and the pergola over the west wing's roof terrace.
    p.append(part(s.box(-20.0, -13.5, -7.1, 1.5), WING, 15.0))
    p.append(part(s.box(-20.0, -17.8, -7.1, -4.9), 15.0, 16.5))
    p.append(part(s.box(-13.5, 0.0, -5.5, 4.5), 14.0, 14.4))
    # The entrance canopy on two columns over the forecourt door.
    p.append(part(s.ring([(0.8, -13.1), (9.7, -13.3), (9.6, -8.0), (0.6, -8.2)]), 6.0, 6.4))
    p.append(part(s.circle(1.5, -12.5, 0.25, 8), 2.5, 6.0))
    p.append(part(s.circle(8.9, -12.5, 0.25, 8), 2.5, 6.0))
    return {
        'o': [outline],
        'p': p,
        'v': 332,
        'g': [
            '.......#...',
            '.......#...',
            '......###..',
            '......###..',
            '....#####..',
            '#.######...',
            '###########',
            '###########',
            '###########',
            '###########',
        ],
    }
