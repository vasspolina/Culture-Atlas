"""Qatar Museums, Doha: the authority's head office, the QM Tower on Al Meena Street (Old Salata), two office slabs
side by side, Qatar Museums Tower 1 and Qatar Museums Tower 2.

Qatar Museums is an organisation (it runs the Museum of Islamic Art, the National Museum, Mathaf and others). Its
published mailing address is the QM Tower, Al Meena Street, P.O. Box 2777 (qm.org.qa, e-flux directory). OpenStreetMap
names the two slabs "Qatar Museums Tower 1" (way 878940756) and "Qatar Museums Tower 2" (way 878940755), both tagged as
government offices with the QM telephone number and website, so both are drawn. The record's pin (25.286853,
51.54945) falls inside the National Museum of Qatar, about 330 m east-south-east of the towers; the drawing stands
where the towers are, around 25.28862, 51.54615.

Sources: OpenStreetMap for both footprints (kept as mapped: 35 x 19 m and 32 x 16 m, long sides on bearing 71, about
10 m apart) and for the height (14 levels, 60 m, OpenStreetMap; an office listing gives 16 floors); the photograph
"Qatar Museums Authority.jpg" (Wikimedia Commons, 2011, taken at 25.28883, 51.54550), which shows the north-west front
of Tower 1: a blue glass curtain wall over a pale stone base about two storeys high with a flat entrance canopy;
Esri World Imagery, which shows both as flat-roofed slabs with plant on the roof, in a row of similar towers.
Estimated: the stone base at 8 m, the curtain wall to 56 m, a roof plant block set in from the edges to 60 m, the
canopy at 4.5 to 5 m. That Tower 2 has the same base and glass as Tower 1 is assumed: no photograph of it was seen.

`along` runs with the long sides (bearing 71, east-north-east), `out` square to it toward bearing 161 (south-south-
east), from the middle of Tower 1. The entrance front faces north-north-west, onto the street; the camera looks
south-south-east at it.
"""

T1 = [[51.545808, 25.288447], [51.545746, 25.28861], [51.546076, 25.288713], [51.546138, 25.28855], [51.545808, 25.288447]]
T2 = [[51.546234, 25.288587], [51.546182, 25.288721], [51.546482, 25.288817], [51.546534, 25.288682], [51.546234, 25.288587]]


def draw(h):
    s = h.site(71, 25.28858, 51.545942)
    part = h.part
    p = []
    for ring in (T1, T2):
        pts = [s.of(q) for q in ring[:-1]]
        a0, a1 = min(x[0] for x in pts), max(x[0] for x in pts)
        o0, o1 = min(x[1] for x in pts), max(x[1] for x in pts)
        p.append(part(ring, 0, 8.0))                                        # stone base
        p.append(part(ring, 8.0, 56.0))                                     # glass curtain wall
        p.append(part(s.box(a0 + 5, a1 - 5, o0 + 4, o1 - 4), 56.0, 60.0))   # roof plant
        p.append(part(s.box(a0 + 1, a0 + 4, o0 + 6, o1 - 6), 56.0, 58.5))   # stair and lift cores on the roof
        p.append(part(s.box(a1 - 4, a1 - 1, o0 + 6, o1 - 6), 56.0, 58.5))
        # the entrance canopy, on the north-north-west front (the low `out` side)
        am = (a0 + a1) / 2
        p.append(part(s.box(am - 9, am + 9, o0 - 4, o0), 4.5, 5.0))
    return {
        'o': [T1, T2],
        'p': p,
        'v': 161,
        'g': [
            '...........',
            '.###...###.',
            '.###...###.',
            '.#.#...#.#.',
            '.###...###.',
            '.#.#...#.#.',
            '.###...###.',
            '.#.#...#.#.',
            '.###...###.',
            '#####.#####',
            '.#.#...#.#.',
        ],
    }
