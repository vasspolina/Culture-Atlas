"""Villa Rothmayer (Rothmayerova vila), U Páté baterie 896/50, Prague 6, Břevnov (Otto Rothmayer, 1928 to 1929), the
architect's own house, now a house museum of the Museum of Prague.

From the photographs on Wikimedia Commons (Category:Rothmayerova vila: "Praha, Břevnov, vila architekta Otto
Rothmayera.jpg" and "Rothmayer villa in evening.JPG", both of the street front and east side from U Páté baterie;
"Rothmayerova vila.jpg" and "Rothmayerova vila, zahrada 01.jpg", both of the garden front), Czech Wikipedia (a cube and
a cylinder, the cylinder holding the spiral stair, a small rectangular room at its top giving onto the flat roof
terrace) and Esri aerial imagery of the roof. A plain two-storey block under a cornice and a low attic band with slit
openings; on its garden (north) side a round stair tower that rises above the roof under a projecting cap, with a
banded ring near the roof line, and a single-storey flat-roofed veranda across the garden front; on the roof terrace
the small room with two chimneys against the north parapet, and a small glazed lantern west of it.
The footprint of block and tower is OpenStreetMap's (RÚIAN cadastre, way 45100265, named Rothmayerova vila): 12.6 by
6.2 m, the tower 4.2 m across, its centre 1.5 m out from the north wall. The veranda is not mapped and is hidden by a
tree in the aerial view: its extent (from 1 m short of the west end to just past the east end, 4.5 m deep) is
estimated from the two garden photographs. No heights are published; all are estimated from the photographs, scaled
by the windows and storeys: cornice 7.5 m, attic top 8.7 m, roof room about 10 m, chimneys about 10.8 m, tower cap
about 11.6 m, veranda roof 3 m. `along` runs along the street front from west to east (bearing 91); `out` runs from
the north (garden) wall, out = -6.2, toward the street; the street front is at out = 0.
"""


def draw(h):
    s = h.site(91, 50.0912328, 14.3641673)
    part = h.part
    p = []
    L, N = 12.56, -6.18           # length of the block; out of its north (garden) wall
    tc, tr = (6.5, -7.7), 2.12    # the stair tower's centre and radius
    # The block up to the cornice, the cornice band on the street and side fronts, the attic band.
    p.append(part(s.box(0, L, N, 0), 0, 7.45))
    p.append(part(s.box(-0.2, L + 0.2, N, 0.2), 7.45, 7.65))
    p.append(part(s.box(0, L, N, 0), 7.65, 8.7))
    # The roof room at the top of the stair, against the north parapet, with its two chimneys.
    p.append(part(s.box(3.4, 8.6, N + 0.3, N + 3.3), 8.7, 10.0))
    for a in (4.8, 6.9):
        p.append(part(s.box(a - 0.35, a + 0.35, N + 2.6, N + 3.3), 10.0, 10.8))
    # The small glazed lantern west of the room.
    p.append(part(s.box(1.0, 3.0, N + 0.5, N + 2.8), 8.7, 9.9, 0.7, 'hipped'))
    # The stair tower: cylinder, the band near the roof line, the projecting cap.
    p.append(part(s.circle(*tc, tr), 0, 11.2))
    p.append(part(s.circle(*tc, tr + 0.12), 8.25, 8.45))
    p.append(part(s.circle(*tc, tr + 0.35), 11.2, 11.6))
    # The garden veranda: a flat roof slab on posts, open underneath.
    vf = N - 4.5
    p.append(part(s.box(1.0, L + 0.3, vf, N), 2.65, 3.0))
    for a, o in ((1.2, vf + 0.2), (8.6, vf + 0.2), (L + 0.1, vf + 0.2)):
        p.append(part(s.box(a - 0.2, a + 0.2, o, o + 0.4), 0, 2.65))
    o = s.ring([(0, 0), (L, 0), (L, N), (L + 0.3, N), (L + 0.3, vf), (1.0, vf), (1.0, N), (0, N)])
    g = ['....###....',
         '...#####...',
         '....###....',
         '###.###.###',
         '###.###.###',
         '###.###.###',
         '###.###.###',
         '...........',
         '###########',
         '.#..###...#',
         '.#..###...#']
    # Opens on the garden front with the tower, looking south.
    return {'o': [o], 'p': p, 'v': 180, 'g': g}
