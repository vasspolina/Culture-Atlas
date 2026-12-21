"""Instituto Cubano del Arte e Industria Cinematograficos (ICAIC): an organisation, the state film body, drawn as its
seat, Calle 23 No. 1155 between 10 and 12, Vedado, Havana (EcuRed). The seat is a white office slab of nine storeys on
the south-east side of Calle 23, long side to the avenue, with the Cine Chaplin (opened as the Atlantic, ICAIC's own
cinema at the same number) entered under a canopy at its foot and the cinema's hall, a low block under a red roof,
behind it. The architect and the date of the slab are not published in the sources found.

Sources: EcuRed's photograph "Sede del ICAIC" (2019, from Calle 23 to the north-east: the plain white slab, a grid of
punched windows, about fourteen bays on the avenue front and six on the end, a band of narrower windows on the top
floor, the canopy with the Chaplin sign over the ground floor, a two-storey eclectic house beside its north-east
end); OpenStreetMap way 349955612, named ICAIC, 9 levels, 35.9 by 15.7 m, long side parallel to Calle 23, and way
351538180, the hall behind it, with the node "Cine Chaplin" (Avenida 23 No. 1155) at the slab; Esri aerial imagery,
which shows the slab's grey roof with a small housing on it and the hall's red roof in the outlines OpenStreetMap maps.
Published: the address and, from OpenStreetMap, the nine levels. Estimated: every height (the slab's roof at 30.5 m,
about 3.3 m a storey over a taller ground floor; the roof housing 2.5 m; the hall 10 m; the canopy at 3.5 m), the
canopy's extent and the housing's place (from the photograph and the imagery). The aerial view is taken off the
vertical, so the slab's base may sit a few metres south-west of the mapped outline, which was kept as it is.
`along` runs north-east along the slab's avenue front from its west corner (bearing 50.2), `out` south-east, away
from Calle 23; the front is at out 0, the back at out 15.7.
"""


def draw(h):
    s = h.site(50.2, 23.1273152, -82.3991537)
    part = h.part
    slab = [[-82.3991537, 23.1273152], [-82.3988847, 23.1275214], [-82.3987865, 23.1274131],
            [-82.3990555, 23.1272069], [-82.3991537, 23.1273152]]
    hall = [[-82.398805, 23.1273362], [-82.398666, 23.1271865], [-82.3988185, 23.1270667], [-82.3988441, 23.1270943],
            [-82.3988975, 23.1270703], [-82.3989606, 23.1271318], [-82.3989622, 23.1271899], [-82.3989487, 23.1272227],
            [-82.398805, 23.1273362]]
    p = []
    # The office slab, nine storeys, and the small housing on its roof.
    p.append(part(slab, 0, 30.5))
    p.append(part(s.box(16.0, 21.0, 7.0, 12.0), 30.5, 33.0))
    # The Cine Chaplin: its canopy along the avenue front and its hall behind the slab.
    p.append(part(s.box(3.0, 33.0, -2.5, 0.0), 3.2, 3.6))
    p.append(part(hall, 0, 10.0))
    # Its mark: the slab with its window grid over the cinema canopy.
    mark = ['...#####...',
            '...#...#...',
            '...#.#.#...',
            '...#...#...',
            '...#.#.#...',
            '...#...#...',
            '...#.#.#...',
            '...#...#...',
            '...#.#.#...',
            '.#########.',
            '...#...#...']
    # Seen from Calle 23, looking south-east at the avenue front.
    return {'o': [slab, hall], 'p': p, 'v': 140, 'g': mark}
