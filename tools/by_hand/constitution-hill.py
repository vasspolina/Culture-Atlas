"""Constitution Hill, Braamfontein, Johannesburg: the Old Fort (built 1896 to 1899 for the ZAR under Commandant Adolf
Schiel), Number Four (the prison for Black men), the Women's Gaol (1909) and the Constitutional Court (Janina Masojada,
Andrew Makin and Paul Wygers, OMM Design Workshop with Urban Solutions; competition 1997, opened 2004), which stands
where the 1920s Awaiting Trial Block stood and keeps its stairwells.

The record is the precinct, so the model is the precinct's buildings, not one of them. The pin falls inside Number Four.
Sources: OpenStreetMap, which outlines Number Four, the court and the east wing beside it, gives the Old Fort's rampart
walkway as a closed ring, its prison buildings as gabled parts (one and two storeys, 4 to 10 m) and the three retained
stairwells in Constitution Square at 23 m (one of them holds the Flame of Democracy); an Esri World Imagery aerial (z18)
laid out in these frames and measured, for Number Four's ranges and inner blocks, the court's foyer, chamber block,
northern block and the rows of judges' chambers with gardens between them, the red-brick ranges north and east of them
(taken here to be the Women's Gaol, which sources place on the Hillbrow side) and the extent of the fort's grass ramparts;
photographs on Wikimedia Commons ("Constitutional Court (outside) of South Africa.JPG", taken from the rampart;
"Constitutional court of South Africa.jpeg"; "ConstitutionalCourtofSouthAfrica-20070622.jpg"; "Awaiting Trial Block
Staircase, Constitution Hill, Johannesburg.jpg"; "Thefort 02" to "06"; "Constitution Square at Constitution Hill.jpg";
"Isolation Cells at Number 4.jpg"). They show each stairwell as a brick shaft carrying a frosted-glass box from a little
under half its height, a little wider than the shaft; the court as a low block with the multilingual name panel on its
square-facing front; the fort's buildings white-walled under red gabled roofs inside grassed earth ramparts with a paved
walk along the top.

Published: none of the heights except OpenStreetMap's (stairwells 23 m, fort buildings 4 to 10 m). Estimated from the
photographs: rampart crest about 6 m (the aerial shows the middle of the south rampart dug away, so only its two
ends are drawn), Number Four's ranges 5 to 7.5 m, the court's foyer 12 m and chamber block 14 to
17 m, the judges' chambers 8 m, the Women's Gaol ranges 10 m to the ridge, the east wing 11 m.

Two frames share the origin, which is the record's pin. In `s` (bearing 84, the grid of Number Four and the fort)
`along` runs east-north-east and `out` south-south-east: Number Four lies at along -27 to 28, out -61 to 31,
Constitution Square at out 30 to 77, the rampart walk at along -33 to 101, out 94 to 166. The court and the Women's Gaol
are laid 6 degrees further round, in `c` (bearing 90: `along` east, `out` south); the court's foyer runs down
along 35 to 61 in it, from out -58 to the chamber block at out 25 to 55.
"""


def draw(h):
    lat, lon = -26.18859, 28.04254
    s = h.site(84, lat, lon)
    c = h.site(90, lat, lon)
    part = h.part
    p = []

    # The Old Fort's ramparts: grass banks to a crest about 6 m up, drawn in two steps a side, round the walkway ring.
    # (crest, outer foot, inner foot) for each side, from the walkway and the aerial.
    p.append(part(s.box(-45, 110, 80, 104), 0, 3.0))       # north, over Constitution Square
    p.append(part(s.box(-45, 110, 87, 99), 3.0, 6.0))
    for a0, a1 in ((-45, -5), (75, 110)):                  # south: the aerial shows its middle dug away
        p.append(part(s.box(a0, a1, 151, 178), 0, 3.0))
        p.append(part(s.box(a0, a1, 158, 172), 3.0, 6.0))
    p.append(part(s.box(-45, -22, 80, 178), 0, 3.0))       # west
    p.append(part(s.box(-39, -27, 87, 172), 3.0, 6.0))
    p.append(part(s.box(89, 110, 80, 178), 0, 3.0))        # east
    p.append(part(s.box(94.5, 105.5, 87, 172), 3.0, 6.0))
    # The fort's prison buildings, as OpenStreetMap maps them: one storey to 4 to 6 m, two storeys to 10 m, gabled.
    for a0, a1, o0, o1, top in (
            (62.8, 70.2, 109.7, 115.6, 6), (29.3, 46.3, 110.0, 114.6, 4.5), (9.6, 24.5, 110.5, 116.7, 5),
            (61.7, 72.3, 128.1, 136.1, 6), (77.6, 88.2, 127.9, 138.1, 6), (-17.0, -9.2, 138.9, 149.1, 6),
            (71.9, 88.4, 137.2, 147.5, 6), (-12.5, 10.8, 138.6, 148.9, 6), (24.9, 62.4, 137.6, 148.1, 6),
            (62.8, 70.4, 115.5, 130.9, 10), (17.7, 42.7, 118.6, 129.1, 10), (45.2, 88.1, 117.8, 128.4, 10),
            (9.8, 25.9, 119.0, 138.4, 10)):
        p.append(part(s.box(a0, a1, o0, o1), 0, top, 3.5 if top >= 10 else 2.0, 'gabled'))
    p.append(part(s.box(-15.6, -10.5, 118.5, 137.1), 0, 3.0))

    # Number Four: single-storey ranges round its yards, two blocks in the middle, and the long south range.
    p.append(part(s.box(-27, 27.5, -61, -53), 0, 5.5, 1.5, 'gabled'))
    p.append(part(s.box(-27, -20, -53, 14), 0, 5.0, 1.5, 'gabled'))
    p.append(part(s.box(21.5, 29, -53, 14), 0, 5.0, 1.5, 'gabled'))
    p.append(part(s.box(-20, -12, -53, -30), 0, 4.0))
    p.append(part(s.box(-14, -6, -30, 8), 0, 6.0, 2.0, 'gabled'))
    p.append(part(s.box(9, 18, -32, 8), 0, 6.0, 2.0, 'gabled'))
    p.append(part(s.ring([(-26, 14), (27.5, 14), (27.5, 24), (22, 24), (22, 30), (-26, 30)]), 0, 7.5, 2.5, 'gabled'))

    # The Constitutional Court: the long foyer down the Great African Steps, its brick spine, the block at its north
    # end, the chamber block on the square (its front carries the name panel) with the chamber's roof rising from it.
    p.append(part(c.box(35, 55.5, -58, 25), 0, 12.0))
    p.append(part(c.box(55.5, 61, -57, 27), 0, 13.0))
    p.append(part(c.box(50, 60.5, -72.5, -58), 0, 15.0))
    p.append(part(c.box(33, 82, 25, 55), 0, 14.0))
    p.append(part(c.box(45, 72, 30, 50), 14.0, 17.0))
    # The judges' chambers: six short rows with gardens between them.
    for i in range(6):
        o0 = -48 + 10.5 * i
        p.append(part(c.box(62, 84, o0, o0 + 6.5), 0, 8.0))
    # Low blocks between the chambers and the east wing.
    p.append(part(c.box(64, 101, 13, 26), 0, 7.0))
    # The Women's Gaol (1909): red-brick ranges of two storeys under pitched roofs, north and east of a treed yard.
    p.append(part(c.box(61, 132, -69, -59), 0, 10.0, 3.0, 'hipped'))
    p.append(part(c.box(125, 134, -59, -25), 0, 10.0, 3.0, 'hipped'))
    # Its east wing: two white blocks and a long one south of them.
    p.append(part(c.box(90, 108, -24, -0.5), 0, 11.0))
    p.append(part(c.box(114, 131, -24, 1.5), 0, 11.0))
    p.append(part(c.box(88, 127, 3, 12), 0, 8.0))

    # The three stairwells kept from the Awaiting Trial Block: brick shafts with frosted-glass boxes on top, 23 m.
    for a0, a1, o0, o1 in ((-29.5, -20.1, 55.4, 60.2), (-1.5, 8.3, 54.8, 59.4), (75.4, 81.8, 53.2, 57.5)):
        p.append(part(s.box(a0, a1, o0, o1), 0, 11.0))
        p.append(part(s.box(a0 - 0.6, a1 + 0.6, o0 - 0.6, o1 + 0.6), 11.0, 23.0))

    outline = [
        s.ring([(-26.9, -60.3), (27.2, -61.3), (27.9, 31.5), (21.9, 31.6), (21.6, 23.7), (-26.0, 24.7)]),  # Number Four
        c.ring([(35, -58), (50, -58), (50, -72.5), (60.5, -72.5), (60.5, -69), (134, -69), (134, -25), (125, -25),
                (125, -59), (61, -59), (61, 25), (82, 25), (82, 55), (33, 55), (33, 25), (35, 25)]),          # court, gaol
        c.ring([(88, -24), (131, -24), (131, 12), (88, 12)]),                                               # east wing
        s.box(-45, 110, 80, 178),                                                                           # Old Fort
    ]
    # Its mark: a stairwell with its glass box, over the low court, on the rampart.
    mark = ['......###..',
            '......###..',
            '......###..',
            '......###..',
            '.......#...',
            '.......#...',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '###########']
    # From the fort's north rampart, looking north-north-west over the square to the court and its stairwells.
    return {'o': outline, 'p': p, 'v': 354, 'g': mark}
