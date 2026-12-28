"""Vienkoci Park, Ligatne: the park's own hall, the Woodcraft Museum, a black timber barn with a steep roof, and the longer
and taller wing built on to its south-west end by the end of 2021. The park itself is open ground and is not drawn. The hall
stands by the car park, about 200 m west of the point the atlas gives for the park.

Sources: the national laser survey of Latvia (LGIA, open data) for the first hall: ground 114.9 m, eaves 3.3 m, ridge
6.8 m, roof 17 x 10 m. The survey is older than the wing. Its plan comes from the Esri picture of 10 September 2022, and
its eaves, 5.1 m, from three checks against the measured hall: a garden photograph (delfi.lv) gave 5.0 to 5.2 m, its shadow
in the Esri picture 5.3 m, and a winter photograph of the yard side 4.5 m. Two photographs from the park (entergauja.com)
show the first hall before the wing.
Estimated: the ridge of the wing, 7.7 m, from the slope of about 22 degrees in the winter photograph, and its south-west
end, which no photograph shows. The small canopies on the yard side, windows and doors are left out.

`along` runs along the ridge towards the north-east (bearing 55.2), `out` from the car park to the park in the south-east.
"""


def draw(h):
    s = h.site(55.2, 57.19156, 25.0519)
    p = []
    # the first hall
    p.append(h.part(s.box(-5.0, 7.9, -2.8, 6.2), 0, 3.3))
    p.append(h.part(s.box(-5.0, 8.5, -3.3, 6.7), 3.3, 6.8, 3.5, 'gabled'))
    # the later wing
    p.append(h.part(s.box(-30.3, -5.0, -4.2, 7.3), 0, 5.1))
    p.append(h.part(s.box(-30.8, -4.7, -4.7, 7.9), 5.1, 7.7, 2.6, 'gabled'))

    return {
        'o': [s.ring([(-30.3, -4.2), (-5.0, -4.2), (-5.0, -2.8), (7.9, -2.8), (7.9, 6.2), (-5.0, 6.2), (-5.0, 7.3),
                      (-30.3, 7.3)])],
        'p': p,
        'v': 285,
        'g': ['.######....',
              '########...',
              '##########.',
              '###########',
              '###########',
              '#######.###',
              '##.##.#.###',
              '##.##.#####'],
    }
