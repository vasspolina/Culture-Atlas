"""The Menil Collection, main building, 1533 Sul Ross Street, Houston (Renzo Piano with Richard Fitzgerald & Partners,
engineers Ove Arup; built 1983 to 1987).

A long, low gallery block in grey cypress clapboard under a flat roof of 291 curved ferro-cement "leaves" (each about
130 x 90 cm, 25 mm thick) hung from ductile-iron trusses; the leaf roof runs out past the walls on slender white steel
columns as a porch on every side, after the deep porches of the bungalows around it. Above the galleries, on one
side only, the upper floor: the "treasure house", the closed store where the collection is kept, a flat-roofed box
along the south side, set so that from the lawn on the north it barely shows over the leaves.

Sources: the Fondazione Renzo Piano and RPBW project pages (two storeys above a basement, height 13.4 m, the leaf
count and size, the treasure house breaking the low roofline), OpenStreetMap's multipolygon for the building (way
1393431163 with its courts, fetched December 2026) and an aerial image (Esri World Imagery, zoom 18), which shows the
long white roof of the treasure house along the south side casting its shadow north across the glazed leaf roof, and
the open courts. No photograph could be fetched (Wikimedia Commons refused requests that day); the porch and the
clapboard walls are as the project pages describe them.

Published: the overall height, 13.4 m. Measured from OpenStreetMap and the aerial image: the outline, 131 m by 51 m
including the porch, and the three open courts (one in the middle on the north half, one near each end). Estimated:
the porch depth (3 m), the gallery walls (5.6 m), the leaf roof and its trusses (5.6 to 7.0 m), the treasure house's
depth (about 15 m, from the shadow line on the aerial image).

`along` runs east along the building's long side (bearing 89.4, the mapped outline's long edge); `out` runs south,
from the north lawn towards Branard Street. The frame's origin is the middle of the mapped outline.
"""


def draw(h):
    s = h.site(89.4, 29.737282, -95.398470)
    part = h.part
    A0, A1 = -65.4, 65.4         # the leaf roof's ends (the porch's outer line), from the mapped outline
    O0, O1 = -23.8, 27.3         # its north and south edges
    PORCH = 3.0
    courts = [(-11.7, -0.9, -14.0, -4.3),      # the middle court, on the north half
              (-60.4, -49.3, 5.5, 11.0),       # the west court
              (49.3, 60.4, 4.4, 10.0)]         # the east court

    def pieces(a0, a1, o0, o1, holes):
        """The rectangle a0..a1 by o0..o1 cut into boxes round the holes that fall inside it."""
        cut_a = sorted({a0, a1} | {x for c in holes for x in c[:2] if a0 < x < a1})
        cut_o = sorted({o0, o1} | {x for c in holes for x in c[2:] if o0 < x < o1})
        out = []
        for i in range(len(cut_a) - 1):
            run = None
            for j in range(len(cut_o) - 1):
                ma, mo = (cut_a[i] + cut_a[i + 1]) / 2, (cut_o[j] + cut_o[j + 1]) / 2
                hole = any(c[0] < ma < c[1] and c[2] < mo < c[3] for c in holes)
                if hole:
                    if run:
                        out.append((cut_a[i], cut_a[i + 1], run[0], run[1])); run = None
                elif run:
                    run = (run[0], cut_o[j + 1])
                else:
                    run = (cut_o[j], cut_o[j + 1])
            if run:
                out.append((cut_a[i], cut_a[i + 1], run[0], run[1]))
        return out

    p = []
    # The galleries: one storey of clapboard walls, set back behind the porch, round the open courts.
    walled = [(c[0] - PORCH, c[1] + PORCH, c[2] - PORCH, c[3] + PORCH) for c in courts]
    for a0, a1, o0, o1 in pieces(A0 + PORCH, A1 - PORCH, O0 + PORCH, O1 - PORCH, walled):
        p.append(part(s.box(a0, a1, o0, o1), 0, 5.6))
    # The porch columns at the corners (the rest are too slender to draw).
    for a, o in ((A0 + 0.3, O0 + 0.3), (A1 - 0.3, O0 + 0.3), (A0 + 0.3, O1 - 0.3), (A1 - 0.3, O1 - 0.3)):
        p.append(part(s.box(a - 0.25, a + 0.25, o - 0.25, o + 0.25), 0, 5.6))
    # The leaf roof: a thin deck of leaves and trusses over everything, out to the porch's edge, open over the courts.
    for a0, a1, o0, o1 in pieces(A0, A1, O0, O1, courts):
        p.append(part(s.box(a0, a1, o0, o1), 5.6, 7.0))
    # The treasure house: the closed upper floor along the south side, standing on the leaf roof, to 13.4 m.
    p.append(part(s.box(A0 + PORCH, A1 - PORCH, 11.5, O1 - PORCH), 7.0, 13.4))
    # The outline: the mapped multipolygon's outer ring (the leaf roof's edge).
    outline = [[-95.3991479, 29.7375095], [-95.3985544, 29.7375148], [-95.3985171, 29.7375152], [-95.3977953, 29.7375217],
               [-95.3977897, 29.7370598], [-95.398347, 29.7370546], [-95.3985483, 29.7370528], [-95.3991423, 29.7370473],
               [-95.3991479, 29.7375095]]
    # Its mark: the long low front on the lawn, the leaf roof on its thin columns, the treasure house behind.
    mark = ['...........',
            '..#######..',
            '..#######..',
            '###########',
            '###########',
            '#.........#',
            '#.#######.#',
            '#.#######.#',
            '#.#######.#']
    # Seen from the north lawn, as in most photographs: the camera looks south at the long porch.
    return {'o': [outline], 'p': p, 'v': 180, 'g': mark}
