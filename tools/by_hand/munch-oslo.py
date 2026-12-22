"""MUNCH (the Munch Museum), Edvard Munchs plass 1, Bjørvika, Oslo (estudio Herreros, Juan Herreros and Jens
Richter; competition 2009, opened 22 October 2021).

A slab tower of thirteen floors clad in perforated, corrugated aluminium, standing on the Bjørvika waterfront with its
long sides to the east and west and its narrow end to the fjord. Above about two thirds of its height the upper floors
lean out westward, toward the Opera and the city centre, as one block whose west face is glazed; at its foot a low
podium wraps the tower on the west (along the Bjørvika basin, the entrance side) and on the north.

Sources: OpenStreetMap way 545260792 (Munchmuseet, wikidata Q844926) and its building parts 995726956 (podium, 13 m),
727490336 (tower, 37 m), 995726957 (37 to 50 m) and 995726958 (50 to 57 m), kept here as rings and positions
(assets/buildings/munch-oslo.json held them before this file); the museum's own page (60 m) and Dezeen (57.4 m above
the shore); Wikimedia Commons photographs "New Munch Museum in Bjørvika seen from south.jpg" (the narrow south end,
the lean to the west) and "MUNCH Museum from the opera rooftop.jpg" (the broad west face, the leaning glazed top and
the podium with the MUNCH sign on its north end).

Published: height about 57 to 60 m (57 m kept, as mapped and per Dezeen), thirteen floors. From the mapped parts:
the tower's plan, about 66 by 24 m, the podium's outline and 13 m height, and the lean beginning at 37 m and reaching
about 7.5 m westward at the top. Estimated: the lean is drawn as a straight slope from 37 to 57 m in five steps of
4 m (OpenStreetMap gives it as two blocks), and the top floor as flat.

`along` runs with the tower's long axis, bearing 25 (north-north-east), from the fjord end (along -32.5) to the north
end (33.7); `out` runs to its right, east-south-east: the tower's west face is at out = 0, its east face at 23.7, and
the lean goes toward negative out. The podium reaches out to about -29 on the basin side and along to 54.5 at the
north. The pin stands on the podium, just west of the tower.
"""

TOWER = 37.0     # the straight shaft, as mapped
TOP = 57.0       # roof, as mapped (Dezeen: 57.4 m)
LEAN = 7.5       # westward shift of the top, as mapped
PODIUM = 13.0


def draw(h):
    s = h.site(25, 59.905624, 10.755155)
    part = h.part
    p = []
    # The podium, wrapping the tower on the basin side and the north end (the mapped ring).
    p.append(part(s.ring([(54.5, -29.0), (53.8, 23.9), (33.5, 23.7), (33.7, 0.0), (-32.5, -0.9), (-32.5, 4.7),
                          (-38.3, 4.6), (-37.1, -21.1)]), 0, PODIUM))
    # The tower's straight shaft.
    p.append(part(s.box(-32.5, 33.7, 0.0, 23.7), 0, TOWER))
    # The upper floors leaning west, stepped.
    n = 5
    for i in range(n):
        lo = TOWER + (TOP - TOWER) * i / n
        hi = TOWER + (TOP - TOWER) * (i + 1) / n
        d = LEAN * (i + 1) / n
        p.append(part(s.box(-32.5, 33.7, -d, 23.7 - d), lo, hi))
    outline = s.ring([(54.5, -29.0), (53.8, 23.9), (-32.6, 23.7), (-32.5, 4.7), (-38.3, 4.6), (-37.1, -21.1)])
    return {
        'o': [outline],
        'p': p,
        'v': 115,
        'g': [
            '.#######...',
            '..#######..',
            '...######..',
            '...######..',
            '...######..',
            '...######..',
            '...######..',
            '...######..',
            '#########..',
            '#########..',
        ],
    }
