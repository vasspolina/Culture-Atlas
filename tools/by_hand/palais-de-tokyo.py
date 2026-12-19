"""Palais de Tokyo, the west wing of the palace of the same name, 13 avenue du President-Wilson (Jean-Claude Dondel,
Andre Aubert, Paul Viard and Marcel Dastugue, built 1934 to 1937 for the Exposition internationale; stripped back
inside as a contemporary art centre by Lacaton & Vassal, 2001 and 2012).

The palace is two wings on a slope above the Seine, joined at the top by a peristyle that wraps the upper court on
three sides; from the court, terraces and stairs step down past a pool to the avenue de New-York and the river. The art
centre holds the west wing; the Musee d'Art Moderne de Paris holds the east one (tools/by_hand/musee-d-art-moderne-de-
paris.py), and this file uses the same frame, the same levels and the same middle line, so the two halves meet.
OpenStreetMap outlines the wing well and maps its roof lights as parts, but stands everything at one height of 14 m,
the height of the front on the avenue du President-Wilson only. The massing was read from two views from the top of
the Eiffel Tower (Wikimedia Commons, "Palais de Tokyo @ Summit @ Eiffel Tower @ Paris (34392802824).jpg" and
"Palais de Tokyo.jpg"): a long hall with rows of glazed roof lights along the rue de la Manutention, a band at the
cornice along the avenue du President-Wilson and the court, square pavilions with glass roofs stepping down towards
the river, and in front of them the lower front block on the river, which turns a quarter circle at the south-east
corner and runs up the court side to the peristyle, with a glazed band on its roof.

Published: the 12 m fall of the site from the avenue du President-Wilson to the Seine side. All heights are measured
from the avenue de New-York, the low side, so the upper court stands at about 12 m. Plan positions come from the
mapped outline (simplified: the pilasters on the court side left out) and its roof lights; the wing mirrors the east
one about the middle line closely (the court walls, the curve, the corner piers), and the peristyle's west arm and
its columns are placed by that mirror. Estimated, as for the east wing: columns 12 m, peristyle and main cornice
25.5 m, the front block 20 m. Estimated from the photographs: the pavilions at 25, 24 and 23 m, stepping down to the
river, each with a glass roof 1.5 m high; the roof lights of the hall and of the cornice band at the heights
OpenStreetMap gives them, set on the cornice.

`along` runs east-north-east (bearing 72), parallel to the avenue de New-York and square to the palace's axis; `out`
runs south-south-east, down the slope towards the Seine, so the avenue du President-Wilson is at out = -62 to -75 and
the river front at out = 44.6. The origin is the one of the east wing's file; the palace's middle line is at
along = -53.3, the court wall of this wing at along = -72 and the rue de la Manutention at along = -126.5. The pin
stands on the front to the avenue du President-Wilson.
"""

MID = -53.3          # the palace's middle line, between the two wings
COURT = 12.0         # the upper court, under the peristyle
TERRACE = 6.0        # the pool terrace
CORNICE = 25.5       # the peristyle's top and the main cornice
FRONT = 20.0         # the front block on the river side


def draw(h):
    s = h.site(72, 48.86431, 2.29786)
    part = h.part
    outline = s.ring([
        (-73.3, -62.5), (-126.1, -75.0), (-126.7, 44.6), (-100.5, 44.7), (-95.7, 44.0), (-92.4, 42.8), (-89.3, 40.9),
        (-85.5, 37.1), (-83.7, 34.0), (-82.4, 30.7), (-81.9, 27.2), (-81.8, -5.6), (-71.9, -5.6), (-72.0, -37.8),
        (-66.5, -37.9), (-66.7, -41.7), (-62.5, -41.6), (-62.4, -47.4), (-66.0, -49.7), (-63.7, -53.2), (-67.0, -55.2),
        (-70.5, -58.6)])
    p = []
    # The terraces, this wing's half: the pool terrace and the upper court, from the middle line.
    p.append(part(s.box(-81.8, MID, -1.5, 45.0), 0, TERRACE))
    p.append(part(s.box(-72.0, MID, -47.5, -1.5), 0, COURT))
    # The wing to the front block's cornice, on the whole outline.
    p.append(part(outline, 0, FRONT))
    # To the main cornice: the band along the avenue du President-Wilson and the court, and the hall along the rue de
    # la Manutention down to the front block.
    p.append(part(s.ring([
        (-73.3, -62.5), (-126.1, -75.0), (-126.6, 31.0), (-107.2, 31.0), (-107.0, -5.6), (-71.9, -5.6), (-72.0, -37.8),
        (-66.5, -37.9), (-66.7, -41.7), (-62.5, -41.6), (-62.4, -47.4), (-66.0, -49.7), (-63.7, -53.2),
        (-67.0, -55.2), (-70.5, -58.6)]), FRONT, CORNICE))
    # The hall's rows of glazed roof lights (as mapped).
    for a0, a1, o0, o1, r in ((-126.0, -107.5, -53.6, -42.0, 3.5), (-123.6, -107.0, -41.3, -29.3, 3.6),
                              (-125.8, -114.6, -28.8, -17.7, 3.3), (-123.6, -107.0, -16.4, -4.4, 3.6),
                              (-123.8, -107.0, 8.4, 20.5, 3.6), (-125.8, -107.4, 20.8, 30.6, 3.1)):
        p.append(part(s.box(a0, a1, o0, o1), CORNICE, CORNICE + r, r, 'hipped'))
    # The glass roofs of the galleries along the court, and a small one by the avenue.
    p.append(part(s.box(-96.7, -83.8, -37.2, -8.5), CORNICE, CORNICE + 3.0, 3.0, 'hipped'))
    p.append(part(s.box(-83.2, -73.9, -37.7, -12.3), CORNICE, CORNICE + 2.8, 2.8, 'hipped'))
    p.append(part(s.box(-95.3, -92.0, -54.7, -41.7), CORNICE, CORNICE + 1.5, 1.5, 'hipped'))
    # The round glazed drum at the corner by the peristyle on the avenue du President-Wilson.
    p.append(part(s.circle(-75.0, -55.0, 4.1, 24), CORNICE, CORNICE + 3.0, 1.8, 'dome'))
    # The pavilions between the hall and the front block, stepping down towards the river, each under a glass roof.
    for a0, a1, o0, o1, top in ((-106.5, -91.5, -5.0, 8.5, 25.0), (-106.5, -92.0, 9.5, 22.5, 24.0),
                                (-106.5, -96.0, 23.5, 34.0, 23.0)):
        p.append(part(s.box(a0, a1, o0, o1), FRONT, top))
        p.append(part(s.box(a0 + 2.5, a1 - 2.5, o0 + 2.5, o1 - 2.5), top, top + 1.5, 1.5, 'pyramidal'))
    # The glazed band on the front block's roof, along the court, round the curve and along the river.
    p.append(part(s.ring([(-86.3, -2.5), (-90.8, -2.6), (-90.9, 29.1), (-91.7, 31.8), (-93.1, 33.8), (-95.3, 35.9),
                          (-97.8, 37.0), (-100.5, 37.4), (-123.2, 37.3), (-123.2, 41.9), (-100.5, 41.9),
                          (-96.5, 41.3), (-92.9, 39.7), (-89.7, 37.1), (-87.5, 33.7), (-86.3, 29.7)]),
                  FRONT, FRONT + 1.2, 1.2, 'hipped'))
    # The peristyle's west arm and its half of the north arm: the roof slab and the columns.
    p.append(part(s.box(-72.0, -66.6, -37.6, -9.3), COURT + 12.0, CORNICE))
    p.append(part(s.box(-72.0, MID, -47.5, -33.5), COURT + 12.0, CORNICE))
    columns = [(-67.1, o) for o in (-34.2, -30.1, -26.0, -21.9, -18.0, -13.9, -9.8)]
    columns += [(a, -34.2) for a in (-63.2, -59.3, -55.4)]
    columns += [(-55.7, -47.0), (-59.3, -46.8), (-63.0, -46.7)]
    for a, o in columns:
        p.append(part(s.circle(a, o, 0.5, 8), COURT, COURT + 12.0))
    # Its mark: the tall hall at the left, the peristyle, the terraces stepping down to the river.
    mark = ['##.........',
            '###########',
            '###.#.#.#.#',
            '###.#.#.#.#',
            '###.#.#.#.#',
            '###.#.#.#.#',
            '###########',
            '.#########.',
            '..#######..']
    # Seen as from the Eiffel Tower, looking north-north-east across the river at the curve and the stepped pavilions.
    return {'o': [outline], 'p': p, 'v': 21, 'g': mark}
