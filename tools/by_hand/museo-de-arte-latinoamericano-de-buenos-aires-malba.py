"""MALBA, Museo de Arte Latinoamericano de Buenos Aires, Av. Figueroa Alcorta 3415 (AFT Arquitectos: Gaston Atelman,
Martin Fourcade, Alfredo Tapia; competition 1997, opened September 2001).

Sources: OpenStreetMap's footprint (way 23621021, named MALBA, 3 levels, flat roof), which an Esri aerial image fits;
Wikimedia Commons photographs "Malba - Milla Museos.jpg" (the front and the plaza side from the steps),
"Fachada MALBA.jpg" (the front from across Figueroa Alcorta), "MALBA facade.JPG", "Fachada del Museo de Arte
Latinoamericano de Buenos Aires (MALBA).jpg" and "Torres Le Parc vistas desde la sala de comidas del Malba.JPG" (the cafe's
glass box on the corner by Plaza Peru); and Spanish Wikipedia (limestone volumes, a glass wall over the escalator atrium
on the east). The lot is a wedge: the front on Figueroa Alcorta, the east wall on San Martin de Tours, the long west
wall leaning in along Plaza Peru, so the building narrows to the north.

What it is drawn as: a tall limestone bar along the plaza side, about 20 m, with a horizontal slot cut into its front at
about 10 m; the lower stone block across the front, about 15.5 m, carried over the recessed entrance at about 6.5 m;
the cafe's glass box at the foot of the bar; and between the bar and the east wall the glazed atrium, a wedge that
narrows to the north, its roof leaning down to the east wall. No height is published: all are estimates from the
photographs, scaled by the front's width in the footprint (about 38 m). The underground extension under Plaza Peru
(Frida Escobedo, announced 2026) is not drawn: it is below ground and not built.

`along` runs north-north-east (bearing 25) up the east wall from the south corner on Figueroa Alcorta; `out` runs square
to it, negative towards the plaza. The front is at along = 0, from out = 0 to out = -31.
"""


def draw(h):
    s = h.site(25, -34.5772437, -58.4033779)
    part = h.part
    p = []
    # The plaza bar's inner line runs parallel to the west wall (D to E) through the north notch at G.
    D, E, F, G, H = (11.0, -39.6), (67.7, -23.5), (63.4, -8.4), (58.4, -10.2), (58.4, -2.2)
    def inner(a):
        return G[1] + (a - G[0]) / 0.962 * 0.273
    bar = [(4.0, inner(4.0)), (4.0, -32.0), (8.4, -32.8), D, E, F, G]
    # The bar: stone below the slot, the slot (its front cut back on the plaza half), stone above to the top.
    p.append(part(s.ring(bar), 0, 10.0))
    p.append(part(s.ring([(4.0, inner(4.0)), (4.0, -29.0), (9.0, -29.0), (9.0, -34.4), D, E, F, G]), 10.0, 11.5))
    p.append(part(s.ring(bar), 11.5, 20.0))
    # The front block: a solid stretch on the east corner down to the ground, the lobby recessed 6 m under the rest,
    # and the stone mass above.
    p.append(part(s.box(0, 17, -9.0, 0), 0, 6.5))
    p.append(part(s.box(6, 17, -26.0, -9.0), 0, 6.5))
    p.append(part(s.box(0, 17, -26.0, 0), 6.5, 15.5))
    # The cafe's glass box at the foot of the bar, on the plaza corner.
    p.append(part(s.box(0, 4.5, -31.0, -25.0), 0, 7.5))
    # The atrium between the bar and the east wall, behind the front block: its glass roof leans down to the east wall.
    a0 = 17.0
    p.append(part(s.ring([(a0, -0.04 * a0), H, G, (a0, inner(a0))]), 0, 13.0))
    p.append(part(s.ring([(a0, -5.0), (58.4, -5.0), G, (a0, inner(a0))]), 13.0, 15.5))
    p.append(part(s.ring([(a0, -12.0), (58.4, -8.5), G, (a0, inner(a0))]), 15.5, 17.5))
    # A small stair and lift head on the bar behind the front block.
    p.append(part(s.box(13, 19, -31.0, -26.0), 20.0, 21.5))
    # The ground the building covers, as OpenStreetMap outlines it.
    o = s.ring([(0.0, 0.0), (-0.2, -31.2), (8.4, -32.8), D, E, F, G, (58.4, -2.2)])
    mark = ['#####......',
            '#####......',
            '..###......',
            '#####......',
            '###########',
            '###########',
            '###########',
            '#.##......#',
            '#.##......#',
            '###########']
    # From the steps on Figueroa Alcorta, a little to the plaza side, as in the photographs: the camera looks north-east.
    return {'o': [o], 'p': p, 'v': 40, 'g': mark}
