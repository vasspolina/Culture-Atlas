"""Sir John Soane's Museum, Nos 12, 13 and 14 Lincoln's Inn Fields, London (Sir John Soane: No 12 rebuilt 1792-94,
No 13 1807-09 and 1812, No 14 1823-25).

Three terrace houses on the north side of the square, facing south-south-east over the gardens. No 12 (west) and No 14
(east) are plain grey-brick houses of four storeys over basements with slated mansard attics, three windows across.
No 13 in the middle has the Portland stone front: a projecting loggia over ground and first floors, the middle bay
projecting again on the second floor, and a recessed brick third floor behind a stone balustrade, no mansard. Behind
the houses the plots are filled to the back by Soane's low, top-lit museum rooms (the Dome and colonnade behind No 13,
the Picture Room on the site of No 14's stables), around small open courts.

Sources: OpenStreetMap way 61453261 ("Sir John Soane's Museum", No 13), which takes in the front houses of Nos 12 and
13 and the whole depth of the rear, and way 61453260, the front house of No 14 in its notch; together a rectangle of
25.5 by 23 m. Their outline is used as it is. The Wikipedia coordinates fall on No 13's front. Seen: the Commons
photograph "Sir John Soane Museum (13952611347)" (No 13's front with the edges of 12 and 14) and the Esri World
Imagery aerial (a cluster of lanterns and skylights over the rear). Published: storeys, bays, mansards and the
recessed third floor of No 13 (Historic England list entry 1379327); the Picture Room on No 14's stable block
(Wikipedia). Estimated: every height (about 3.5 m a storey, parapets near 14.5 m, mansards to 17.5 m, rear rooms
7 to 9 m with lanterns to 11 m), the 12.5 m depth of the front houses (from No 14's mapped outline), the split of the
frontage into 7.8 / 10 / 7.7 m, the courts' positions and the 1 m projection of the loggia.

Frame: h.site(70.3) at the front west corner of No 12: `along` runs east-north-east along the frontage, `out` runs
south-south-east toward the square, so the houses lie at negative `out`, in metres.
"""

LAT, LON = 51.5169374, -0.1175522
W12, W13, END = 7.8, 17.8, 25.5     # along: No 12 | No 13 | No 14
HOUSE = 12.5                        # depth of the front houses
BACK = 23.0                         # depth of the whole site


def draw(h):
    s = h.site(70.3, LAT, LON)
    part = h.part

    def box(a0, a1, b0, b1, base, top, roof=0, shape=''):
        # b0..b1: metres back from the frontage
        return part(s.box(a0, a1, -b1, -b0), base, top, roof, shape)

    p = [
        # No 12 and No 14: brick, four storeys and a slated mansard attic
        box(0, W12, 0, HOUSE, 0, 17.5, 3.0, 'mansard'),
        box(W13, END, 0, HOUSE, 0, 17.5, 3.0, 'mansard'),
        # No 13: four storeys to the balustrade, the third floor set back behind it
        box(W12, W13, 0.0, HOUSE, 0, 14.0),
        box(W12, W13, 1.2, HOUSE, 14.0, 15.2),
        # its stone loggia over ground and first floors, the middle bay projecting on the second
        part(s.box(W12 + 0.3, W13 - 0.3, 0, 1.0), 0, 9.0),
        part(s.box(W12 + 3.4, W13 - 3.4, 0, 0.6), 9.0, 12.2),
        # chimney stacks on the party walls
        box(W12 - 0.6, W12 + 0.6, 1, 4, 14.0, 19.0),
        box(W13 - 0.6, W13 + 0.6, 1, 4, 14.0, 19.0),
        box(W12 - 0.6, W12 + 0.6, 9, 12, 14.0, 18.5),
        box(W13 - 0.6, W13 + 0.6, 9, 12, 14.0, 18.5),
        # rear of No 12: a two-storey wing to the back, behind a small court
        box(0, W12, 15.5, BACK, 0, 8.5),
        box(0, 2.5, HOUSE, 15.5, 0, 8.5),
        # rear of No 13: Monument Court open behind the house, then the Dome and colonnade
        box(W12, W12 + 2.0, HOUSE, 16.0, 0, 7.5),
        box(W13 - 2.0, W13, HOUSE, 16.0, 0, 7.5),
        box(W12, W13, 16.0, BACK, 0, 8.0),
        box(W12 + 1.5, W12 + 5.0, 17.5, 21.5, 8.0, 11.0, 2.0, 'pyramidal'),     # the Dome's lantern
        # rear of No 14: Monk's Parlour below, the Picture Room above, top-lit
        box(W13, END, HOUSE, 15.0, 0, 6.0),
        box(W13, END, 15.0, BACK, 0, 9.0),
        box(W13 + 2.0, END - 2.0, 16.5, 21.5, 9.0, 10.8, 1.5, 'hipped'),        # Picture Room lantern
        box(W12 + 6.0, W13 - 0.5, 18.0, 21.0, 8.0, 9.5, 1.2, 'hipped'),         # skylights over the colonnade
        box(2.0, 5.5, 17.5, 21.0, 8.5, 10.0, 1.2, 'hipped'),
    ]
    o = [s.ring([(0, 0), (END, 0), (END, -BACK), (0, -BACK)])]
    # Its mark: No 13's stone front with its arched loggia, between the mansards of 12 and 14.
    mark = ['.#.......#.',
            '###.....###',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#######.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the square, looking north-north-west at the fronts.
    return {'o': o, 'p': p, 'v': 340, 'g': mark}
