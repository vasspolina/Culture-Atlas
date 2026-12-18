"""LE 18, 18 Derb el Ferrane, Riad Laarous, Marrakech medina (an independent art space and residency since 2013, in a
traditional courtyard house; architect and date of the house not published).

Where it stands: OpenStreetMap has a node "Le 18" (node 4568601089: 18 Derb El Ferrane, with the space's phone and
e-mail) at 31.633952, -7.989642, and Google's listing "LE 18, derb el ferrane" (via Wanderlog) is 11 m west of it,
at 31.633957, -7.989757. Both fall in the house OpenStreetMap maps as way 1244694458, a block of about 11 by 11.7 m on
the north side of the short dead-end lane (way 480379360) that runs east off the north-south derb; its neighbour to the
east is Riad Chafia, 15 Derb El Farrane. The record's pin (31.631, -7.989) is rounded and lies about 330 m south, in
the middle of the medina; the house is drawn where it stands.

Sources: the OpenStreetMap node and outline; the Esri satellite view (a flat roof terrace, as all the houses round it;
too coarse to show the courtyard); e-flux (Jamila Moroder, 2022) and the record for rooms round a courtyard open to
the sky; a photograph caption on Contemporary And showing the central space seen from the first floor, and visitors'
mentions of the roof terrace. No published dimensions. Estimated: everything in metres apart from the outline. Two
storeys round the courtyard to a roof terrace at 8 m, with a parapet to 9 m; the courtyard about 4.4 by 4.2 m in the
middle of the house (its place in the plan is assumed, as in most small medina houses).

`along` runs east along the lane the door opens on (bearing 86.5, the line of the mapped outline); `out` runs south.
The house lies between along = 0 and 11 and out = 0 (its north wall) and 11.7 (its front on the lane).
"""

NW = [-7.9897271, 31.6340236]


def draw(h):
    s = h.site(86.5, NW[1], NW[0])
    part = h.part
    corners = [[-7.9897271, 31.6340236], [-7.9896115, 31.6340297], [-7.9896038, 31.6339248], [-7.9897194, 31.6339186]]
    ring = s.ring([s.of(c) for c in corners])
    (a0, o0), (a1, _), (_, o1) = s.of(corners[0]), s.of(corners[1]), s.of(corners[2])
    A0, A1 = a0, a1                      # about 0 and 11
    O0, O1 = o0, o1                      # about 0 and 11.7
    ca0, ca1 = (A0 + A1) / 2 - 2.2, (A0 + A1) / 2 + 2.2     # the courtyard, open to the sky
    co0, co1 = (O0 + O1) / 2 - 2.1, (O0 + O1) / 2 + 2.1
    roof, top = 8.0, 9.0
    p = []
    # The four ranges of rooms, two storeys, round the courtyard.
    p.append(part(s.box(A0, A1, O0, co0), 0, roof))      # north range
    p.append(part(s.box(A0, A1, co1, O1), 0, roof))      # south range, on the lane
    p.append(part(s.box(A0, ca0, co0, co1), 0, roof))    # west range
    p.append(part(s.box(ca1, A1, co0, co1), 0, roof))    # east range
    # The parapet round the roof terrace, outside and round the courtyard.
    t = 0.35
    for box in ((A0, A1, O0, O0 + t), (A0, A1, O1 - t, O1), (A0, A0 + t, O0, O1), (A1 - t, A1, O0, O1),
                (ca0 - t, ca1 + t, co0 - t, co0), (ca0 - t, ca1 + t, co1, co1 + t),
                (ca0 - t, ca0, co0, co1), (ca1, ca1 + t, co0, co1)):
        p.append(part(s.box(*box), roof, top))
    return {
        'o': [ring],
        'p': p,
        'v': 20,
        'g': [
            '#########',
            '#########',
            '##.....##',
            '##.....##',
            '##.....##',
            '##.....##',
            '##.....##',
            '#########',
            '#########',
        ],
    }
