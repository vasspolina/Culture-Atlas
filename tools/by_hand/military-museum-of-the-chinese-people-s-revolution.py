"""Military Museum of the Chinese People's Revolution, 9 Fuxing Road, Beijing (1958-59, one of the Ten Great Buildings;
reinforced and extended 2012-17, the 1959 south front kept).

Sources: the south front from the plaza (Wikimedia Commons, "Military Museum of the Chinese People's Revolution
201709.jpg" and "Military Museum & fountain, 2017.jpg"), the new north entrance ("军博背面2017.jpg"), Esri World Imagery
at zoom 19 for the plan and the roof shadows, and OpenStreetMap's outline (relation 963097), which agrees with the
imagery to 2 m except that it sets the front of the tower block 7 m east of the axis.

Published: the tower is 94.7 m high to the top of the gilded PLA emblem, 6 m across; the central block has seven
storeys and the wings four; the floor area grew from 60,000 to 150,000 m2 in the works; their highest formwork was
24.3 m. Plan (from the imagery): 216 m by 180 m; a front range of wings 26 m deep with end pavilions 25 m further
forward; the tower block 56 m wide, the upper block 33 m wide; behind, a large top-lit hall 138 m by 74 m between
glazed atria and side ranges, and a north range with the new entrance. Estimated, from the front photographs scaled by
the plan widths and the emblem: wings 30 m, end pavilions 21 m, lower central block 36 m, upper block 49 m, tower
from 54 m to 74 m, spire to 88.5 m; the hall 26 m (from the formwork height), the north range 24 m and its centre 28 m.

`along` runs east along Fuxing Road, `out` runs south; the frame stands at the pin, which lies on the axis of the
building, on the roof of the central hall. Written in metres east (x) and north (y) of the pin.
"""


def draw(h):
    s = h.site(90)
    part = h.part

    def box(x0, x1, y0, y1):
        return s.box(x0, x1, -y1, -y0)

    def both(x0, x1, y0, y1, base, top):
        """A pair of parts mirrored across the axis, x0 < x1 both east of it."""
        return [part(box(x0, x1, y0, y1), base, top), part(box(-x1, -x0, y0, y1), base, top)]

    p = []
    # North range with the 2017 entrance: its middle stands a little higher.
    p += both(36.6, 107.5, 38.4, 78.0, 0, 24.0)
    p.append(part(box(-36.6, 36.6, 38.4, 78.0), 0, 28.0))
    # The central hall under the white roof, the glazed atria either side of it, the side ranges.
    p.append(part(box(-69.0, 69.0, -35.9, 38.4), 0, 26.0))
    p += both(69.0, 83.6, -35.9, 38.4, 0, 22.0)
    p += both(83.6, 107.5, -35.9, 38.4, 0, 24.0)
    # The low link behind the front range (in its shadow on the imagery).
    p.append(part(box(-83.6, 83.6, -52.3, -35.9), 0, 20.0))
    # The 1959 front: end pavilions, the four-storey wings, the central block in two steps.
    p += both(83.6, 107.5, -102.6, -35.9, 0, 21.0)
    p += both(28.1, 83.6, -78.0, -52.3, 0, 30.0)
    p.append(part(box(-28.1, 28.1, -83.9, -45.7), 0, 36.0))
    p.append(part(box(-16.5, 16.5, -81.6, -51.2), 36.0, 49.0))
    # The tower: a platform, the square stage with its cornice, the pedestal and the spire.
    ty = -66.4
    p.append(part(box(-10.0, 10.0, ty - 11.2, ty + 11.2), 49.0, 54.0))
    p.append(part(box(-6.0, 6.0, ty - 6.0, ty + 6.0), 54.0, 73.0))
    p.append(part(box(-6.8, 6.8, ty - 6.8, ty + 6.8), 73.0, 74.0))
    p.append(part(box(-3.0, 3.0, ty - 3.0, ty + 3.0), 74.0, 76.0))
    p.append(part(s.circle(0, -ty, 2.0, 16), 76.0, 90.0, 14.0, 'cone'))
    # The emblem, a 6 m disc facing south, as three thin slabs.
    p.append(part(box(-1.8, 1.8, ty - 0.4, ty + 0.4), 88.5, 89.7))
    p.append(part(box(-3.0, 3.0, ty - 0.4, ty + 0.4), 89.7, 93.5))
    p.append(part(box(-1.8, 1.8, ty - 0.4, ty + 0.4), 93.5, 94.7))

    outline = [(-107.5, -102.6), (-83.6, -102.6), (-83.6, -78.0), (-28.1, -78.0), (-28.1, -83.9), (28.1, -83.9),
               (28.1, -78.0), (83.6, -78.0), (83.6, -102.6), (107.5, -102.6), (107.5, 78.0), (-107.5, 78.0)]
    o = s.ring([(x, -y) for x, y in outline])
    # Its mark: the south front, the emblem on the spire over the stepped tower and the long wings.
    mark = ['.....#.....',
            '....###....',
            '.....#.....',
            '.....#.....',
            '....###....',
            '....###....',
            '...#####...',
            '..#######..',
            '###########',
            '###########',
            '###########']
    # The front faces south across the plaza to Fuxing Road: the camera looks north.
    return {'o': [o], 'p': p, 'v': 0, 'g': mark}
