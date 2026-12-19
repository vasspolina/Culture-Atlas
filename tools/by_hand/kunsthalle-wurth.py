"""Kunsthalle Würth, Lange Straße 35, Schwäbisch Hall (Henning Larsen, competition 1997, opened 2001; the brewery's
Sudhaus of 1903 joined to it in 2004; extension by Henning Larsen, Munich, opened October 2026).

Sources: Wikipedia (de) and Baunetz Wissen for the plan: two almost windowless cubes clad in Crailsheim shell limestone,
an open entrance square cut between them that looks east over the Kocher to the old town, a glass front set back on the
river side that joins the cubes, and the lower floors set into the slope; photographs on Wikimedia Commons
("KunsthalleWürth-01" to "-07", "SHA Kunsthalle Wuerth.JPG", "Brauerei und Kunsthalle, Schwäbisch Hall (9336878124).jpg",
"SHA-Katherinenvorstadt.jpg"): the square between the cubes with its steel frame toward the river, the cubes from the
square, and the glass front from across the Kocher with the Sudhaus and its chimney behind. The extension comes from
Henning Larsen's renderings and axonometric (town council presentation of 7 Dec 2020; Würth press image, 2023) and the
Bollinger + Grohmann project text: two brick houses with clustered gable roofs west of the old museum, one beside it
north of the Sudhaus (reception, shop, café) and one at the south-west corner near the chimney. No photograph of the
finished extension was found, so its roofs follow the renderings.

Footprints: the two cubes, the square between them, the Sudhaus and its two low annexes and the chimney are
OpenStreetMap's outlines (the museum's three ways carry its Wikidata id). The extension takes the two outlines
OpenStreetMap still tags as under construction, which match the axonometric in place and size.

Heights are measured from one level, the Mauerstraße on the river side, so that the slope up to Lange Straße is kept:
the square lies about 6 m above it (estimated; a 25 m terrain model gives 4 to 5 m). All heights are estimates from the
photographs, none are published: cubes 10.5 m above the square (16.5 m in all), the steel frame about 7.5 m above the
square, the Sudhaus parapet about 21 m above its ground with a stair tower 4 m higher, the chimney about 45 m over
Mauerstraße, the new houses' ridges 13 to 14 m above their ground with eaves at 7 to 8 m.

Frames: `n` runs along the north new house's plaza side (bearing 65, the old museum's grid), `out` to its south-south-
east, so the house lies at out < 0; `s` runs along the south new house's north side (bearing 86.5).
"""


def draw(h):
    part = h.part
    P = 6.0                        # the entrance square over Mauerstraße
    # OpenStreetMap's outlines, [lon, lat].
    north_cube = [[9.7331281, 49.1111437], [9.7333293, 49.1112071], [9.7334544, 49.1110329], [9.7332544, 49.1109751]]
    south_cube = [[9.7333602, 49.1108137], [9.7333995, 49.1108246], [9.7333871, 49.1108458], [9.7335368, 49.1109135],
                  [9.7336328, 49.110772], [9.7334828, 49.1107283], [9.7335124, 49.1106879], [9.733464, 49.1106727],
                  [9.7334344, 49.1107131]]
    square = [[9.7333602, 49.1108137], [9.7333464, 49.1108347], [9.7332955, 49.1109123], [9.7332574, 49.1109705],
              [9.7332544, 49.1109751], [9.7334544, 49.1110329], [9.7334963, 49.1109721], [9.7335368, 49.1109135],
              [9.7333871, 49.1108458], [9.7333995, 49.1108246]]
    sudhaus = [[9.7329165, 49.1107593], [9.7331795, 49.1108361], [9.7332417, 49.1107448], [9.7330721, 49.1106953],
               [9.7329786, 49.110668]]
    annex_w = [[9.7329114, 49.1106484], [9.7329786, 49.110668], [9.7330721, 49.1106953], [9.7331254, 49.1106172],
               [9.7329646, 49.1105703]]
    annex_e = [[9.7330721, 49.1106953], [9.7332417, 49.1107448], [9.7332949, 49.1106667], [9.7331254, 49.1106172]]

    def closed(r):
        return r + [r[0]]

    p = []
    # The two limestone cubes: the lower galleries in the slope and the cube above the square, one block each.
    p.append(part(closed(north_cube), 0, P + 10.5))
    p.append(part(closed(south_cube), 0, P + 10.5))
    # Between them the galleries under the square, and the steel frame along its river edge, set back.
    p.append(part(closed(square), 0, P))
    g = h.site(155.0, 49.1110329, 9.7334544)          # down the frame's line, from the north cube's river corner
    p.append(part(g.box(1.0, 14.5, 0.5, 1.1), P, P + 7.5))
    # The Sudhaus of 1903: the crenellated brick block, its stair tower, the low annexes and the chimney at its corner.
    p.append(part(closed(sudhaus), 0, P + 21.0))
    t = h.site(0, 49.1107500, 9.7331000)
    p.append(part(t.box(-3, 3, -3, 3), P + 21.0, P + 25.0))
    p.append(part(closed(annex_w), 0, P + 7.0))
    p.append(part(closed(annex_e), 0, P + 7.0))
    c = h.site(0, 49.1106776, 9.7329179)
    p.append(part(c.circle(0, 0, 1.7, 16), 0, P + 10.0))
    p.append(part(c.circle(0, 0, 1.3, 16), P + 10.0, 45.0))
    # The north new house (reception, shop, café) on the square: a lower gabled wing at its west end and two tall
    # gables side by side, their ends to the square.
    n = h.site(65.0, 49.1108551, 9.7328333)
    p.append(part(n.box(0, 9.0, -19.0, 0), 0, P + 11.0, 5.0, 'gabled'))
    p.append(part(n.box(9.0, 18.75, -19.0, 0), 0, P + 14.0, 6.0, 'gabled'))
    p.append(part(n.box(18.75, 28.5, -19.0, 0), 0, P + 14.0, 6.0, 'gabled'))
    # The south new house by the chimney, higher up the slope: two gables to the square.
    s = h.site(86.5, 49.110544, 9.7326032)
    p.append(part(s.box(0, 9.8, -14.7, 0), 0, P + 2.0 + 13.0, 6.0, 'gabled'))
    p.append(part(s.box(9.8, 19.6, -14.7, 0), 0, P + 2.0 + 13.0, 6.0, 'gabled'))
    outline = [closed(r) for r in (north_cube, south_cube, square, sudhaus, annex_w, annex_e)]
    outline.append(n.box(0, 28.5, -19.0, 0))
    outline.append(s.box(0, 19.6, -14.7, 0))
    # Its mark: the two cubes from the river with the frame between them, the chimney behind.
    mark = ['.#.........',
            '.#.........',
            '.#.........',
            '.#.........',
            '####...####',
            '####...####',
            '####.#.####',
            '####.#.####',
            '###########',
            '###########']
    # From across the Kocher, as in the photographs: the camera looks west-south-west at the glass front and the cubes.
    return {'o': outline, 'p': p, 'v': 245, 'g': mark}
