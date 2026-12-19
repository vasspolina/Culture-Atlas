"""Anıtkabir, Atatürk's mausoleum on Anıttepe, Ankara (Emin Onat and Orhan Arda; competition 1941-42, built 1944-53).

The record's pin lies in the trees of the Peace Park, about 170 m north-west of the building. Drawn here is the Anıt Bloku:
the Hall of Honour (the mausoleum, with the Atatürk and War of Independence Museum under it) and the colonnades with
their towers round the Ceremonial Plaza, whose wings also house the museum. The Lion Road's two gate towers, 260 m away
at the far end of the road, are left out.

Sources: OpenStreetMap (the hall's outline, way 28241512; its inner hall walls; the three colonnade wings, ways 28241501,
28241509 and 28241510), Esri World Imagery (the ten pyramid-roofed towers, the stair and terraces in front of the hall),
the photographs "Ankara asv2021-10 img04 Anıtkabir.jpg" (the hall from the plaza, west corner) and "Panaroma Anıtkabir.jpg"
(the plaza and its colonnades) on Wikimedia Commons, and the English and Turkish Wikipedia articles.
Published: the mausoleum 17 m high above its platform, 72 x 52 m with its stair; 44 square columns 0.8 m and 14.4 m high,
8 on each end and 14 on each side; the stair 8 m high in 42 steps; the galleries beside the hall 2 x 35 m; the plaza
129 x 84.25 m; ten towers. Taken from OpenStreetMap: the colonnade at 51 x 62 m, the top at 25 m, the colonnade wings'
plans and their height (9.5 m). Estimated: the stair's depth (20 m), the terraces either side of it at the podium's height,
the wings' low hipped roofs, the towers' size (the wings' width by 12 m) and height (12 m, pyramids to 16 m).
`along` runs south-east along the hall's front from its west corner; `out` runs south-west from the front into the plaza
(the hall stands at out 0 to -62, the plaza from about out 23 to 144).
"""


def draw(h):
    s = h.site(143, 39.9256493, 32.8375485)
    part = h.part
    p = []
    # The hall: its podium at the height of the top of the stair, the inner hall, the 44 columns and the entablature.
    p.append(part(s.box(0, 51, -62, 0), 0, 8.0))
    p.append(part(s.box(8, 42, -54, -11), 8.0, 22.4))
    front = [1.0 + i * 49.0 / 7 for i in range(8)]
    side = [-1.0 - i * 60.0 / 13 for i in range(1, 13)]
    for a in front:
        for o in (-1.0, -61.0):
            p.append(part(s.box(a - 0.4, a + 0.4, o - 0.4, o + 0.4), 8.0, 22.4))
    for o in side:
        for a in (1.0, 50.0):
            p.append(part(s.box(a - 0.4, a + 0.4, o - 0.4, o + 0.4), 8.0, 22.4))
    p.append(part(s.box(0, 51, -62, 0), 22.4, 25.0))
    # The stair down to the plaza, between the terraces that carry the galleries.
    for i, top in enumerate((5.5, 2.7)):
        p.append(part(s.box(8, 42, i * 10, (i + 1) * 10), 0, top))
    p.append(part(s.box(-29, 8, 0, 23), 0, 8.0))
    p.append(part(s.box(42, 80, 0, 23), 0, 8.0))
    # The colonnade wings on three sides of the plaza, with the gaps for the Lion Road (north-west) and the exit (south-east).
    for a0, a1, o0, o1 in ((-29, -14, 14, 72), (-27, -14, 98, 157), (-14, 69, 144, 157), (69, 83, 98, 157), (69, 82, 12, 68)):
        p.append(part(s.box(a0, a1, o0, o1), 0, 11.5, 2.0, 'hipped'))
    # The eight towers at the wings' ends, each with a pyramid roof.
    for a0, a1, oc in ((-29, -14, 19.5), (-29, -14, 66), (-27, -14, 104), (-27, -14, 151),
                       (69, 83, 104), (69, 83, 151), (69, 82, 18), (69, 82, 62)):
        p.append(part(s.box(a0, a1, oc - 6, oc + 6), 0, 16.0, 4.0, 'pyramidal'))
    o = [s.ring([(0, -62), (51, -62), (51, 0), (80, 0), (80, 23), (42, 23), (42, 20), (8, 20), (8, 23), (-29, 23), (-29, 0), (0, 0)]),
         s.box(-29, -14, 23, 72), s.ring([(-27, 98), (-14, 98), (-14, 144), (69, 144), (69, 98), (83, 98), (83, 157), (-27, 157)]),
         s.box(69, 82, 23, 68)]
    g = ['###########',
         '###########',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '###########',
         '###########']
    return {'o': o, 'p': p, 'v': 53, 'g': g}
