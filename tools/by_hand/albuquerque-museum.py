"""Albuquerque Museum (of Art and History), 2000 Mountain Road NW, at the north-east corner of Old Town (Antoine
Predock, opened 1979; enlarged by Rohde May Keller McNamara Architecture in two phases, 2005 and 2013).

Predock's building is a low, flat-roofed spread of stucco gallery blocks in the Old Town manner: a north block on
Mountain Road, a west range on the lane behind the San Felipe plaza houses, a south-west block with a sunken light
court and a band of sloping skylights on its south side, and diagonal galleries between them. The RMKM additions
turned the museum to the east, towards Tiguex Park and 19th Street: a long gallery wing set at an angle along the east
sculpture garden, a two-storey glass lobby under a thin, wide floating roof on one column, the entry under a steel
and glass solar canopy, a stucco and stone wedge north of the doors whose top rises northward, a low shop box south of
them, a second-floor terrace, and to the south a parallelogram block with a tilted roof covered in solar panels.

Sources: OpenStreetMap (way 208651155, the museum's outline, and way 208795096, the south block, mapped as a roof);
Esri World Imagery at zoom 20 (roof edges, the solar arrays, the light court, shadows falling north-west, which mark
the angled wing, the solar block and the south block as the tallest parts); photographs by Jim See in the New Mexico
Architecture Guide (east entry, solar canopy, wedge wall, banner front, the sloping south roof, lobby inside) and on
Wikimedia Commons ("Albuquerque Museum.jpg", the east front from the street; "Entrance to the Albuquerque Museum of
Art and History.jpg"; "Second floor deck at the Albuquerque Museum of Art and History, Albuquerque NM.jpg").
Published: architects and dates, the active solar heating of 1979, the east entry, materials (stucco and stone).
No heights are published: all are estimated from the photographs, scaled by the entry doors, and from the relative
lengths of shadows: Predock's blocks 6 to 8.5 m, the angled wing 9.5 m, the solar block 9 m, the floating roof at
about 10 m, the wedge 6.5 m rising to 9.5 m, the shop box 5.5 m, the south block 5 m rising to 8.5 m. The light court
and the shelters in the garden are left out.

`along` runs north and `out` runs east (bearing 0) from the pin, which stands inside the outline, in the central
galleries; the parts are written below as (east, north) in metres. The east entry is at east = 40 to 48, north = -20
to -31; Mountain Road runs along north = 65.
"""


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    def box(e0, e1, n0, n1):
        return ring([(e0, n0), (e1, n0), (e1, n1), (e0, n1)])

    p = []
    # Predock's building, 1979: the west range, the north-west block and its low canopy, the north block on Mountain
    # Road, the central block (solar panels now on its roof) and the strip east of it.
    p.append(part(box(-42.0, -26.0, -23.8, 10.2), 0, 6.0))
    p.append(part(ring([(-36.5, 22.3), (-26.0, 22.0), (-17.0, 21.0), (-17.5, 47.6), (-35.1, 47.9)]), 0, 6.0))
    p.append(part(box(-30.8, -17.6, 47.6, 54.9), 2.7, 3.2))
    p.append(part(ring([(-17.0, 21.0), (11.0, 21.0), (11.1, 56.0), (-17.3, 58.3)]), 0, 8.5))
    p.append(part(box(7.0, 17.6, 25.5, 38.7), 0, 7.0))
    p.append(part(box(-26.5, -1.0, -22.0, 21.5), 0, 8.0))
    p.append(part(box(-1.0, 14.5, -22.0, 21.5), 0, 7.0))
    # The south-west block and the diagonal galleries, as the outline gives them, and the skylight band on the south.
    p.append(part(ring([(-46.1, -23.6), (-2.0, -22.0), (-2.0, -40.0), (4.7, -47.0), (8.9, -51.6), (3.0, -56.3),
                        (-0.3, -52.7), (-4.6, -56.0), (-0.2, -60.3), (-31.2, -60.0), (-25.1, -53.7), (-28.4, -50.6),
                        (-30.7, -48.5), (-39.0, -48.1), (-39.0, -45.1), (-42.9, -45.1), (-42.9, -39.2),
                        (-46.3, -39.0)]), 0, 7.0))
    p.append(part(box(-28.5, -4.0, -59.6, -53.5), 0, 8.2, 1.4, 'gabled'))
    # RMKM, 2005 and 2013: the angled gallery wing along the east garden, with a low block at its north tip.
    p.append(part(ring([(16.1, 43.2), (33.0, 48.4), (43.7, 5.5), (26.4, 5.5)]), 0, 9.5))
    p.append(part(ring([(17.5, 47.5), (32.0, 52.6), (33.0, 48.4), (16.1, 43.2)]), 0, 5.0))
    # The solar block behind the lobby, between the angled wing and the central galleries.
    p.append(part(box(14.5, 41.0, -20.0, 10.0), 0, 9.0))
    # The lobby: ground-floor body, the two-storey glass hall, the floating roof on its column, the entry canopy.
    p.append(part(ring([(-2.0, -22.0), (39.5, -20.0), (39.5, -31.0), (32.7, -35.8), (27.8, -34.0), (17.2, -44.1),
                        (12.8, -39.0), (9.3, -42.4), (4.7, -47.0), (-2.0, -40.0)]), 0, 6.5))
    p.append(part(box(18.0, 39.5, -34.0, -20.0), 0, 9.3))
    p.append(part(ring([(13.0, -15.0), (44.0, -15.0), (44.5, -38.0), (26.0, -43.0), (13.0, -33.0)]), 9.4, 10.0))
    p.append(part(s.circle(-40.5, 25.5, 0.35, 8), 0, 9.4))
    p.append(part(box(39.5, 48.3, -31.0, -19.7), 4.5, 4.9))
    # North of the doors, the wedge, its top rising to the north; south of them, the low shop box.
    p.append([[ring([(41.0, -1.8), (55.6, 1.3), (57.8, -16.8), (48.3, -18.9), (39.5, -19.7)])], 0, 9.5, 3.0,
              'skillion', 190, 0])
    p.append(part(ring([(39.5, -31.0), (47.5, -31.2), (43.5, -43.9), (32.1, -39.8), (32.7, -35.8)]), 0, 5.5))
    # The south block beyond the terrace, its roof of solar panels tilted to the south-south-west.
    p.append([[ring([(20.5, -60.6), (43.1, -68.5), (40.6, -72.3), (37.6, -77.2), (35.3, -80.8), (19.5, -75.6),
                     (19.9, -69.4)])], 0, 8.5, 3.5, 'skillion', 199, 0])

    museum = [(27.8, -34.0), (17.2, -44.1), (12.8, -39.0), (9.3, -42.4), (4.7, -47.0), (8.9, -51.6), (3.0, -56.3),
              (-0.3, -52.7), (-4.6, -56.0), (-0.2, -60.3), (-31.2, -60.0), (-25.1, -53.7), (-28.4, -50.6),
              (-30.7, -48.5), (-39.0, -48.1), (-39.0, -45.1), (-42.9, -45.1), (-42.9, -39.2), (-46.3, -39.0),
              (-46.1, -23.6), (-41.9, -23.9), (-40.2, 10.4), (-30.2, 9.8), (-30.2, 21.1), (-36.5, 22.3),
              (-35.1, 47.9), (-30.9, 47.9), (-17.7, 47.5), (-17.4, 54.7), (-17.3, 58.3), (11.1, 56.0), (10.8, 38.7),
              (18.9, 38.7), (17.5, 42.1), (24.3, 44.1), (22.8, 49.2), (32.4, 52.6), (36.8, 43.6), (35.0, 42.6),
              (36.1, 38.6), (45.2, 5.1), (41.0, 4.2), (41.0, -1.8), (55.6, 1.3), (57.8, -16.8), (57.5, -18.4),
              (48.3, -18.9), (39.5, -19.7), (39.0, -28.3), (47.5, -31.2), (43.5, -43.9), (32.1, -39.8),
              (32.7, -35.8)]
    south = [(20.5, -60.6), (43.1, -68.5), (40.6, -72.3), (37.6, -77.2), (35.3, -80.8), (19.5, -75.6), (19.9, -69.4)]
    g = ['..........#',
         '#########.#',
         '.#......###',
         '.#.....####',
         '##.#.#.####',
         '##.#.#.####',
         '##.#.#.####',
         '###########']
    return {'o': [ring(museum), ring(south)], 'p': p, 'v': 270, 'g': g}
