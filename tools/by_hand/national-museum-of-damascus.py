"""National Museum of Damascus, Shukri al-Quwatli Street beside the Takiyya Sulaymaniyya (first building 1936; the
gateway of the Umayyad palace Qasr al-Hayr al-Gharbi, of 727, rebuilt as its entrance and opened 1950; a three-storey
wing added in 1953, further halls 1963 and 1974).

The building is OpenStreetMap way 35978744 (untagged building inside the museum's grounds, way 986470197, tagged
"National Museum in Damascus", Wikidata Q617254). Its L-shaped outline, a west range and a south range around the
garden, fits the roofs in Esri World Imagery and is kept here as the outline. The record's pin is in the garden, about
40 m north-east of the gateway. Sources: Commons photographs "The national museum of damascus.JPG" (the gateway from the
garden, looking south), "Musée National, Damaskus.JPG" (the street gate on the north side, the gateway straight
beyond it), "View onto Damascus National Museum.JPG" (the north end of the west range and the 1953 wing from the
west), and the imagery, which shows the gateway block as a 33 m wide roof with its deep shadow on the garden side.
Published: nothing on heights or plan; the outline is mapped. Estimated from the photographs, scaled by the door
(taken as 3.5 m high): the gateway block 33 m wide and 17 m high, its wall set back 4 m under a canopy between two
side fins; the two half-round towers of the gateway about 4.4 m across and 12.7 m high, the middle 13.5 m. The other
heights (the west range 13.5 m with a raised block to 16.5 m, the stone north block 10 m, the south range 8 to 11 m)
are guesses from the photographs and the shadows.
Frame: `along` runs east and `out` runs south from the pin; the points below are written (east, north) in metres and
turned into the frame by `pt`. The gateway faces north on the garden at north = -33 (fins and canopy edge).
"""

OUTLINE = [[36.2893497, 33.513001], [36.2894576, 33.5119622], [36.2900371, 33.5120041], [36.2900409, 33.5119676],
           [36.2905392, 33.5120036], [36.2905433, 33.5119648], [36.2907125, 33.511977], [36.2906958, 33.5121381],
           [36.2905557, 33.512128], [36.2905447, 33.5122343], [36.290403, 33.5122241], [36.2904122, 33.5121353],
           [36.2901346, 33.5121152], [36.290107, 33.5123815], [36.2900456, 33.5123771], [36.2900493, 33.5123417],
           [36.2900023, 33.5123383], [36.2900074, 33.5122885], [36.2896516, 33.5122628], [36.2895944, 33.5128139],
           [36.2896629, 33.5128188], [36.2896418, 33.5130221], [36.2893497, 33.513001]]


def draw(h):
    s = h.site(90)
    part = h.part
    p = []

    def poly(pts):
        return s.ring([(e, -n) for e, n in pts])

    def box(e0, e1, n0, n1):
        return poly([(e0, n0), (e1, n0), (e1, n1), (e0, n1)])

    # The west range. The north block in stone, then the long 1953 wing with a raised block near its north end,
    # then the south-west corner where it meets the south range.
    p.append(part(poly([(-64.4, 47.8), (-62.6, 27.0), (-35.4, 27.5), (-37.3, 50.1)]), 0, 10))
    p.append(part(poly([(-62.6, 27.0), (-57.3, -34.4), (-36.4, -34.4), (-41.7, 26.9)]), 0, 13.5))
    p.append(part(poly([(-58.5, 22.0), (-57.5, 8.0), (-44.0, 8.0), (-45.0, 22.0)]), 13.5, 16.5))
    p.append(part(poly([(-57.3, -34.4), (-54.4, -67.9), (-36.0, -66.3), (-36.4, -34.4)]), 0, 11))

    # The gateway block: back mass, the two side fins and the canopy over the recess, then the gateway itself
    # on the recessed wall (two half-round towers and the middle with the door).
    p.append(part(poly([(-36.4, -38.4), (-3.4, -35.6), (-3.0, -50.5), (-36.0, -50.0)]), 0, 17))
    p.append(part(poly([(-36.4, -34.4), (-35.2, -34.3), (-35.2, -38.3), (-36.4, -38.4)]), 0, 17))
    p.append(part(poly([(-4.6, -31.7), (-3.4, -31.6), (-3.4, -35.6), (-4.6, -35.7)]), 0, 17))
    p.append(part(poly([(-35.2, -34.3), (-4.6, -31.7), (-4.6, -35.7), (-35.2, -38.3)]), 15.5, 17))
    gate_e, wall_n = -20.0, -35.9           # middle of the recessed wall
    for de in (-4.4, 4.4):
        p.append(part(s.circle(gate_e + de, -(wall_n + 0.6), 2.2, 24), 0, 12.7))
    p.append(part(box(gate_e - 2.4, gate_e + 2.4, wall_n, wall_n + 1.0), 0, 13.5))

    # The south range, east of the gateway block: the bay running north into the garden, the middle, the room to
    # the east and the east end.
    p.append(part(poly([(-36.0, -66.3), (-0.6, -63.2), (-3.0, -50.5), (-36.0, -50.0)]), 0, 10))
    p.append(part(poly([(-3.4, -31.6), (-3.9, -26.0), (0.5, -25.6), (0.1, -21.7), (5.8, -21.2), (8.4, -50.9),
                        (-3.0, -50.5)]), 0, 9))
    p.append(part(poly([(-0.6, -63.2), (-0.3, -67.3), (46.3, -67.6), (47.5, -49.4), (34.2, -48.6), (8.4, -50.9),
                        (-3.0, -50.5)]), 0, 8))
    p.append(part(poly([(33.3, -38.7), (46.5, -37.6), (47.5, -49.4), (34.2, -48.6)]), 0, 6))
    p.append(part(poly([(46.3, -67.6), (62.0, -66.2), (60.5, -48.3), (47.5, -49.4)]), 0, 9))

    return {
        'o': [OUTLINE],
        'p': p,
        # From the garden, as in the photographs: the camera looks south at the gateway.
        'v': 175,
        'g': [
            '###########',
            '#.........#',
            '#.#.#.#.#.#',
            '#.#######.#',
            '#.#######.#',
            '#.###.###.#',
            '#.##...##.#',
            '#.##...##.#',
            '###########',
        ],
    }
