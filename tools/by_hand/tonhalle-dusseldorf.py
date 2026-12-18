"""Tonhalle Dusseldorf, Ehrenhof 1 (Wilhelm Kreis, 1925-26, built as the Rheinhalle and planetarium for the GeSoLei
exhibition; turned into a concert hall by Hentrich, Petschnigg & Partner, 1975-78; renovated by HPP in 2005).

The southern end of the Ehrenhof axis: a brick rotunda with 48 buttresses and tall pointed windows between them, under
a low copper dome with a star on top. The rotunda stands in a square two-storey brick base with a roof terrace. The
main entrance faces north up the Ehrenhof, through a low block with the stair ramp above it. Stone temple-like
pavilions close the two north corners, and small round brick turrets stand beside them. The west side faces the Rhine
and Joseph-Beuys-Ufer; the Oberkassel bridge ramp runs past the south side.

Sources: the German Wikipedia article (dome 38 m across in its infobox, 36 m for the round hall in its text; height
31 m; base about 85 m square; 48 buttresses; copper dome) and Wikimedia Commons photographs: the north front up the
Ehrenhof axis (Oederallee 02, 2016), the same from the NRW-Forum end of the court, the west side from the Oberkassel
bridge, and the rotunda across the Rhine. OpenStreetMap maps the base outline at 12.8 m and two circles, the drum 47.7 m
and the dome 38 m across; the outline is kept here, simplified with the buttress serrations dropped, and so is the drum. Published: the 31 m height,
the base size, the dome diameter. Estimated from the photographs, scaled by the drum's mapped width: the terrace at
12.5 m, the drum to 21.5 m, the dome's rise 9.5 m and its base 36 m across (the photograph across the Rhine, the least
foreshortened, puts it at about three quarters of the drum's width, so the text's 36 m is used rather than 38), the
pavilions at 13.5 m, the turrets at 14 m, the entrance block at 7 m.

`along` runs north (bearing 0), `out` runs east; the record's pin is the origin and sits on the building, 3 m north of
the rotunda's centre. The base runs from along = -41 (south) to 33 (north front), out = -38 to 38.
"""


def draw(h):
    s = h.site(0)
    part = h.part
    p = []

    # The base outline from OpenStreetMap, as (east, north) metres from the pin, simplified.
    south_to_ne = [(-37.7, -40.1), (-22.3, -40.7), (-22.4, -38.9), (-6.0, -38.9), (-6.1, -40.7), (7.2, -40.9),
                   (7.2, -38.9), (23.6, -38.7), (23.6, -40.6), (26.1, -40.6), (26.1, -38.0), (24.3, -38.0),
                   (24.3, -34.8), (38.0, -34.8), (38.0, 23.9), (42.5, 24.3), (42.4, 33.3), (29.4, 33.3),
                   (29.4, 31.8), (26.5, 31.8), (25.4, 33.3), (12.1, 34.6), (12.2, 35.6), (3.9, 37.0)]
    entrance = [(4.5, 41.0), (-3.8, 40.5)]
    nw_to_south = [(-3.2, 36.6), (-11.3, 34.5), (-24.5, 33.0), (-25.2, 31.6), (-28.6, 31.4), (-28.7, 33.0),
                   (-41.6, 33.1), (-41.6, 24.0), (-37.5, 23.9)]

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    outline = [ring(south_to_ne + entrance + nw_to_south)]

    def box(e0, e1, n0, n1, base, top, roof=0, shape=''):
        p.append(part(s.box(n0, n1, e0, e1), base, top, roof, shape))

    # The square base, two storeys of brick piers to the roof terrace.
    p.append(part(ring(south_to_ne + nw_to_south), 0, 12.5))
    # The entrance block on the Ehrenhof axis, lower, with the stair ramp up to the terrace behind it.
    box(-3.8, 4.4, 34.5, 40.8, 0, 7.0)
    # The stone pavilions at the two north corners, a little above the terrace.
    box(-41.6, -28.7, 24.0, 33.1, 0, 13.5)
    box(29.4, 42.4, 24.2, 33.3, 0, 13.5)
    # The small round turrets beside them on the north front.
    for e in (-26.8, 27.6):
        p.append(part(s.circle(30.0, e, 2.3, 16), 0, 14.0))

    # The rotunda: the buttressed brick drum (47.7 m across, as mapped), the copper dome and the star.
    ca, co = -2.9, 0.4
    p.append(part(s.circle(ca, co, 23.9, 48), 0, 21.5))
    p.append(part(s.circle(ca, co, 18.0, 48), 21.5, 31.0, 9.5, 'dome'))
    p.append(part(s.circle(ca, co, 0.5, 8), 30.5, 32.5))

    # Its mark: the copper dome on the windowed drum, standing in the square base.
    mark = ['.....#.....',
            '...#####...',
            '..#######..',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the Ehrenhof, as in the photographs: the camera looks south down the axis at the entrance front.
    return {'o': outline, 'p': p, 'v': 180, 'g': mark}
