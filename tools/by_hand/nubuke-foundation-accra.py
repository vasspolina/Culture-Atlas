"""Nubuke Foundation, 7 Lome Close, East Legon, Accra. The campus is a bungalow (offices, shop and lounge) in a garden,
and since 2020 Nubuke Extended, a raised gallery of off-shutter concrete by Baerbel Mueller and Juergen Strohmayer
(nav_s), with Orthner Orthner & Associates and Bollinger + Grohmann, built by the gate on Lome Close. The gallery is
the building the foundation is known for, and it alone is drawn. The bungalow, about 38 m north-east of the gallery's
middle, would stand between the camera and the gallery's famous side and is left out.

Sources: the architects' plans (site, ground, main and terrace plans and a section, with a 10 m scale bar) and Julien
Lanoo's photographs, as published by Dezeen (27 March 2020); OpenStreetMap: the node 'Nubuke Foundation' (2940229221,
the record's pin) stands in the bungalow (way 1333971169), and the gallery is mapped as way 1333971166, a cranked
outline about 8 m wide and 33 m long running south from the street; the Esri satellite view shows the same grey
cranked roof, with the big garden tree between it and the bungalow, as on the site plan.

The gallery, as the plans and photographs show it: a main box 7.6 m wide runs about 19 m from the street (where it
cantilevers over the boundary wall with a fully glazed end) south to a kink, on two wall piers and a column. Beyond the
kink it turns south-south-east into a narrower block: a strip with a curved east wall, open below over the entrance
stair, ending in the mezzanine room; beside it a strip at the main box's height; west of that the room of the roof
stair with the roof terrace on top and a narrow stair house above it; and a ground-floor gallery that runs out west
under a green roof. Published (plans and section): plan sizes (measured from the drawings at the scale bar), the
main floor at +3.3 m, the mezzanine at +1.8 m, the roof terrace at +6.5 m. Measured from the section at the same
scale: underside of the main box 3.0 m, its roof 7.3 m, the curved strip from 1.4 m to 6.5 m, the stair house top
9.2 m. Estimated: the ground-floor gallery roof (3.3 m, level with the main floor).

The drawings are laid on the map by fitting them to the mapped gallery outline (six corners, within 1 m, 3 m at the
curved east kink). `along` runs up the drawings (bearing 154.8, south-south-east, from the street into the site);
`out` runs to their right (west-south-west). Both are in metres from a point at the middle of the gallery; the helper
`at` takes pixel positions on the published drawings (34.8 px to the metre, y downward).
"""

PX = 34.8          # drawing pixels per metre (the 10 m scale bar)
X0, Y0 = 1130, 760  # the drawing pixel placed at the site's origin


def draw(h):
    s = h.site(154.8, 5.636183, -0.174902)
    part = h.part

    def ring(pts):
        return s.ring([(-(y - Y0) / PX, (x - X0) / PX) for x, y in pts])

    def wall(x0, y0, x1, y1, t=0.45):
        dx, dy = x1 - x0, y1 - y0
        n = (dx * dx + dy * dy) ** 0.5
        ox, oy = -dy / n * t * PX / 2, dx / n * t * PX / 2
        return ring([(x0 + ox, y0 + oy), (x1 + ox, y1 + oy), (x1 - ox, y1 - oy), (x0 - ox, y0 - oy)])

    curve_e = [(1015, 752), (1038, 700), (1055, 640), (1068, 580), (1070, 520)]   # the curved east wall
    curve_m = [(1200, 600), (1196, 640), (1186, 700), (1170, 752)]               # the curved inner wall
    p = []
    # The main box, from the glazed street end to the kink and on up the middle strip: raised, roof at 7.3 m.
    p.append(part(ring([(975, 1300), (752, 1160), (1015, 752)] + list(reversed(curve_m)) +
                       [(1200, 345), (1335, 345), (1335, 742), (1330, 742)]), 3.0, 7.3))
    # The curved strip and the mezzanine room at its end: open below over the entrance stair, roof at 6.5 m.
    p.append(part(ring(curve_e + [(1070, 232), (1335, 232), (1335, 345), (1200, 345)] +
                       curve_m[:-1] + [(1170, 752)]), 1.4, 6.5))
    # The room of the roof stair, west of the middle strip, with the roof terrace (+6.5 m) on top.
    p.append(part(ring([(1335, 340), (1460, 340), (1460, 745), (1335, 742)]), 3.0, 6.5))
    # The stair house on the roof terrace.
    p.append(part(ring([(1405, 338), (1462, 338), (1462, 517), (1405, 517)]), 6.5, 9.2))
    # The ground-floor gallery, running out west under its green roof.
    p.append(part(ring([(1195, 355), (1705, 355), (1705, 497), (1195, 497)]), 0.0, 3.3))
    # What the main box stands on: two wall piers, the column near the street and the wall along the kink.
    for w in [(915, 948, 858, 1033), (1105, 905, 1192, 962), (1045, 1142, 1028, 1170), (1225, 743, 1330, 745)]:
        p.append(part(wall(*w), 0.0, 3.0))

    gallery = ring([(975, 1300), (752, 1160)] + curve_e + [(1070, 232), (1335, 232), (1335, 340), (1460, 340),
                   (1460, 355), (1705, 355), (1705, 497), (1460, 497), (1460, 745), (1330, 742)])
    mark = ['.##........',
            '.##.#######',
            '#######...#',
            '#######...#',
            '#######...#',
            '###########',
            '#...#....#.',
            '#...#....#.']
    # Looking south-west from the garden by the gate at the long east side and the glazed end over the street.
    return {'o': [gallery], 'p': p, 'v': 235, 'g': mark}
