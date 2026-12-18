"""Musee d'Art Moderne de Paris, the east wing of the Palais de Tokyo, 11 avenue du President-Wilson (Jean-Claude
Dondel, Andre Aubert, Paul Viard and Marcel Dastugue, built 1934 to 1937 for the Exposition internationale).

The palace is two wings on a slope above the Seine, joined at the top by a peristyle that wraps the upper court on
three sides; from the court, terraces and stairs step down past a pool to the avenue de New-York and the river. The
museum holds the east wing. OpenStreetMap outlines the wing well (way 79219308, named, read 18 Dec 2026) and maps its
roof lights as parts, but stands everything at one height of 14 m, which is the height of the front on the avenue du
President-Wilson only. The massing here was read from two views from the top of the Eiffel Tower (Wikimedia Commons,
"Palais de Tokyo @ Summit @ Eiffel Tower @ Paris (34392802824).jpg" and "Palais de Tokyo.jpg"), a view from the court
past Drivier's reclining muse ("Musee d'Art moderne de la Ville de Paris.jpg"), a view along the avenue de New-York
and one from the upper court to the river at night.

Published: the 12 m fall of the site from the avenue du President-Wilson to the Seine side (a French Wikipedia mirror
on Geneawiki; a terrain model gives about the same). All heights here are measured from the avenue de New-York, the low
side, so the upper court and the avenue du President-Wilson stand at about 12 m. Plan positions come from the mapped
outline, its parts and its columns (1 m thick, 4.1 m apart). Estimated from the aerial view, scaled by the column
spacing: the columns 12 m, the entablature 1.5 m, so the peristyle and the main cornice at 25.5 m (13.5 m above the
upper court, which matches the mapped 14 m on the avenue du President-Wilson); the front block on the river side and
round the curved south-west corner 14 m above the pool terrace, which stands about 6 m above the avenue de New-York, so
20 m; the long north gallery with its rounded east end 3 m of wall and 2.5 m of roof above the cornice; the roof lights
1.5 to 4 m. The pool terrace's edge is the mapped terrace wall; the peristyle is drawn as far as the palace's middle
line, where the Palais de Tokyo's half begins.

`along` runs east-north-east (bearing 72), parallel to the avenue de New-York and square to the palace's axis; `out`
runs south-south-east, down the slope towards the Seine, so the avenue du President-Wilson is at out = -40 to -51 and
the river front at out = 44.6. The origin is the pin; the east arm of the peristyle stands at along = -39.5, and the
palace's middle line is at along = -53.3.
"""

MID = -53.3          # the palace's middle line, between the two wings
COURT = 12.0         # the upper court, under the peristyle
TERRACE = 6.0        # the pool terrace and the walk along the river front
CORNICE = 25.5       # the peristyle's top and the main cornice
FRONT = 20.0         # the front block on the river side


def draw(h):
    s = h.site(72, 48.86431, 2.29786)
    part = h.part
    outline = s.ring([
        (-29.3, -50.2), (-31.7, -48.9), (-34.4, -48.3), (-36.6, -48.0), (-36.6, -47.2), (-39.0, -46.9), (-39.6, -47.7),
        (-40.5, -47.6), (-39.8, -43.5), (-43.8, -43.1), (-43.8, -41.8), (-39.6, -41.7), (-39.5, -37.6), (-34.8, -37.6),
        (-34.7, -5.3), (-25.1, -5.4), (-25.0, 27.9), (-24.3, 31.3), (-23.0, 34.6), (-20.5, 38.3), (-17.3, 41.2),
        (-14.3, 42.9), (-12.7, 43.6), (-9.2, 44.4), (-7.5, 44.6), (19.9, 44.5), (19.9, 41.1), (30.9, 41.1),
        (31.8, 39.3), (33.2, 37.2), (35.1, 35.4), (36.3, 34.7), (34.2, 24.3), (37.4, 23.7), (28.4, -22.8),
        (25.4, -38.4), (20.7, -39.8), (-26.3, -51.1), (-27.7, -51.4)])
    p = []
    # The terraces: the pool terrace with the walk on the river front, and the upper court, to the middle line.
    p.append(part(s.ring([(MID, -1.5), (-25.0, -1.5), (41.5, 24.0), (42.7, 29.5), (44.6, 37.7), (39.9, 43.0),
                          (35.5, 48.0), (24.3, 48.3), (21.9, 50.4), (19.6, 52.8), (-23.8, 52.4), (-33.0, 42.8),
                          (-33.0, 45.0), (MID, 45.0)]), 0, TERRACE))
    p.append(part(s.box(MID, -34.8, -47.5, -1.5), 0, COURT))
    # The wing to the front block's cornice, on the whole mapped outline.
    p.append([[outline], 0, FRONT, 0, '', None, 0])
    # Above it, everything but the front block (the strip on the court and the band round the curve and along the
    # river) rises to the main cornice; the step follows the curve of the inner wall.
    p.append(part(s.ring([
        (-34.8, -5.3), (-34.8, -37.6), (-39.5, -37.6), (-39.6, -41.7), (-39.8, -43.5), (-40.5, -47.6), (-39.0, -46.9),
        (-36.6, -47.2), (-34.4, -48.3), (-31.7, -48.9), (-29.3, -50.2), (-27.7, -51.4), (-26.3, -51.1), (20.7, -39.8),
        (25.4, -38.4), (28.4, -22.8), (37.4, 23.7), (34.2, 24.3), (16.6, 24.3), (16.6, 37.3), (-6.1, 37.4),
        (-8.8, 37.0), (-11.3, 35.9), (-13.5, 33.8), (-14.9, 31.8), (-15.7, 29.1), (-15.7, -5.3)]), FRONT, CORNICE))
    # The glazed band on the front block's roof, round the curve.
    p.append(part(s.ring([(-20.3, -2.5), (-15.8, -2.6), (-15.7, 29.1), (-14.9, 31.8), (-13.5, 33.8), (-11.3, 35.9),
                          (-8.8, 37.0), (-6.1, 37.4), (16.6, 37.3), (16.6, 41.9), (-6.1, 41.9), (-10.1, 41.3),
                          (-13.7, 39.7), (-16.9, 37.1), (-19.1, 33.7), (-20.3, 29.7)]), FRONT, FRONT + 1.2, 1.2, 'hipped'))
    # The peristyle's east arm and its half of the north arm: the roof slab and the columns.
    p.append(part(s.box(-40.0, -34.8, -37.6, -9.3), COURT + 12.0, CORNICE))
    p.append(part(s.box(MID, -34.8, -47.5, -33.5), COURT + 12.0, CORNICE))
    columns = [(-39.5, o) for o in (-34.2, -30.1, -26.0, -21.9, -18.0, -13.9, -9.8)]
    columns += [(a, -34.2) for a in (-43.4, -47.3, -51.2)]
    columns += [(-50.9, -47.0), (-47.3, -46.8), (-43.6, -46.7)]
    for a, o in columns:
        p.append(part(s.circle(a, o, 0.5, 8), COURT, COURT + 12.0))
    # The long north gallery behind the avenue du President-Wilson front: a ridge running east, narrowing in steps
    # to a rounded end.
    for a0, a1, o0, o1 in ((-8.2, -0.9, -34.1, -11.8), (-0.9, 6.2, -32.3, -13.6), (6.2, 13.3, -30.6, -15.3),
                           (13.3, 16.8, -27.8, -18.1)):
        p.append([[s.box(a0, a1, o0, o1)], CORNICE, CORNICE + 5.5, 2.5, 'gabled', None, 1])
    p.append(part(s.ring([(16.8, -27.8), (18.4, -27.6), (19.9, -26.8), (21.2, -25.2), (21.6, -23.6), (21.5, -21.8),
                          (20.8, -20.3), (19.3, -18.8), (17.7, -18.2), (16.7, -18.1)]), CORNICE, CORNICE + 5.0, 2.0,
                  'hipped'))
    # The glass roofs of the galleries behind the peristyle.
    p.append(part(s.box(-34.2, -25.4, -37.7, -12.4), CORNICE, CORNICE + 1.5, 1.5, 'hipped'))
    p.append(part(s.box(-23.7, -12.3, -36.5, -9.8), CORNICE, CORNICE + 1.5, 1.5, 'hipped'))
    # The two raised lanterns over the middle of the wing.
    p.append(part(s.box(-0.7, 15.1, 8.4, 20.1), CORNICE, CORNICE + 4.0, 1.5, 'hipped'))
    p.append(part(s.box(-0.7, 19.1, 20.6, 30.3), CORNICE, CORNICE + 4.0, 1.5, 'hipped'))
    # The round stair drums: one in the corner by the peristyle on the avenue du President-Wilson, one at the
    # south-east corner.
    p.append(part(s.circle(-30.6, -44.3, 4.2, 24), CORNICE, CORNICE + 3.0, 1.8, 'dome'))
    p.append(part(s.circle(28.2, 34.5, 4.1, 24), FRONT, FRONT + 2.5, 1.8, 'dome'))
    # Its mark: the peristyle over the terraces that step down to the river.
    mark = ['###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '.#########.',
            '..#######..']
    # Seen as from the Eiffel Tower, looking north-north-east across the river at the court front and the curve.
    return {'o': [outline], 'p': p, 'v': 21, 'g': mark}
