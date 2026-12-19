"""Sakıp Sabancı Museum, Emirgan: the Atlı Köşk (Edoardo De Nari, 1925-27) and the gallery wing beside it (2002, galleries
enlarged 2005).

Sources: the museum's own history page (De Nari, 1925-27; modern gallery added for the 2002 opening, enlarged 2005);
Wikimedia Commons photographs ("SSM Atli Kosk.jpg", "Istanbul Sakip Sabanci Museum Exterior in 2014 8825/8826/8836",
"Atlı Köşk - panoramio.jpg", "Turkey (68738429).jpeg", "Sakıp Sabancı müzesi ek bina.JPG", "Sabanci museum panaroma.jpg")
and Esri aerial imagery. OpenStreetMap maps the mansion (way 1054741529, tourism=museum, under the pin) and the wing north
of it (way 1283019731, tagged as MSA's restaurant); both outlines are used as mapped. No heights are published: all are
estimated from the photographs, taking the ground as the level of the forecourt and the terrace before the house.
The mansion: a white block about 21 m square, two tall storeys over a low plinth, a cornice and parapet near 11 m, a
low hipped tile roof behind the parapet (seen from the air), a raised attic over the two-storey glazed bay of the
garden front. That front looks east over a terrace and lawn to the Bosphorus; the mapped outline also shows a bay on
the west side and one on the south. The wing: about 26 by 28 m, one storey (about 4.5 m) above the forecourt, its roof
of skylight panels on the east half and long roof lights on the west, with a glass-roofed link to the mansion. The
wing's lower galleries step down the slope to the east (a dark glazed face two or three storeys high below the
terrace railings); they lie below the forecourt level and are not drawn.
`along` runs north-north-east (bearing 11.8) with the long side of the plan; `out` runs east-south-east, toward the
Bosphorus. The origin is the pin, near the middle of the mansion.
"""


def draw(h):
    s = h.site(11.8, 41.10602, 29.05563)
    part = h.part
    p = []
    # The mansion as OpenStreetMap outlines it, in (along, out).
    house = [(10.7, -10.5), (3.6, -10.5), (3.7, -12.8), (-3.6, -12.8), (-3.6, -11.2), (-9.7, -11.2), (-9.7, 2.8),
             (-10.8, 2.8), (-10.8, 8.3), (-3.5, 8.2), (-3.5, 10.6), (12.1, 10.6), (12.1, 3.4), (10.7, 2.7)]
    # The raised terrace with its balustrade along the garden front, and the plinth under the house.
    p.append(part(s.box(-10.8, 16.2, 8.2, 15.0), 0, 1.0))
    # The house: plinth, two storeys and the entablature, to the top of the parapet.
    p.append(part(s.ring(house), 0, 11.2))
    # The glazed bay of the garden front, standing a little proud, and the attic raised over it.
    p.append(part(s.box(0.6, 8.0, 10.6, 11.8), 1.0, 11.2))
    p.append(part(s.box(0.2, 8.4, 8.4, 11.8), 11.2, 12.4))
    # The low hipped tile roof behind the parapet.
    p.append(part(s.box(-9.0, 11.4, -10.2, 9.9), 11.0, 13.0, 2.0, 'hipped'))
    # The glass-roofed link between the house and the gallery wing.
    p.append(part(s.box(12.1, 16.4, -2.0, 10.6), 0, 4.0))
    # The gallery wing as OpenStreetMap outlines it: one storey above the forecourt.
    wing = [(42.4, -13.4), (42.3, 14.9), (16.2, 14.8), (16.4, -13.5)]
    p.append(part(s.ring(wing), 0, 4.5))
    # Its roof: four skylight panels on the east half, two long roof lights on the west.
    for a0, a1 in ((19.0, 29.5), (30.5, 41.0)):
        for o0, o1 in ((2.0, 7.2), (7.8, 13.0)):
            p.append(part(s.box(a0, a1, o0, o1), 4.5, 5.2))
    p.append(part(s.box(17.5, 41.5, -11.5, -6.5), 4.5, 5.4))
    p.append(part(s.box(17.5, 41.5, -5.5, -0.8), 4.5, 5.4))
    # Its mark: the garden front, the attic over the glazed bay, the windows either side.
    mark = ['....###....',
            '###########',
            '.#########.',
            '.#.#...#.#.',
            '.#########.',
            '.#.#...#.#.',
            '.#########.',
            '###########']
    outline = [s.ring(house), s.box(12.1, 16.4, -2.0, 10.6), s.ring(wing), s.box(-10.8, 16.2, 8.2, 15.0)]
    # Seen from the lawn below the garden front: the camera looks west-north-west at the house, the wing to its right.
    return {'o': outline, 'p': p, 'v': 282, 'g': mark}
