"""Hayy Jameel, Arwa bint Abdulmutalib Street, Al Muhammadiyah, Jeddah (waiwai: Wael Al Awar and Kenichi Teramoto; opened 2021).

OpenStreetMap maps no building here, so the whole model is drawn from Esri World Imagery (zoom 19, about 0.28 m a
pixel), waiwai's published plans and sectional perspective, and Laurian Ghinitoiu's photographs of the street front and
the courtyard (all on gooood.cn). Published: a site of 7,700 m2, 6,000 m2 built up; a U of galleries and studios round a
central courtyard, open to the south, with a separate block in the mouth of the U carrying the mural and the HAYY JAMEEL
sign. Measured from the imagery: the outline (about 80 m by 72 m, a trapezoid, its west side slanting), the courtyard
and the central block (about 25 m by 20 m). Estimated from the section and photographs: three storeys of about 6, 5 and
4.5 m, the top storey set back from both the street and the courtyard so that the wings step down to the courtyard in
terraces; the central block's upper box at about 17 m. Shade canopies on the terraces and the basement are left out.
`along` runs along the south front, east-north-east (bearing 77) from the pin, which stands on the forecourt at the
foot of the central block; `out` runs south-south-east, so the building lies at negative out (north wing at out -76).
"""


def draw(h):
    s = h.site(77)
    part = h.part
    N, S = -76.0, -3.8                     # the north and south faces

    def aw(o):                             # the slanting west face, along, at a given out
        return -46.0 + 9.8 * (o - S) / (N - S)

    def ae(o):                             # the east face
        return 36.5 + 3.6 * (o - S) / (N - S)

    def wing_w(d0, o0, o1, d1=None, inner=None):
        """A band of the west wing from d0 to d1 m in from its face, or from d0 to the line along = inner."""
        def a1(o):
            return inner if inner is not None else aw(o) + d1
        return s.ring([(aw(o0) + d0, o0), (a1(o0), o0), (a1(o1), o1), (aw(o1) + d0, o1)])

    def wing_e(d0, o0, o1, d1=None, inner=None):
        def a1(o):
            return inner if inner is not None else ae(o) - d1
        return s.ring([(ae(o0) - d0, o0), (a1(o0), o0), (a1(o1), o1), (ae(o1) - d0, o1)])

    p = []
    # Ground storey: the U, its courtyard between along -19 and 17 and out -52 southwards.
    p.append(part(wing_w(0, S, N, inner=-19), 0, 6.0))
    p.append(part(wing_e(0, S, N, inner=17), 0, 6.0))
    p.append(part(s.box(-19, 17, N, -52), 0, 6.0))
    # First storey: set back a little from the street and 4 m from the courtyard, a terrace in front.
    p.append(part(wing_w(1.5, S - 1.5, N + 1.5, inner=-23), 6.0, 11.0))
    p.append(part(wing_e(1.5, S - 1.5, N + 1.5, inner=21), 6.0, 11.0))
    p.append(part(s.box(-23, 21, N + 1.5, -56), 6.0, 11.0))
    # Top storey: studios on the west, the restaurant on the east, a band along the north.
    p.append(part(wing_w(3.0, S - 4.0, N + 3.0, d1=14.0), 11.0, 15.5))
    p.append(part(wing_e(3.0, S - 4.0, N + 3.0, d1=14.0), 11.0, 15.5))
    p.append(part(s.box(-25, 24, N + 3.0, -63), 11.0, 15.5))
    # The stair towers that rise above the north wing.
    p.append(part(s.box(-12, -4, -73, -66), 15.5, 18.0))
    p.append(part(s.box(10, 17, -73, -66), 15.5, 18.0))
    # The central block in the mouth of the U: a raised forecourt, the mural storey, the sign box behind.
    p.append(part(s.box(-13, 16, -10, -4), 0, 1.5))
    p.append(part(s.box(-11.5, 15, -29, -9), 0, 11.5))
    p.append(part(s.box(-9, 14, -28, -13), 11.5, 17.0))
    o = [s.at(aw(S), S), s.at(ae(S), S), s.at(ae(N), N), s.at(aw(N), N)]
    mark = ['....####...',
            '....####...',
            '##..####.##',
            '###.####.##',
            '###########',
            '###########']
    # The street front faces south-south-east: the camera looks north-north-west at the mural block.
    return {'o': [o + [o[0]]], 'p': p, 'v': 347, 'g': mark}
