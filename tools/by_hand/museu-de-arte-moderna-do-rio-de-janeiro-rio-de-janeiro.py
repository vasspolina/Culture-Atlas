"""Museu de Arte Moderna do Rio de Janeiro, Aterro do Flamengo (Affonso Eduardo Reidy; school block 1958, exhibition
block 1967; the theatre block of the plan was not built to Reidy's design).

Sources: OpenStreetMap's multipolygon for the museum (relation 13767188) and the roof it maps over the south side of
the frames (way 1028750379); Reidy's own description (Habitat no. 46, 1958, reprinted in Spanish by UPC), which gives
the exhibition hall as 130 m by 26 m, free of columns, with clear heights of 3.6, 6.4 and 8 m; the longitudinal
section and the 1960s aerial view printed with it; a photograph of the frames from Rua Jardel Jercolis. The frames
are 10 m apart (published). Heights are scaled from the section by that 10 m spacing, so estimated: the hall's floor
at 4.6 m, its roof at 16.1 m, the tops of the frames at 17.7 m, the school block's roof at 9.4 m. The frames' legs
lean outward as they rise, from just inside the glass at the ground to about 7.5 m beyond it at the top: estimated
from the photograph, and matching the roof OpenStreetMap maps south of the hall. The glazed ground-floor room is an
estimate from the section.

`along` runs east along the hall (bearing 86.9), from the pin, which stands on the school block; `out` runs south,
toward the bay. The hall's glass lies between out = -42 (the road side, Rua Jardel Jercolis) and out = -16.8.
"""
import math


def draw(h):
    b = 86.9
    s = h.site(b)
    part = h.part
    sb, cb = math.sin(math.radians(b)), math.cos(math.radians(b))

    def ao(e, n):
        return (e * sb + n * cb, e * cb - n * sb)

    p = []
    o0, o1 = -42.0, -16.8          # the hall's glass, road side and bay side
    mid = (o0 + o1) / 2
    a0, a1 = 35.4, 173.9           # the hall's ends
    # The hall: one long glass box held above the open ground floor.
    p.append(part(s.box(a0, a1, o0, o1), 4.6, 16.1))
    # The ground under it: open pilotis, with a glazed room set back under the east half.
    p.append(part(s.box(100, 168, mid - 6, mid + 6), 0, 4.6))
    # The fourteen frames, 10 m apart: on each side a leg that leans outward as it rises, drawn in two steps,
    # standing proud of the roof at the top.
    for i in range(14):
        a = 39.6 + 10 * i
        for sgn in (-1, 1):
            def leg(r0, r1, z0, z1):
                lo, hi = sorted((mid + sgn * r0, mid + sgn * r1))
                p.append(part(s.box(a - 0.6, a + 0.6, lo, hi), z0, z1))
            leg(11.0, 15.0, 0, 8.6)
            leg(14.4, 20.0, 8.6, 17.7)
    # The school block at the city end: two storeys and a roof terrace, as OpenStreetMap outlines it.
    school = [(-14.9, 25.8), (-13.6, -19.1), (14.8, -16.8), (13.5, 16.8), (34.4, 18.6), (33.8, 29.7)]
    p.append(part(s.ring([ao(e, n) for e, n in school]), 0, 9.4))
    # The ground the museum covers, as OpenStreetMap outlines it, in metres east and north of the pin.
    outline = [(-14.9, 25.8), (-13.6, -19.1), (14.8, -16.8), (13.5, 16.8), (34.4, 18.6), (55.1, 19.8), (65.6, 20.4),
               (118.3, 23.3), (172.8, 26.3), (171.4, 51.3), (163.5, 50.9), (135.7, 49.3), (116.9, 48.3), (64.2, 45.4),
               (53.7, 44.8), (33.1, 44.0), (33.4, 36.5), (33.8, 29.7)]
    o = [[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in outline]
    # Its mark: the hall end on, the glass box held in the splayed frame.
    mark = ['###########',
            '#.........#',
            '.#.#####.#.',
            '.#.#...#.#.',
            '.#.#####.#.',
            '..#.....#..',
            '..#.....#..',
            '...#...#...',
            '...#...#...']
    # Seen from Rua Jardel Jercolis, as in the photographs: the camera looks south at the frames on the road side.
    return {'o': [o + [o[0]]], 'p': p, 'v': 177, 'g': mark}
