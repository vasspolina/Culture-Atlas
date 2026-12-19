"""Deutsches Historisches Museum, Berlin: the Zeughaus on Unter den Linden (the Prussian arsenal, begun 1695 by Johann
Arnold Nering, continued by Martin Gruenberg, Andreas Schlueter and Jean de Bodt, finished 1730; burnt out in 1945 and
rebuilt 1949 to 1965), and behind it I. M. Pei's exhibition building of 2003 on Hinter dem Giesshaus.

The Zeughaus is a two-storey block on a nearly square plan, about 90 m a side, round a square court, the Schlueterhof,
about 38 m a side (both published, German Wikipedia), which Pei covered with a vaulted glass roof. Behind a balustrade
carrying statues and trophy groups the four wings have low metal roofs. The south front on Unter den Linden, the east
front on the Spree and the west front each have a central projection under a triangular pediment (published); the south
one is a portico of columns. The massing was read from two Wikimedia Commons photographs: "Zeughaus Berlin 2012.jpg"
(the south and west fronts from Unter den Linden) and "Berlin Aussicht vom Humboldt Forum asv2023-02 img03.jpg" (the
east and south fronts from above, with the wing roofs and the glass vault). Pei's building was read from "Berlin, Mitte,
Hinter dem Zeughaus, Ausstellungshalle Deutsches Historisches Museum.jpg": a stone wedge of halls, a curved glass foyer
facing the Zeughaus, and at its west end the glass cylinder of the spiral stair, which rises above the stone.

Positions: the Zeughaus square from its OpenStreetMap outline (way 15971186, simplified to its four corners); the court
centred in it. Pei's building from its OpenStreetMap parts (ways 330840124 outline, 765402474 hall, 765402475 workshop
block, 131765143 foyer and stair, 1526044314 low corner), converted into this frame. Heights: OpenStreetMap gives the
Zeughaus 17 m, the hall and workshop block 18 m, the foyer 14 m and the low corner 10 m; kept. Estimated from the
photographs (people for scale): the balustrade top at 17 m, the wing roofs rising 4.5 m behind it from 16 m, the
pediments to 21.5 m, the glass vault 6 m high from 16 m, the stair cylinder 24 m, its wide middle drum 8.5 to 14.5 m.
OpenStreetMap's own parts for the Zeughaus (a 61 m square at 10 m and a "dome" at 17 m) are left out: they match
neither the published court nor the photographs.

`along` runs east-north-east (bearing 83.7) along the front on Unter den Linden, from the south-west corner of the
Zeughaus (along = 0) to the south-east corner (along = 90); `out` runs south, so the front is at out = 0, the court
spans out = -26 to -64, the north front is at out = -90.6 and Pei's building lies at out = -98 to -149. The pin stands
just inside the south front, near its middle.
"""

BEARING = 83.66784
SW = (52.517649, 13.396374)     # the south-west corner of the Zeughaus, from the mapped outline
A0, A1, O1, O0 = 0.0, 90.3, 0.3, -90.6     # the Zeughaus square: along A0..A1, out O0 (north) .. O1 (south)
WING = 26.0                    # depth of the wings: (90 - 38) / 2
EAVE, BAL, RIDGE = 16.0, 17.0, 20.5

# Pei's building, from OpenStreetMap, in this frame.
PEI = [(43.6, -126.9), (47.9, -126.9), (47.9, -124.9), (56.3, -126.5), (56.1, -107.7), (64.6, -107.6), (64.5, -98.6),
       (47.9, -98.6), (41.3, -98.5), (41.3, -99.3), (34.5, -99.4), (27.6, -100.2), (20.7, -101.8), (13.1, -104.6),
       (12.0, -103.2), (10.2, -102.1), (8.1, -101.7), (6.2, -102.1), (4.2, -103.4), (2.9, -105.7), (2.6, -106.9),
       (2.7, -108.3), (3.1, -109.8), (4.0, -111.2), (5.2, -112.1), (7.0, -112.8), (9.3, -112.9), (10.9, -112.2),
       (13.4, -116.8), (9.8, -119.3), (5.4, -123.0), (0.4, -128.6), (11.0, -134.1), (20.1, -138.8), (26.1, -141.9),
       (40.0, -149.0), (40.1, -126.9)]
HALL = [(0.4, -128.6), (11.0, -134.1), (20.2, -129.3), (20.1, -138.8), (26.1, -141.9), (40.0, -149.0), (40.1, -126.9),
        (40.9, -108.9), (27.8, -111.2), (22.7, -112.3), (13.4, -116.8), (9.8, -119.3), (5.4, -123.0)]
NOTCH = [(11.0, -134.1), (20.1, -138.8), (20.2, -129.3)]
WORKSHOP = [(47.9, -124.9), (56.3, -126.5), (56.1, -107.7), (64.6, -107.6), (64.5, -98.6), (47.9, -98.6)]
FOYER = [(40.9, -108.9), (40.1, -126.9), (47.9, -126.9), (47.9, -98.6), (41.3, -98.5), (41.3, -99.3), (34.5, -99.4),
         (27.6, -100.2), (20.7, -101.8), (13.1, -104.6), (10.9, -107.3), (10.9, -112.2), (13.4, -116.8),
         (22.7, -112.3), (27.8, -111.2)]
STAIR = (6.8, -107.3)          # centre of the stair cylinder


def draw(h):
    s = h.site(BEARING, *SW)
    part = h.part
    p = []
    # The Zeughaus: the four wings to the top of the balustrade, the south and north ones full length.
    p.append(part(s.box(A0, A1, O1 - WING, O1), 0, BAL))
    p.append(part(s.box(A0, A1, O0, O0 + WING), 0, BAL))
    p.append(part(s.box(A0, A0 + WING, O0 + WING, O1 - WING), 0, BAL))
    p.append(part(s.box(A1 - WING, A1, O0 + WING, O1 - WING), 0, BAL))
    # Their low metal roofs behind the balustrade.
    i = 1.2
    p.append(part(s.box(A0 + i, A1 - i, O1 - WING + i, O1 - i), EAVE, RIDGE, RIDGE - EAVE, 'hipped'))
    p.append(part(s.box(A0 + i, A1 - i, O0 + i, O0 + WING - i), EAVE, RIDGE, RIDGE - EAVE, 'hipped'))
    p.append(part(s.box(A0 + i, A0 + WING - i, O0 + WING - 6, O1 - WING + 6), EAVE, RIDGE, RIDGE - EAVE, 'gabled'))
    p.append(part(s.box(A1 - WING + i, A1 - i, O0 + WING - 6, O1 - WING + 6), EAVE, RIDGE, RIDGE - EAVE, 'gabled'))
    # The central projections under their pediments: the portico on Unter den Linden, and the east and west fronts.
    # Each runs the depth of its wing, so that the pediment faces outwards.
    mid_a, mid_o = (A0 + A1) / 2, (O0 + O1) / 2
    p.append(part(s.box(mid_a - 11, mid_a + 11, O1 - WING, O1 + 1.2), 0, BAL + 0.5))
    p.append(part(s.box(mid_a - 11, mid_a + 11, O1 - WING, O1 + 1.2), BAL + 0.5, 21.5, 4.0, 'gabled'))
    for a0, a1 in ((A0 - 1.5, A0 + WING), (A1 - WING, A1 + 1.5)):
        p.append(part(s.box(a0, a1, mid_o - 9, mid_o + 9), 0, BAL + 0.5))
        p.append(part(s.box(a0, a1, mid_o - 9, mid_o + 9), BAL + 0.5, 21.5, 4.0, 'gabled'))
    # Pei's glass vault over the Schlueterhof.
    p.append(part(s.box(A0 + WING, A1 - WING, O0 + WING, O1 - WING), EAVE, EAVE + 6.0, 6.0, 'dome'))
    # Pei's building: the stone wedge of halls, the low corner, the workshop block, the curved glass foyer.
    p.append(part(s.ring(HALL), 0, 18.0))
    p.append(part(s.ring(NOTCH), 0, 10.0))
    p.append(part(s.ring(WORKSHOP), 0, 18.0))
    p.append(part(s.ring(FOYER), 0, 14.0))
    # The spiral stair: a glass cylinder, its wide drum swinging out towards the foyer, and the slimmer top.
    p.append(part(s.circle(*STAIR, 5.4, 32), 0, 8.5))
    p.append(part(s.circle(STAIR[0] + 1.5, STAIR[1] + 0.6, 7.6, 32), 8.5, 14.5))
    p.append(part(s.circle(*STAIR, 4.6, 32), 14.5, 24.0))
    return {
        'o': [s.box(A0, A1, O0, O1), s.ring(PEI)],
        'p': p,
        'v': 335,
        'g': ['#...#.#...#',
              '....###....',
              '...#####...',
              '###########',
              '#.#.#.#.#.#',
              '###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '###########'],
    }
