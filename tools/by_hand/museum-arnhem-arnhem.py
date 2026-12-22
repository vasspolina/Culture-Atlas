"""Museum Arnhem, Utrechtseweg 87, Arnhem (Buitensocieteit, Cornelis Outshoorn, 1873; extension Benthem Crouwel, 2023).

The former gentlemen's club stands on the moraine above the Rhine: a two-storey block, its corners cut, under a shallow
pyramid roof with an octagonal lantern and cupola, between two tall single-storey galleries with glazed hipped roofs,
the west one straight and the east one turned south-east along the bend of the Utrechtseweg. On its west side the 2023
wing, a long low box clad in glazed tiles, runs from the street south across the garden and reaches 15 m beyond the
edge of the moraine (published: the 15 m projection; the 6,000 m2 gross floor area; nothing else).

Sources: the OpenStreetMap / BAG outline of the museum (way 51914319, "Buitensocieteit Arnhem"), kept as `o`; Esri
aerial imagery (the dome block, the two glazed galleries, the long flat-roofed wing with solar panels); Wikimedia
Commons photographs of the garden front (2023), the Utrechtseweg front, and the RCE view of the rear and side. All
heights are estimated from the photographs: the block's eaves 11.5 m, the lantern to 18.5 m and its cupola to 21 m;
the galleries 7.5 m; the new wing 7 m above the garden. The ground under the projecting end falls away toward the
Rhine; the model stands on level ground. The rounded mapped object at the street west of the old wing (2022) is a
sunken light court with a glass roof, not drawn.

The frame is set at the pin with bearing 90, and points are written as (east, north) in metres; `along` is east and
`out` is south. The garden front faces south, so the building opens looking north.
"""


def draw(h):
    s = h.site(90)
    part = h.part

    def R(pts):
        return s.ring([(e, -n) for e, n in pts])

    # The BAG outline of the whole museum, old building and 2023 wing together, east/north in metres from the pin.
    outline = R([
        (31.1, -21.1), (22.9, -14.6), (15.6, -9.3), (17.1, -6.5), (13.5, -3.7), (9.7, -0.3), (6.6, 0.6),
        (-5.1, 2.3), (-8.2, 1.9), (-13.1, 0.4), (-17.3, -1.5), (-16.2, -4.2), (-24.9, -7.6), (-35.0, -11.3),
        (-40.4, -13.8), (-44.1, 4.3), (-45.2, 9.6), (-62.6, 6.0), (-45.0, -79.6), (-27.6, -76.0),
        (-37.6, -27.2), (-15.5, -18.4), (-11.7, -16.9), (-8.9, -23.9), (2.7, -25.6), (9.3, -17.2),
        (17.0, -22.0), (25.0, -28.8), (33.2, -34.6), (38.6, -27.7)])

    p = []
    # The club's main block: two storeys, corners cut toward the garden, its street front on the Utrechtseweg.
    block = R([(-11.7, -16.9), (-8.9, -23.9), (2.7, -25.6), (9.3, -17.2), (13.5, -3.7), (6.6, 0.6),
               (-5.1, 2.3), (-13.1, 0.4), (-16.2, -4.2), (-15.5, -18.4)])
    p.append(part(block, 0, 11.5))
    # Its shallow pyramid roof, the lantern (eight-sided, drawn as a circle of eight) and the cupola.
    # The roof is square to the garden front, which runs at a bearing of about 98.
    r = h.site(98)
    ca, co = r.of(s.at(-0.5, 13))
    p.append(part(r.box(ca - 10, ca + 10, co - 10, co + 10), 11.5, 15.0, 3.5, 'pyramidal'))
    p.append(part(s.circle(-0.5, 13, 3.0, 8), 13.5, 18.5))
    p.append(part(s.circle(-0.5, 13, 3.3, 8), 18.5, 19.0))
    p.append(part(s.circle(-0.5, 13, 2.9, 16), 19.0, 21.0, 2.0, 'dome'))
    p.append(part(s.circle(-0.5, 13, 0.25, 6), 21.0, 23.0, 2.0, 'cone'))

    # West gallery, from the block to the new wing: tall single storey under a glazed hipped roof.
    p.append(part(R([(-16.2, -4.2), (-40.4, -13.8), (-37.6, -27.2), (-15.5, -18.4)]), 0, 7.5, 1.5, 'hipped'))
    # East gallery, turned south-east along the street.
    p.append(part(R([(13.5, -3.7), (17.1, -6.5), (15.6, -9.3), (22.9, -14.6), (31.1, -21.1), (38.6, -27.7),
                     (33.2, -34.6), (25.0, -28.8), (17.0, -22.0), (9.3, -17.2)]), 0, 7.5, 1.5, 'hipped'))

    # The 2023 wing: a long flat-roofed box from the street south over the edge of the moraine.
    p.append(part(R([(-45.2, 9.6), (-62.6, 6.0), (-45.0, -79.6), (-27.6, -76.0), (-37.6, -27.2),
                     (-40.4, -13.8), (-44.1, 4.3)]), 0, 7.0))

    g = ['.....#.....',
         '....###....',
         '....#.#....',
         '....###....',
         '...#####...',
         '.#########.',
         '.#.#.#.#.#.',
         '.#########.',
         '##.#.#.#.##',
         '###########']
    return {'o': [outline], 'p': p, 'v': 8, 'g': g}
