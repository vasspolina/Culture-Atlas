"""Atelier Volten, the former studio and home of the sculptor André Volten, Asterdwarsweg 10, Amsterdam-Noord: the
Poortgebouw (gate building) of Asterdorp, the walled social-housing village of 1927 by Johannes Hendrik Mulder Jr.
The rest of the village was demolished; the gate building survives as a municipal monument and is the only building
the record stands for.

Sources. OpenStreetMap way 280643126 (name Poortgebouw, wikidata Q23636089, BAG 0363100012126313, height 8.5 m from
3DBAG): a rectangle 20.0 m by 6.5 m whose long sides run at bearing 52.6 degrees; the BAG address node for
Asterdwarsweg 10 lies inside it. Kept as it is. Photographs seen: Wikimedia Commons "Asterdorp Amsterdam.jpg" and
"Amsterdam-poortgebouw Asterdorp.jpg", both of the north-west front on Asterdwarsweg: a white rendered two-storey box
with a flat roof, a long ribbon of upper windows under a thin projecting canopy, and a flat canopy over the
ground-floor entrance. Published: the 8.5 m height (3DBAG) and the footprint (BAG). Estimated from the photographs:
the canopies' lengths and heights (upper one at about 7 m, along 3.5 to 18 m; entrance one at about 3.9 m, along 8.5
to 16.5 m), each taken as 0.5 m deep.

`along` runs north-east along the south-east side from the building's south corner (lat 52.3925086, lon 4.9039178);
`out` runs south-east, so the building lies at negative `out` and its street front is at `out` -6.5.
"""


def draw(h):
    s = h.site(52.6, 52.3925086, 4.9039178)
    part = h.part
    L, W = 20.0, 6.5
    p = [
        # the two-storey white block, flat roof
        part(s.box(0, L, -W, 0), 0, 8.5),
        # canopy over the ribbon of upper windows on the street front
        part(s.box(3.5, 18, -W - 0.5, -W), 6.8, 7.05),
        # canopy over the entrance
        part(s.box(8.5, 16.5, -W - 0.5, -W), 3.75, 3.95),
    ]
    o = s.box(0, L, -W, 0)
    mark = [
        '...........',
        '...........',
        '...........',
        '###########',
        '#.........#',
        '#########.#',
        '#.#.#.#.#.#',
        '#.........#',
        '#######...#',
        '#..#..#..##',
        '####..#####',
    ]
    return {'o': [o], 'p': p, 'v': 143, 'g': mark}
