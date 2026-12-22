"""Nederlands Fotomuseum, Brede Hilledijk 95, Katendrecht, Rotterdam: the Santos warehouse (Pakhuis Santos).

The record is an organisation, the national photography museum; by the organisation rule it is drawn as the building
it occupies since its move from Las Palmas (opened there 7 February 2026). Santos is a coffee warehouse of 1901-02 by
J.P. Stok Wzn and J.J. Kanters on the Rijnhaven, a rijksmonument since 2000: a square brick block of six storeys with
ornate north and south fronts. RENNER HAINKE WIRTH ZIRN ARCHITEKTEN (Hamburg) and WDJARCHITECTEN (Rotterdam)
restored it (2021-24, first for stilwerk) and set two new storeys on the roof: a glazed floor, recessed behind the
brick parapet, under a "crown" of perforated champagne aluminium, a box that oversails the walls and is folded into
two gables on each ornate front, their peaks on the axes of the former winch houses.

Sources: OpenStreetMap way 274361787 (name Pakhuis Santos, the BAG outline, 33.1 m by 34.4 m) and the museum node on it;
the museum's architecture fact sheet (January 2026); designboom photographs (February 2026): the south front on Brede
Hilledijk at dusk with the SANTOS lettering and the crown's two gables, a close view of the crown oversailing the
brick, and an aerial view from the south-west with the Rijnhaven behind. Published: height 34.9 m, nine levels (a
basement, six original storeys, two new ones), the crown's folded planes. Estimated from the photographs: brick walls
and parapet to 22 m, corner piers to 23.5 m, the glazed floor 22-26 m set back 0.8 m, the crown box 26-30.5 m
oversailing about 1.5 m (about 3 m on the west side, as the photographs show), the two gables rising to 34.9 m with
ridges running north-south.

`along` runs east-north-east (bearing 71.5) along the north front from the north-west corner (along = 0) to the
north-east corner (33.1); `out` runs south-south-east from the north front (out = 0) to the south front on Brede
Hilledijk (34.4). The pin is on the building.
"""


def draw(h):
    s = h.site(71.5, 51.9029053, 4.4948138)
    part = h.part
    outline = [[4.4948138, 51.9029053], [4.495268, 51.9030058], [4.495427, 51.9027072], [4.4949743, 51.9026117],
               [4.4948138, 51.9029053]]
    a0, a1, n0, n1 = 0.0, 33.0, -0.4, 34.4
    p = []
    # The brick warehouse, six storeys and the parapet.
    p.append(part([list(c) for c in outline], 0, 22.0))
    # Corner piers above the parapet.
    for a, n in ((a0, n0), (a1, n0), (a1, n1), (a0, n1)):
        da = 0 if a == a0 else -1.6
        dn = 0 if n == n0 else -1.6
        p.append(part(s.box(a + da, a + da + 1.6, n + dn, n + dn + 1.6), 22.0, 23.5))
    # The glazed floor, recessed behind the parapet.
    p.append(part(s.box(a0 + 0.8, a1 - 0.8, n0 + 0.8, n1 - 0.8), 22.0, 26.0))
    # The aluminium crown: a box oversailing the walls, folded into two gables on the north and south fronts.
    c0, c1, m0, m1 = a0 - 3.0, a1 + 1.5, n0 - 1.5, n1 + 1.5
    mid = (c0 + c1) / 2
    p.append(part(s.box(c0, c1, m0, m1), 26.0, 30.5))
    p.append(part(s.box(c0, mid, m0, m1), 30.5, 34.9, 4.4, 'gabled'))
    p.append(part(s.box(mid, c1, m0, m1), 30.5, 34.9, 4.4, 'gabled'))
    return {
        'o': [outline],
        'p': p,
        'v': 341.5,     # the camera looks north-north-west at the south front on Brede Hilledijk
        'g': [
            "..#.....#..",
            ".#.#...#.#.",
            "#...#.#...#",
            "###########",
            ".#.......#.",
            ".#########.",
            ".#.#.#.#.#.",
            ".#########.",
            ".#.#.#.#.#.",
            ".#########.",
            ".#########.",
        ],
    }
