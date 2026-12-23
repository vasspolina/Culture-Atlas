"""The Box, Tavistock Place, Plymouth: the former City Museum and Art Gallery and Central Library (Thornely and Rooke,
1907-10, Edwardian Baroque, Plymouth limestone, Grade II) joined in 2016-20 by Atkins into one museum and archive, with
a new glazed entrance hall on the site of a demolished post-war extension behind them and, above it, the "archive in
the sky": a concrete box clad in white, grey, black and mirrored steel panels, raised about 10 m above the ground on a
double row of columns and cantilevered 8 m east over the new square towards St Luke's Church, and 2 m to the south.
The old building is one long front on North Hill: a single tall storey over a basement behind a high parapet that
hides its slate roofs, with two-storey entrance and stair bays at the centres of the museum (south) and the library
(north) fronts. St Luke's Church across the square, also part of The Box, is its own OpenStreetMap building and is not
drawn here.

Sources: OpenStreetMap way 724040644 "Plymouth Library And Museum" (wikidata Q26666015, listing 1386293), whose
outline is used as it is; the Esri World Imagery aerial, which shows the box's flat panelled roof as a rectangle of
about 55 by 17 m over the south-east half of the site, set at a slight angle to the North Hill front, and the long
front range with its inner light wells; the listing text (single storey over basement, two-storey entrance bays,
parapet, roof lights); Building magazine and ICON (box about 10 m above the street, 8 m and 2 m cantilevers, stair
cores at its north and south ends); e-architect (box about 900 square metres). Photographs seen: e-architect's set of
February 2020, chiefly the east front from the square (box over the glazed hall) and the view from the south with
the cantilever. Published: the box's lift (10 m), its cantilevers and area. Estimated from the photographs: the box's
own height (10 m, about that of the glazing below it, so a top of 20.5 m), the old front's parapet (12.5 m), the
entrance bays (15.5 m), the rear ranges (10 m), the lanterns.

Frame: h.site(28) at the pin: `along` runs north-north-east along the North Hill front (bearing 28), `out` runs
east-south-east from it, towards the square, in metres. The pin lies inside the outline, under the box.
"""

# OpenStreetMap way 724040644 as (along, out), in its order.
V = [(68.9, 8.3), (19.0, 14.5), (19.4, 18.0), (-19.2, 22.7), (-19.5, 21.1), (-19.7, 18.6), (-27.5, 19.4),
     (-31.0, -3.0), (-33.5, -13.3), (-33.0, -18.1), (0.0, -20.4), (11.5, -19.9), (21.2, -19.4), (42.9, -18.5),
     (70.4, -17.3)]


def draw(h):
    s = h.site(28)
    part, box, ring = h.part, s.box, s.ring
    p = []

    # The Edwardian front on North Hill, one tall storey behind its parapet: museum to the south, library to the north.
    p.append(part(ring([(-33.0, -18.1), (0.0, -20.4), (21.2, -19.4), (42.9, -18.5), (70.4, -17.3),
                        (70.2, -7.0), (-32.0, -7.0), (-33.5, -13.3)]), 0, 12.5))
    # Its two-storey entrance and stair bays at the centres of the two fronts, and the end pavilions.
    for a in (-12.0, 46.0):
        p.append(part(box(a - 5.0, a + 5.0, -20.6, -9.0), 0, 15.5))
    for a0, a1 in ((-33.0, -28.0), (64.5, 70.3)):
        p.append(part(box(a0, a1, -18.2, -8.0), 0, 14.0))
    # Roof lights over the museum's top-lit first-floor galleries and the library hall, behind the parapet.
    for a0, a1 in ((-27.0, -18.0), (-6.0, 4.0), (24.0, 40.0), (52.0, 63.0)):
        p.append(part(box(a0, a1, -16.0, -10.0), 12.5, 14.3, 1.8, 'hipped'))

    # The rear ranges of the library and museum, and the 1950s parts kept, north of the new hall.
    p.append(part(ring([(70.2, -7.0), (68.9, 8.3), (19.0, 14.5), (19.4, 18.0), (17.0, 18.3), (17.0, -7.0)]), 0, 10.0))
    # The old museum's double-height top-lit hall.
    p.append(part(box(-24.0, -6.0, -7.0, 4.0), 0, 13.0))
    p.append(part(box(-22.0, -8.0, -5.5, 2.5), 13.0, 15.0, 2.0, 'round'))
    # Low rear parts west of the new hall.
    p.append(part(ring([(-32.0, -7.0), (17.0, -7.0), (17.0, 6.0), (-29.0, 7.5), (-31.0, -3.0)]), 0, 9.0))

    # The new glazed entrance hall under the box, its curtain wall about 8 m back from the box's east face.
    p.append(part(ring([(25.0, 5.0), (25.5, 13.0), (-26.5, 20.0), (-27.5, 8.0)]), 0, 10.5))
    # Stair cores at the box's north and south ends, carrying it.
    p.append(part(box(18.0, 24.0, 6.0, 12.0), 0, 20.5))
    p.append(part(box(-26.0, -20.0, 8.5, 15.5), 0, 20.5))
    # The archive box: lifted 10.5 m, 55 by 17 m, set slightly askew to the front, out over the square to the east.
    p.append(part(ring([(26.0, 5.0), (27.1, 17.3), (-28.5, 26.8), (-29.1, 7.7)]), 10.5, 20.5))

    o = [s.ring(V)]
    # Its mark: the panelled box floating over the glass hall, on the long low stone front.
    mark = ['...........',
            '..########.',
            '..#.#.#.##.',
            '..##.#.#.#.',
            '..########.',
            '...#.#.#...',
            '...#.#.#...',
            '####.#.####',
            '#.#.#.#.#.#',
            '###########']
    return {'o': o, 'p': p, 'v': 300, 'g': mark}
