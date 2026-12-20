"""Le Consortium, 37 rue de Longvic, Dijon: the former L'Heritier-Guyot liqueur factory (built 1943, white rendered,
in a late modernist manner), taken over by the art centre in 1991, renovated and extended by Shigeru Ban with Jean de
Gastines, reopened June 2011 (about 4,000 m2, of which about 2,000 m2 galleries).

The factory was an L; Ban's extension closed it into a rectangle round an inner court. The factory wings are the long
south-east wing (three storeys with ribbon windows, a half-round bay pushing into the court) and the shorter north-east
wing, with a tall stair tower glazed full height where the two meet. Ban's part is the north-west wing (galleries
under roof lights, a glass wall to the court with the double-height reception hall behind it) and the block at the
south-west end, linked to the old south-east wing by a lower block on the court's short side.

Sources: OpenStreetMap's building multipolygon (relation 4135718, cadastre outline, outer way 126025354 and the court
as its inner way 126026337), which fits the aerial imagery to a metre or two and is used as it is for the outline
and every wing's edge; Esri World Imagery at zoom 19 for the divisions between the roofs (the parapet lines, the roof
lights, the glazed strip along the court on the north-west side); photographs of the court by Vincent Arbelet on
shigerubanarchitects.com (court from the south-west end, the stair tower, the hall from inside) and a Flickr view of
the court (claudiusbinoche, June 2024).

Published: the floor area and the dates. Estimated from the photographs: the factory wings at 12.5 m (a tall ground
floor and two storeys over it, parapet), the north-east wing at 11 m (it reads a little lower than the long wing
behind the tower), the stair tower at 16.5 m (about a storey and a half above the parapet), Ban's wing at the
factory's height with the glazed strip over the hall 1 m above, the link on the court's south-west side at 10 m (a
lower, darker roof in the aerial view; not seen in any photograph). OpenStreetMap gives three levels.

`along` runs north-north-east (bearing 32), with the long south-east wing; `out` runs south-east, square to it, so
the north-west wing is at out = -23 to -3, the court at out = -3 to 11 and the south-east wing at out = 9 to 22.5.
The rue de Longvic passes the south-west end (along about -40); the pin (along 0, out 0) stands in the court.
"""

PARAPET = 12.5      # the factory's long wing and Ban's galleries
NE_WING = 11.0
TOWER = 16.5
LINK = 10.0


def draw(h):
    s = h.site(32, 47.313423, 5.046152)
    part = h.part
    outline = s.ring([
        (34.4, -1.4), (34.6, -18.2), (22.4, -19.4), (15.5, -20.2), (10.0, -20.8), (0.3, -21.8), (-5.3, -22.4),
        (-5.5, -20.8), (-10.3, -21.6), (-17.5, -23.0), (-18.1, -10.6), (-18.4, -5.0), (-19.2, 11.7), (-37.2, 11.7),
        (-37.6, 22.5), (36.8, 22.2), (37.4, -1.2)])
    p = []
    # The factory's long south-east wing, its court face stepping in by the stair tower.
    p.append(part(s.ring([(-37.2, 11.7), (-8.3, 11.7), (-6.5, 11.6), (1.0, 10.7), (11.5, 11.0), (11.5, 8.5),
                          (25.3, 8.6), (25.3, 22.3), (-37.6, 22.5)]), 0, PARAPET))
    # The half-round bay into the court.
    p.append(part(s.arc(-2.7, 11.0, 0.0, 4.1, 180, 360, 12), 0, PARAPET))
    # The factory's north-east wing, across the court's far end.
    p.append(part(s.ring([(25.3, -1.5), (34.4, -1.4), (37.4, -1.2), (36.8, 22.2), (25.3, 22.3)]), 0, NE_WING))
    # The stair tower, glazed full height, where the two factory wings meet.
    p.append(part(s.box(20.0, 25.2, 4.5, 8.6), 0, TOWER))
    # Ban's north-west wing and south-west block: galleries under roof lights.
    p.append(part(s.ring([
        (34.4, -1.4), (34.6, -18.2), (22.4, -19.4), (15.5, -20.2), (10.0, -20.8), (0.3, -21.8), (-5.3, -22.4),
        (-5.5, -20.8), (-10.3, -21.6), (-17.5, -23.0), (-18.1, -10.6), (-18.4, -5.0), (-7.9, -2.9), (25.5, -1.5)]),
        0, PARAPET))
    # The glazed strip over the double-height hall behind the glass wall on the court.
    p.append(part(s.ring([(-7.9, -6.8), (30.0, -5.0), (30.0, -1.6), (25.5, -1.5), (-7.9, -2.9)]),
                  PARAPET, PARAPET + 1.0))
    # Roof lights over the galleries (as seen from above).
    for a, o in ((27.0, -14.0), (22.0, -9.5), (14.0, -13.5), (8.0, -15.5), (5.0, -10.5), (-2.0, -12.0),
                 (-1.0, -17.0), (12.0, -18.0)):
        p.append(part(s.box(a - 1.6, a + 1.6, o - 1.2, o + 1.2), PARAPET, PARAPET + 0.6))
    # The lower link on the court's south-west side.
    p.append(part(s.ring([(-19.2, 11.7), (-18.4, -5.0), (-7.9, -2.9), (-8.3, 11.7)]), 0, LINK))
    return {
        'o': [outline],
        'p': p,
        'v': 32,
        'g': [
            '..##.......',
            '..##.......',
            '..##.......',
            '..##.......',
            '########.##',
            '#.##.#.##.#',
            '#.##......#',
            '###########',
            '#.##.#.##.#',
            '#.##......#',
            '###########',
        ],
    }
