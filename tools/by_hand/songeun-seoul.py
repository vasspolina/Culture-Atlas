"""SONGEUN (ST International HQ and SONGEUN Art Space), 441 Dosan-daero, Cheongdam-dong, Seoul (Herzog & de Meuron,
2018-2021).

From the architects' photographs published on ArchDaily (Iwan Baan: the building from the crossing to its east, from far
down Dosan-daero, and its glazed back at night), the descriptions by Herzog & de Meuron and Wallpaper*, and the
OpenStreetMap footprint (way 358055693, still tagged with the old Audi showroom's name, but 11 levels, 60 m, 2021). The
building is a concrete wedge: a sheer wall on Dosan-daero, nearly 60 m tall (published: 11 storeys, "nearly 60 m"), and a
glazed back that slopes from the walled courtyard up to a sharp apex just behind the street wall, so seen end-on it is a
tall triangle. Estimated from the photographs: the street wall rises straight to about 52 m, the apex stands about 4 m
behind it, the back slope reaches the courtyard at about 12 m, under it the ground floor is set back over the courtyard,
and both street corners of the ground floor are cut away (the entrance to the west, the car ramp to the east).
`along` runs east down Dosan-daero from the footprint's south-west corner; `out` is negative going north, away from the
street; the street wall is at out = 0.
"""


def draw(h):
    lat0, lon0 = h.pin
    pin = h.site(0, lat0, lon0)
    # OpenStreetMap's footprint, in metres east and north of the pin.
    en = [(-27.6, 13.1), (-24.6, -6.1), (4.7, -1.6), (1.8, 17.6), (-7.4, 16.1), (-7.9, 19.0), (-18.1, 17.4), (-17.7, 14.6)]
    ll = [[round(lon0 + e / pin.k, 6), round(lat0 + n / 111320, 6)] for e, n in en]
    sw, se, ne, nw = ll[1], ll[2], ll[3], ll[0]
    s = h.site(81.3, sw[1], sw[0])
    a_se, o_se = s.of(se)
    a_nw, o_nw = s.of(nw)
    a_ne, o_ne = s.of(ne)
    deep = -(o_nw + o_ne) / 2            # about 19 m from the street to the back of the lot

    def west(d):                          # along of the west wall at depth d
        return a_nw * d / deep

    def east(d):
        return a_se + (a_ne - a_se) * d / deep

    def slab(d0, d1, a0=None, a1=None):
        pts = [(west(d0) if a0 is None else a0, -d0), (east(d0) if a1 is None else a1, -d0),
               (east(d1) if a1 is None else a1, -d1), (west(d1) if a0 is None else a0, -d1)]
        return s.ring(pts)

    part = h.part
    p = []
    # The ground floor: set back over the courtyard, its two street corners cut away.
    p.append(part(slab(0, 13, west(0) + 6.5, east(0) - 6.0), 0.0, 5.0))
    p.append(part(slab(5, 13, west(5), west(5) + 6.5), 0.0, 5.0))
    p.append(part(slab(4, 13, east(4) - 6.0, east(4)), 0.0, 5.0))
    p.append(part(slab(0, 14), 5.0, 12.0))
    # The wedge: the street wall straight up to 52 m, the back sloping from the courtyard at 12 m to the apex at 60 m,
    # in bands, each as deep as the slope is at its middle.
    apex_d, apex_z, foot_d, foot_z, wall_z = 4.0, 60.0, deep, 12.0, 52.0
    z = foot_z
    for z1 in (16, 20, 24, 28, 32, 36, 40, 44, 48, 52, 55, 57.5, 60):
        zm = (z + z1) / 2
        back = foot_d + (apex_d - foot_d) * (zm - foot_z) / (apex_z - foot_z)
        front = 0.0 if zm < wall_z else apex_d * (zm - wall_z) / (apex_z - wall_z)
        if back - front < 1.0:
            back = front + 1.0
        p.append(part(slab(front, back), z, float(z1)))
        z = z1
    mark = ['....#......',
            '....##.....',
            '...###.....',
            '...####....',
            '...####....',
            '...#####...',
            '...#####...',
            '...######..',
            '...######..',
            '...#######.',
            '...#######.']
    # Seen from the south-east, from Dosan-daero: the street wall and the wedge's tall triangular end.
    return {'o': [ll + [ll[0]]], 'p': p, 'v': 305, 'g': mark}
