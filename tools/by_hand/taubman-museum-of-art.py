"""Taubman Museum of Art, 110 Salem Avenue SE, Roanoke (Randall Stout Architects, opened November 2008).

The block between Salem Avenue (south), Norfolk Avenue and the Norfolk Southern tracks (north), Market Street (west)
and the Williamson Road bridge (east); the Billy's block on the corner of Market Street and Salem Avenue cuts into its
south-west corner. Sources: OpenStreetMap ways 1220308373 (the ground floor) and 106781754 (the roof, with its
overhangs to the north-east and over Salem Avenue), which match the Esri aerial; the aerial for the plan of the roof
slabs, the glass atrium and the barrel; Randall Stout Architects' photographs on e-architect (the atrium's glass wedge
from Salem Avenue at dusk, the barrel over the entrance looking east along Salem Avenue, an aerial from the west) and
Wikimedia Commons "Taubmanmuseumt.jpg" (the north side across the tracks).
Published: 81,000 sq ft on three levels round a central atrium; the City of Roanoke Atrium 77 ft (23.5 m) high;
stainless-steel roof, patinated zinc walls, slate at the base. Estimated from the photographs (a tank car for scale on
the north side, the 5 m entrance canopy on the south): the zinc walls about 13 m, the tilted roof slabs and their
clerestory lids 18 to 21 m, the slate block 15 m, the barrel 16 m, the glass wedge's point 25 m.
Positions are metres east (`e`) and north (`n`) of the record's pin, which stands in the middle of the building.
"""


def draw(h):
    s = h.site(90.0)          # along = east, out = south
    part = h.part

    def R(pts):
        return s.ring([(e, -n) for e, n in pts])

    def slope(pts, base, top, roof, falls):
        return [[R(pts)], base, top, roof, 'skillion', falls, 0]

    p = []
    # The zinc-walled body on the ground floor's outline, less the atrium's corner on Salem Avenue.
    p.append(part(R([(-7.6, -30.6), (-22.6, -30.6), (-22.1, -25.3), (-22.0, -18.0), (-23.3, -2.7), (-37.6, -3.3),
                     (-51.5, 3.2), (-51.6, 13.1), (-31.6, 13.3), (-30.0, 18.9), (-35.4, 21.0), (-31.8, 30.5),
                     (-21.5, 26.9), (-20.8, 29.0), (2.8, 21.1), (9.4, 18.4), (36.0, -3.5), (24.0, -7.4), (11.0, -10.0),
                     (12.0, -13.5), (-7.6, -18.0)]), 0, 13.0))
    # The glazed entrance front under the barrel.
    p.append(part(R([(-7.6, -30.6), (7.8, -30.7), (12.0, -28.8), (12.0, -13.5), (-7.6, -18.0)]), 0, 5.5))
    # The glazed lobby under the atrium along Salem Avenue, with its canopy.
    p.append(part(R([(7.8, -30.7), (16.6, -28.1), (44.4, -20.2), (48.0, -13.4), (36.0, -3.5), (24.0, -7.4),
                     (11.0, -10.0)]), 0, 6.0))
    # The atrium: a glass wedge rising from the lobby roof in the west to its point over the east corner.
    p.append(slope([(11.0, -10.0), (24.0, -7.0), (46.5, -17.5), (43.0, -21.5), (15.0, -27.0)], 6.0, 25.0, 18.0, 275))
    # East of it, the curled steel shell over the café terrace and the copper-clad box that juts from it.
    p.append([[R([(36.0, -3.0), (48.5, -8.0), (46.5, -16.5), (37.5, -13.0)])], 6.0, 17.0, 5.0, 'round', 340, 0])
    p.append(part(R([(46.0, -8.5), (53.0, -10.5), (52.0, -14.0), (45.0, -12.0)]), 10.5, 13.5))
    # The slate-clad block on Salem Avenue west of the entrance.
    p.append(part(R([(-22.6, -30.6), (-7.6, -30.6), (-5.0, -2.5), (-23.3, -2.7)]), 0, 15.0))
    # The steel barrel that reaches out over the glazed entrance front toward Salem Avenue, its mouth to the west.
    p.append([[R([(-8.0, -18.0), (12.0, -13.5), (12.5, -31.3), (-8.0, -33.3)])], 5.5, 16.0, 6.0, 'round', 0, 0])
    # The tilted steel roof slabs over the galleries, each with a clerestory under its high edge.
    p.append(slope([(-37.4, 32.4), (-21.4, 28.9), (-14.3, 18.2), (-30.4, 18.8), (-41.2, 23.2)], 13.0, 18.0, 4.0, 120))
    p.append(slope([(-22.0, 28.5), (2.8, 21.1), (1.0, 10.0), (-15.0, 11.0)], 13.0, 20.0, 5.0, 20))
    p.append(slope([(2.8, 21.1), (14.7, 20.1), (25.4, 14.7), (30.0, 9.7), (40.1, 4.8), (46.0, 2.7), (44.0, -4.5),
                    (33.0, -3.5), (0.0, 7.0)], 12.0, 21.0, 6.0, 200))
    p.append(slope([(-5.0, 9.0), (1.0, 10.0), (24.0, 0.0), (24.0, -7.4), (11.0, -10.0), (-5.0, -10.0)], 13.0, 20.0, 5.0, 190))
    # The lower west end on Market Street, with its lantern.
    p.append(slope([(-51.5, 3.2), (-37.6, -3.3), (-23.3, -2.7), (-15.0, 11.0), (-31.6, 13.3), (-51.6, 13.1)], 13.0, 15.5, 2.5, 260))
    p.append(part(R([(-36.0, 3.0), (-30.0, 3.0), (-30.0, 8.0), (-36.0, 8.0)]), 15.0, 17.0))

    outline = [(-7.6, -30.6), (-22.6, -30.6), (-22.1, -25.3), (-22.1, -23.5), (-22.0, -18.0), (-23.3, -2.7), (-37.6, -3.3),
               (-51.5, 3.2), (-51.6, 13.1), (-31.6, 13.3), (-30.0, 18.9), (-35.4, 21.0), (-34.1, 24.5), (-31.8, 30.5),
               (-21.5, 26.9), (-20.8, 29.0), (2.8, 21.1), (9.4, 18.4), (48.0, -13.4), (44.4, -20.2), (16.6, -28.1),
               (7.8, -30.7)]
    o = R(outline)
    # Its mark: the glass wedge rising to its point beside the barrel, over the low entrance front.
    mark = ['.........#.',
            '........##.',
            '.......###.',
            '......####.',
            '.....#####.',
            '###.######.',
            '####.#####.',
            '###########',
            '###########']
    # Seen from Salem Avenue at its east end, as in the photographs of the atrium: the camera looks north-west.
    return {'o': [o], 'p': p, 'v': 335, 'g': mark}
