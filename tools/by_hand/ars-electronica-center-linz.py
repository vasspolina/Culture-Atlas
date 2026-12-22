"""Ars Electronica Center, Ars-Electronica-Strasse 1, Linz-Urfahr, on the north bank of the Danube at the head of the
Nibelungenbruecke (first building 1996; rebuilt and extended by Treusch architecture, Vienna, competition 2006,
opened 2 January 2009).

The 2009 scheme set a new glass block beside the 1996 building on the Hauptstrasse and wrapped both in one double
glass skin of about 1,100 panes (each about 3.60 by 1.15 m, published), lit by LEDs at night, so that from the river
they read as one glass cube. East of the cube a plaza runs along the Danube over the underground exhibition halls; at
its east end it rises again as a wedge of seating steps over a low glass hall, ending in a two-storey block by the
Urfahr parish church. Sources: German Wikipedia (plaza, steps, one skin for both buildings), the architects' data
(3,336 m2 built area, 10,557 m2 gross floor area, published), OpenStreetMap (outline, six levels, the wedge and the
east block as parts), and the photograph "Linz Ars Electronica Center-01.jpg" (Wikimedia Commons, from the
Nibelungenbruecke), which shows the cube's flat top, its west face leaning out as it rises, and the stepped wedge.

Plan positions are the mapped ones, which match the photograph: the cube is very nearly a 34 by 34 m square. The
cube's height, 25 m, is estimated from the photograph (its face against its 34 m width, the Danube front standing a
few metres below the plaza); the lean of the west face, about 3 m over the height, is estimated too. The wedge
(8.7 m, rising to the east) and the east block (6.4 m) keep the heights OpenStreetMap gives; the plaza is a thin slab.

`along` runs east-north-east (bearing 63.7) with the Danube front of the cube; `out` runs south-south-east towards
the river. The origin is the cube's south-west corner by the bridge, so the cube spans along 0 to 34.5 and out -33.8
to 0, and the Hauptstrasse front is at out = -33.8. The pin stands on the cube.
"""


def draw(h):
    s = h.site(63.7, 48.309545, 14.284247)
    part = h.part
    outline = s.ring([
        (34.9, -33.8), (-0.1, -33.7), (0.0, 0.0), (34.1, -0.1), (74.1, -15.4), (85.0, -19.6), (84.1, -21.5),
        (93.4, -25.0), (115.2, -33.1), (108.4, -48.0), (93.5, -45.2), (74.0, -41.4), (36.9, -34.2)])
    p = []
    # The glass cube, old and new buildings under one skin; the west face (along 0) leans out as it rises.
    top = 25.0
    steps = 5
    for i in range(steps):
        lo, hi = top * i / steps, top * (i + 1) / steps
        lean = 3.0 * (i + 0.5) / steps
        p.append(part(s.ring([(-lean, 0.0), (34.1, -0.1), (34.9, -33.8), (-0.1 - lean, -33.7)]), lo, hi))
    # The plaza over the underground halls, from the cube to the wedge.
    p.append(part(s.ring([(34.9, -33.8), (34.7, -24.8), (34.2, -4.3), (34.1, -0.1), (74.1, -15.4), (85.0, -19.6),
                          (84.1, -21.5), (74.1, -18.3), (74.0, -41.4), (36.9, -34.2)]), 0, 0.3))
    # The wedge of seating steps over the glass hall, rising to the east.
    wedge = s.ring([(84.1, -21.5), (93.4, -25.0), (93.5, -45.2), (74.0, -41.4), (74.1, -18.3)])
    q = part(wedge, 0, 8.7, 6.4, 'skillion')
    q[5] = 225    # roof direction as mapped (SW): the slope faces south-west, the high side north-east
    p.append(q)
    # The two-storey block at the east end, a terrace on its roof.
    p.append(part(s.ring([(93.5, -45.2), (93.4, -25.0), (115.2, -33.1), (108.4, -48.0)]), 0, 6.4))
    return {
        'o': [outline],
        'p': p,
        'v': 10,
        'g': [
            '#####......',
            '#####......',
            '.####......',
            '.####......',
            '.####......',
            '.####....##',
            '.####..####',
            '###########',
        ],
    }
