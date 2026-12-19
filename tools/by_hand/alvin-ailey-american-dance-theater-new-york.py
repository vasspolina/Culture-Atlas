"""Joan Weill Center for Dance, 405 West 55th Street at Ninth Avenue, home of the Alvin Ailey American Dance Theater
(Iu + Bibliowicz Architects, 2005; Elaine Wynn and Family Education Wing, the same architects, 2017).

Sources: three Wikimedia Commons photographs from the corner and from 55th Street ("Alvin Ailey American Dance Theater
(48269597276).jpg", 2019, after the wing; "Alvin Ailey American Dance Theater Joan Weil Center for Dance.jpg";
"Alvin-ailey-theatre.jpg", before the wing), OpenStreetMap's footprint (NYC building outline, BIN 1026846, one flat
32.2 m), and published facts: six floors above ground on the corner lot, the mid-block lot built to two floors, and
the 2017 wing adding three floors over those two, with studios 24 ft high (AIA New York; Ailey). The building is
L-shaped: a glass box on the corner, its streets faces in long horizontal bands, held between red brick shafts, one on
55th Street at the box's west end and one at the north end of the Ninth Avenue face; the ground floor is set back
under a long curved canopy. West of the brick shaft stands the lower glass wing.
Published: six storeys on the corner, five (two plus three) mid-block, OpenStreetMap's 32.2 m. Estimated from the
photographs: the glass box's top at 30.5 m with the brick shafts to 32.2 m, the wing's top at 25 m (about four fifths
of the box), the ground-floor recess, the canopy and the white cylinder on the roof.
`along` runs west along 55th Street from the corner of Ninth Avenue (along 0, out 0, OpenStreetMap's corner node);
`out` runs north into the block, away from 55th Street. The outline is OpenStreetMap's.
"""


def draw(h):
    s = h.site(299, 40.7667871, -73.9867456)
    part = h.part
    p = []
    # The corner box: a recessed glass ground floor under the canopy, then the banded glass to 30.5 m.
    p.append(part(s.box(1.2, 26.0, 1.2, 18.6), 0, 5.2))
    p.append(part(s.box(0.0, 26.0, 0.0, 18.6), 5.2, 30.5))
    # The round columns at the glass line: the corner and along both streets.
    for a, o in ((0.6, 0.6), (9.0, 0.6), (17.5, 0.6), (0.6, 9.5)):
        p.append(part(s.circle(a, o, 0.45, 12), 0, 5.2))
    # The long canopy over the 55th Street entrance.
    p.append(part(s.box(2.5, 25.0, -2.6, 1.2), 4.4, 4.9))
    # The red brick shafts: on 55th Street at the box's west end, at the north end of the Ninth Avenue face,
    # and the brick back of the L between them.
    p.append(part(s.box(26.0, 30.2, -1.4, 16.4), 0, 32.2))
    p.append(part(s.box(0.0, 8.5, 18.6, 21.6), 0, 32.2))
    p.append(part(s.box(8.5, 30.2, 16.4, 23.0), 0, 30.5))
    # A white cylinder (cooling plant) standing on the box's roof, seen behind its top in the photographs.
    p.append(part(s.circle(14.0, 11.0, 2.8, 16), 30.5, 33.6))
    p.append(part(s.box(18.0, 24.0, 12.0, 16.0), 30.5, 32.4))
    # The mid-block wing: the two original floors and the three of 2017, one glass skin, to 25 m.
    p.append(part(s.box(30.2, 45.7, -3.8, 16.4), 0, 10.5))
    p.append(part(s.box(30.2, 45.7, -3.8, 16.4), 10.5, 25.0))
    # The ground the building stands on, as OpenStreetMap outlines it.
    o = [[-73.98663, 40.7669602], [-73.9866467, 40.7669372], [-73.9866388, 40.7669338], [-73.9867456, 40.7667871],
         [-73.9870156, 40.7669007], [-73.987024, 40.7668892], [-73.9870548, 40.7669021], [-73.9870684, 40.7668835],
         [-73.9872415, 40.7669564], [-73.9871257, 40.7671155], [-73.9869641, 40.7670475], [-73.9869267, 40.7670989],
         [-73.9867932, 40.7670427], [-73.9867896, 40.7670476], [-73.9867796, 40.767042], [-73.98663, 40.7669602]]
    # Its mark: the banded glass box between its two brick shafts, the canopy and the columns under it.
    mark = ['#.........#',
            '#.#######.#',
            '#.........#',
            '#.#######.#',
            '#.........#',
            '#.#######.#',
            '#.........#',
            '#.#######.#',
            '#.........#',
            '###########',
            '#..#...#..#']
    # Seen from the corner of Ninth Avenue and 55th Street, as in the photographs, a little more on 55th Street.
    return {'o': [o], 'p': p, 'v': 355, 'g': mark}
