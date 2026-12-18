"""Alte Pinakothek, Barer Strasse 27, Munich (Leo von Klenze, 1826 to 1836; rebuilt by Hans Doellgast, 1952 to 1957).

OpenStreetMap outlines the building well (an H: a long gallery block with a short cross wing at each end, 151 m by
53 m overall, which matches the 150 m by 50 m usually given) but stands it all at 17.6 m under one gambrel roof. Here the
outline is kept and the heights come from photographs on Wikimedia Commons: the south front across the lawn
("Alte Pinakothek Sued Nov 2018.jpg"), the west end ("Alte Pinakothek West Nov 2018.jpg"), the south face of the east
wing ("Alte Pinakothek GO-1.jpg") and an aerial view from the south ("Muenchen - Pinakotheken (Luftbild).jpg").
Published: the overall size and the height of about 25 m. Estimated from the photographs (scaled by the 120 m front of
the gallery block): the main cornice at 19 m, the attic of the gallery block at 22.8 m with a low roof and a row of glass
lanterns over the top-lit halls to about 25 m, and the middle of each end wing carried up one more attic storey (the
half-moon windows of the west front) to 24.5 m under a hipped roof to 27 m; the parts of the end wings that stand out
north and south of the gallery block stop at the main cornice under a pedimented gable. `along` runs east-south-east
along the gallery block, from Barer Strasse towards Arcisstrasse; `out` runs south-south-west, to the lawn and
Gabelsbergerstrasse, where the long south front with Doellgast's brick infill faces.
"""


def draw(h):
    s = h.site(112.38, 48.148287, 11.569966)
    part = h.part
    p = []
    # The gallery block, walls to the top of the attic, with a low roof.
    p.append(part(s.box(-59.8, 59.8, -14.4, 14.4), 0, 22.8))
    p.append(part(s.box(-59.8, 59.8, -12.5, 12.5), 22.8, 24.0, 1.2, 'hipped'))
    # The glass lanterns over the halls, one after another along the ridge.
    n, length, gap = 9, 11.0, 1.5
    a = -(n * length + (n - 1) * gap) / 2
    for i in range(n):
        p.append(part(s.box(a, a + length, -5.0, 5.0), 23.6, 25.3, 1.1, 'hipped'))
        a += length + gap
    # The two end wings.
    for a0, a1 in ((-75.6, -59.8), (59.8, 75.6)):
        # The middle, one storey higher than the gallery block, under a hipped roof.
        p.append(part(s.box(a0, a1, -14.4, 14.4), 0, 27.0, 2.5, 'hipped'))
        # The ends that stand out to the north and the south, to the main cornice, with a gable on each face.
        for o0, o1 in ((-26.7, -14.4), (14.4, 26.6)):
            q = part(s.box(a0, a1, o0, o1), 0, 22.0, 3.0, 'gabled')
            q[6] = 1
            p.append(q)
    outline = s.ring([(-59.8, -14.4), (59.8, -14.4), (59.8, -26.7), (75.6, -26.7), (75.6, 26.6), (59.8, 26.6),
                      (59.8, 14.4), (-59.8, 14.4), (-59.8, 26.6), (-75.6, 26.6), (-75.6, -26.7), (-59.8, -26.7)])
    # Its mark: the long front, two rows of arched windows, the end wings rising higher at each side.
    mark = ['##.......##',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the lawn to the south, looking north-north-east at the long south front.
    return {'o': [outline], 'p': p, 'v': 22, 'g': mark}
