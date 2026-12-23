"""Georgia O'Keeffe Museum, 217 Johnson Street, Santa Fe (Richard Gluckman with Allegretti Architects, opened 1997).

A former Spanish Baptist church and its neighbours, rebuilt as one low adobe-style block: plastered walls, flat roofs
behind parapets, ten galleries round an open sculpture court. The outline is OpenStreetMap's (way 461696666, named and
tagged with the museum's Wikidata item), which matches the photograph: a court open to Johnson Street through an iron
gate, a low gallery block on either side of the gate, and the taller two-storey block at the east end that holds the
entrance under its canopy. Source photograph: Wikimedia Commons, "Georgia O'Keeffe Museum, Santa Fe NM.jpg", taken
from Johnson Street looking north-east. No heights are published: all are estimated from that photograph against the
people in it (low blocks about 4.5 m, the skylight lanterns above the west galleries about 1.2 m more, the east block
about 7 m at the street and 8.5 m behind). The museum's new building on the 100 block of Grant Avenue is under
construction (opening 2028) and is not drawn. `along` runs east along Johnson Street (bearing 96); `out` runs south
toward the street.
"""

N = {   # OpenStreetMap's corners of way 461696666, [lon, lat]
    0: [-105.9409381, 35.689026], 1: [-105.9409247, 35.6891862], 2: [-105.9410662, 35.6891949],
    3: [-105.9410705, 35.6893259], 4: [-105.9413665, 35.6893406], 5: [-105.9413885, 35.6892474],
    6: [-105.9413751, 35.6892451], 7: [-105.941421, 35.689068], 8: [-105.9413177, 35.6890493],
    9: [-105.9413129, 35.6890641], 10: [-105.9412221, 35.689047], 11: [-105.941202, 35.6891037],
    12: [-105.9412995, 35.68912], 13: [-105.9412641, 35.6892388], 14: [-105.9411484, 35.6892186],
    15: [-105.941156, 35.6891135], 16: [-105.9411599, 35.6890602], 17: [-105.9411016, 35.6890524],
    18: [-105.9411006, 35.689061], 19: [-105.9410827, 35.6890598], 20: [-105.9410633, 35.6890579],
    21: [-105.9410672, 35.6890206], 22: [-105.940983, 35.6890051], 23: [-105.9409801, 35.6890338],
}
OUTLINE = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]


def ring(ids):
    r = [N[i] for i in ids]
    return r + [r[0]]


def draw(h):
    s = h.site(96)
    part = h.part
    p = []
    # East block on Johnson Street: two storeys, the entrance under its canopy; its upper storey stands a little back.
    p.append(part(ring([0, 1, 2, 20, 21, 22, 23]), 0, 7.0))
    a0, o0 = s.of(N[2])
    a1, o1 = s.of(N[0])
    p.append(part(s.box(a0 + 0.5, a1 - 0.5, o0 + 0.5, o1 - 3.0), 7.0, 8.5))
    # The low block east of the court gate.
    p.append(part(ring([2, 14, 15, 16, 17, 18, 19, 20]), 0, 4.4))
    # The north gallery range behind the court.
    p.append(part(ring([2, 3, 4, 5, 13, 14]), 0, 4.8))
    # The west gallery block, west of the gate.
    p.append(part(ring([5, 6, 7, 8, 9, 10, 11, 12, 13]), 0, 4.6))
    # Long skylight lanterns over the galleries (seen above the west block in the photograph).
    ca, co = s.of(N[12])
    wa, wo = s.of(N[7])
    p.append(part(s.box(wa + 3, ca - 2, co - 1, co + 6), 4.6, 5.8))
    na, no = s.of(N[4])
    p.append(part(s.box(na + 4, a0 - 4, no + 3, no + 8), 4.8, 6.0))
    mark = [
        "...........",
        ".......####",
        ".......####",
        ".......####",
        "....###.###",
        "###.###.###",
        "###.###.###",
        "###.###.###",
        "###.###.###",
        "###########",
        "...........",
    ]
    return {'o': [ring(OUTLINE)], 'p': p, 'v': 15, 'g': mark}
