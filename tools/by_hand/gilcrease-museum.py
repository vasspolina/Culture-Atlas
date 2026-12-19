"""Gilcrease Museum, the new building, 1400 N Gilcrease Museum Road, Tulsa, Oklahoma (SmithGroup, design architects
and engineers, with 1 Architecture of Tulsa; built by Flintco, construction from 2023 after the old museum was
demolished in 2022; ribbon-cutting for the finished building on 22 November 2024; opening to the public set for
spring 2027).

The building stands on the old museum's hillside, the ground falling away to the west. Seen from the east approach
it is a large box clad in green-patinated copper, set on a ground storey of banded sandstone, with a long bar clad in
red copper sliding out under the box's south-east corner as a canopy over the entrance. North and west of the box
lower roofs step down the hill as roof terraces; the low north wing carries a zigzag planted roof.

Sources: OpenStreetMap way 395867756 "Gilcrease Museum" (redrawn 11 December 2026 as the new building, changeset
"New Gilcrease Museum building", no heights); the Esri World Imagery aerial, which shows the finished building and
matches that way to about 1 m. The parts are traced from the aerial, not from the way: the way's east edge runs
through the middle of the box's roof. Photographs seen: Tulsa Flyer, 25 March 2026, the east front (stone storey, the
green box over all of it, the red bar at the south end over the glass entrance), and two Tulsa Flyer photographs of
June 2026 from the south and south-east (the red bar running along the south face under the box and cantilevering
past it to the east, its face flush with the box or just proud of it); SmithGroup's 2021 renderings (east approach; aerial from the north-west showing the terraces
stepping down the hill). Published: three storeys above the entrance, about 91,000 to 95,000 sq ft. Estimated: every
height. Scaled from the March 2026 photograph against the box's length on the aerial (about 42 m), the stone storey is
about 6 m, the box about 10 m (to about 16 m above the entrance plaza), the red bar from about 4.7 m to 10.8 m and about 15 m
wide. The aerial shows the bar's cantilever as about 12 m wide, set back from the box's south face; the photographs
show its south face in line with the box's, so it is drawn 15 m wide and 0.3 m proud of the box. The
terrace levels come from the aerial's shadows. Heights are above the east entrance plaza; the lower floors that open
on the downhill west side are not drawn below it. The small rooftop penthouse is from the aerial; its height is a
guess and it does not show in the ground photographs.

Frame: h.site(0) at the pin: `along` runs north, `out` runs east, in metres. The pin falls on the north wing's
east end, inside the building.
"""


def draw(h):
    s = h.site(0)
    part = h.part

    def box(n0, n1, e0, e1, base, top):
        return part(s.box(n0, n1, e0, e1), base, top)

    p = [
        box(-5.2, 20.5, -57.3, -9.7, 0, 5.5),       # low north wing with the zigzag planted roof
        box(-5.2, 20.5, -9.7, 1.8, 0, 6.5),         # screened service yard at the north wing's east end
        box(-14.3, -5.2, -49.4, -9.7, 0, 6.5),      # link between the north wing and the box
        box(-19.1, -14.3, -49.4, -7.0, 0, 7.5),     # roof terrace along the box's north side
        box(-55.8, -14.3, -49.4, -37.4, 0, 7.5),    # roof terrace along the box's west side
        box(-55.8, -3.4, -58.5, -49.4, 0, 4.0),     # lower terrace stepping down the hill to the west
        box(-61.5, -55.8, -46.0, -37.4, 0, 4.0),    # low south-west corner
        box(-60.3, -20.1, -36.4, -4.0, 0, 6.0),     # sandstone ground storey under the box
        box(-61.5, -19.1, -37.4, -0.6, 6.0, 16.0),  # the green copper box, overhanging the stone storey
        box(-34.2, -25.1, -13.9, -6.1, 16.0, 17.5), # rooftop penthouse
        box(-61.8, -46.8, -27.7, 6.6, 4.7, 10.8),   # the red copper bar, along the south face and cantilevered east
    ]
    outline = s.ring([(20.5, -57.3), (20.5, 1.8), (-5.2, 1.8), (-5.2, -7.0), (-19.1, -7.0), (-19.1, -0.6),
                      (-46.8, -0.6), (-46.8, 6.6), (-61.8, 6.6), (-61.8, -0.6), (-61.5, -0.6), (-61.5, -46.0),
                      (-55.8, -46.0), (-55.8, -58.5), (-3.4, -58.5), (-3.4, -57.3)])
    # Its mark: the copper box on its stone storey, the red bar sliding out under it to the right.
    mark = ['#########..',
            '#########..',
            '#########..',
            '###########',
            '###########',
            '.##########',
            '.######....',
            '.######....',
            '.######....']
    # From the south-east, looking north-west at the entrance front and the south face with the red bar.
    return {'o': [outline], 'p': p, 'v': 315, 'g': mark}
