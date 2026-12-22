"""Busan Museum of Art, APEC-ro 58, U-dong, Haeundae, Busan (begun 12 December 1994, opened 20 March 1998; closed for
renovation from December 2024 and reopened 17 September 2026), with its annex Space Lee Ufan (2015) in the grounds.

Sources: the Encyclopedia of Korean Culture (two basement and three upper floors, about 21,560 m2 of floor), the
English Wikipedia infobox photograph "Busan_Museum_of_Art.jpg" (2018: the west ends of the four gallery bars, clad in
metal panels, each with its top corner cut away on the north side, raised over a recessed glazed ground floor and a
terrace, and the lower curved block at the south end), Esri aerial imagery (four parallel bars, each roof a flat strip
with a sloping glazed strip along its north-west edge; a lower white roof south of the fourth bar; the annex as a box
south-west of the museum), OpenStreetMap way 458811965 (the museum's toothed outline, four bars at a pitch of about
24 m and 56 m long; the aerial roofs lie about 7 m west of it, which the lean of a 25 m roof explains, so the mapped
outline is kept as it is), and the architects' site plan of Space Lee Ufan on ArchDaily (Kaga Architects; the annex
about 20 by 39 m, its long side running with the bars, beyond the bars' west ends and south of the fourth). All
heights are estimates from the photograph (about 21 panel courses over the soffit): bars 26 m with the cut corner
from 21 m, the links between them 15 m, the curved south block 19 m, the annex 12 m.

`along` runs east-north-east (bearing 58) along the bars, from their west ends on the APEC-ro side (along -32) to the
east ends (along 24.5); `out` runs south-south-east across them, from the north bar (out -41) to the south block
(out 55). The annex stands at along -90 to -52, out 74 to 91. The record's pin (along -46, out 74) falls on the lawn
between the museum and the annex, about 85 m from the museum's middle.
"""
import math


def draw(h):
    s = h.site(58, 35.16679, 129.137)
    part = h.part
    p = []

    # The museum's outline as OpenStreetMap maps it (way 458811965), in along/out.
    osm = [(24.1, -41.2), (16.5, -41.1), (16.5, -47.4), (-0.2, -47.1), (-0.1, -41.0), (-32.0, -40.6), (-31.8, -28.2),
           (-22.1, -28.3), (-21.9, -16.5), (-30.9, -16.4), (-30.7, -3.9), (-22.1, -4.1), (-21.9, 7.8), (-30.0, 7.9),
           (-29.9, 18.7), (-19.9, 18.6), (-19.7, 32.6), (-28.1, 32.7), (-27.9, 42.8), (1.9, 42.4), (2.1, 55.1),
           (12.9, 54.9), (12.7, 43.2), (24.3, 43.0), (24.1, 31.0), (16.3, 31.2), (16.1, 19.7), (24.2, 19.6),
           (24.0, 7.5), (16.3, 7.6), (16.1, -4.7), (24.8, -4.8), (24.6, -16.4), (15.6, -16.2), (15.4, -29.5),
           (24.4, -29.6)]
    museum = s.ring(osm)

    # The links between the bars and the bars' lower floors: the whole toothed plan at the links' height.
    p.append([[museum], 0, 15.0, 0, '', None, 0])

    # The four gallery bars (west end, east end, north side, south side), each with its north-west roof strip
    # sloping down from the flat top (the cut corner of the photograph).
    bars = [(-32.0, 24.4, -41.0, -28.3), (-30.9, 24.7, -16.4, -4.1), (-30.0, 24.1, 7.8, 18.7), (-28.0, 24.2, 31.0, 42.9)]
    for a0, a1, o0, o1 in bars:
        p.append(part(s.box(a0, a1, o0, o1), 0, 21.0))
        p.append(part(s.box(a0, a1, o0 + 4.5, o1), 21.0, 26.0))
        p.append([[s.box(a0, a1, o0, o0 + 4.5)], 21.0, 26.0, 5.0, 'skillion', 328, 0])

    # The entrance block on the north side.
    p.append(part(s.box(-0.2, 16.5, -47.2, -41.0), 0, 12.0))

    # The terrace along the bars' west ends, over the lower ground floor.
    p.append(part(s.box(-38.0, -31.0, -41.0, 43.0), 0, 3.5))

    # The lower block at the south end, curved round its west corner, and the mapped wing inside it.
    south = [(20.0, 43.0), (20.0, 54.0), (-6.0, 54.0)] + [
        (-6.0 - 11.0 * math.sin(math.radians(d)),
         43.0 + 11.0 * math.cos(math.radians(d))) for d in range(15, 90, 15)] + [(-17.0, 43.0)]
    p.append(part(s.ring(south), 0, 19.0))
    p.append(part(s.box(2.0, 12.9, 43.0, 55.1), 0, 19.0))

    # Space Lee Ufan (2015), the annex: a glass box with a flat roof.
    lee = s.box(-90.0, -52.0, 74.0, 91.0)
    p.append(part(lee, 0, 12.0))

    return {
        'o': [museum, s.ring(south), lee],
        'p': p,
        'v': 35,
        'g': [
            '.#..#..#..#',
            '##.##.##.##',
            '##.##.##.##',
            '###########',
            '###########',
            '###########',
        ],
    }
