"""Walker Art Gallery, William Brown Street, Liverpool (H. H. Vale and Cornelius Sherlock, 1874 to 1877; extended to
the rear in 1884 and again in 1931 to 1933). A two-storey stone front of thirteen bays facing south-south-east across
William Brown Street to St George's Hall: a windowless upper storey with relief friezes, an entablature and balustrade,
and in the middle a giant hexastyle Corinthian portico of five bays under a pediment, with a raised block behind it
carrying the seated statue of Liverpool (the 1996 replica of Warrington Wood's "Spirit of Liverpool"). Behind the
front, the top-lit galleries of the extensions under glazed ridge roofs. The Picton Reading Room (the rotunda to the
west) and the Hornby Library behind it belong to the Central Library and are not drawn; neither is the County Sessions
House to the east, nor the north-lit block on the street grid behind, which OpenStreetMap includes in the same outline.

Sources: OpenStreetMap way 974801231 (one outline for the Picton, the Hornby Library and the Walker; only the Walker's
part is taken, its corners used as mapped), node 618545413 "Walker Art Gallery"; Historic England list entry 1063782
(1874 to 1877, two storeys, thirteen bays, end bays projecting, central five bays under the hexastyle portico, raised
central block with the statue); Wikipedia "Walker Art Gallery" (opened 1877, extensions opened 1884 and 1933);
Esri World Imagery (the roofs behind the front); photographs on Wikimedia Commons: "Front of Walker Art Gallery 2017"
(the portico, straight on), "Walker Art Gallery, Liverpool - 2012-11-04 (1)" (the front from the south-east) and
"Picton Library & Walker Art Gallery, Liverpool - DSCF5192" (the front and the Picton rotunda from the south).

Published: the plan of the front (thirteen bays, five under the portico, six columns). The mapped front is 56.3 m long,
which makes the portico (five of thirteen bays) 21.6 m wide, and the photograph taken straight on scales from that:
the balustrade top about 14 m above the street, the portico floor 2.6 m up, the columns 11.2 m to the capitals, the
portico cornice 16.8 m, the pediment apex 20.8 m, the raised block about 21.5 m and the statue to about 25 m. The
rooms behind are traced from the aerial image; their heights (walls 13 m, glazed ridges about 16 m, the central hall
15.5 m) are estimates, since they are hidden behind the balustrade in every photograph seen.

`along` runs east-north-east (bearing 60) with the front, from the pin; `out` runs south-south-east, toward the
street. The front wall stands at out = 15, the portico projects to 19.4, the west end is at along = -31.2 (against
the Picton) and the east end at 25.1; the rear galleries reach back to out = -33.5.
"""

TOP = 14.0           # the balustrade over the front
WALL = 13.0          # the gallery walls behind (estimated)
RIDGE = 16.0         # their glazed ridges (estimated)
FLOOR = 2.6          # the portico floor, at the head of the steps
CAP = 13.8           # the capitals' top, the underside of the entablature
CORNICE = 16.8       # the portico cornice
APEX = 20.8          # the pediment's apex


def draw(h):
    s = h.site(60)
    part = h.part
    p = []

    def gable(ring, base, top, roof, across=0):
        q = part(ring, base, top, roof, 'gabled')
        if across:
            q[6] = 1
        return q

    # The ground covered, as OpenStreetMap maps the Walker's part (corners in metres of this frame).
    outline = s.ring([(-31.2, 15.2), (-13.8, 15.4), (-13.7, 19.4), (7.9, 19.4), (8.0, 14.5), (25.1, 15.1),
                      (24.2, 4.0), (19.0, 3.9), (19.2, -9.8), (25.5, -9.2), (25.6, -21.6), (15.2, -20.7),
                      (14.9, -27.7), (8.2, -27.7), (7.8, -30.9), (-6.5, -32.0), (-12.3, -31.9), (-12.4, -33.5),
                      (-25.0, -33.4), (-24.9, -1.0), (-28.5, -1.9), (-31.2, 3.3)])

    # The thirteen-bay front range, to the balustrade.
    p.append(part(s.ring([(-31.2, 3.3), (-24.9, 4.0), (24.2, 4.0), (25.1, 15.1), (-31.2, 15.2)]), 0, TOP))
    # The end bays, standing a little forward, flanked by pilasters.
    for a0, a1 in ((-31.2, -26.9), (20.8, 25.1)):
        p.append(part(s.box(a0, a1, 15.0, 15.6), 0, TOP))

    # The portico: its podium, the antae at its sides, six columns, the entablature and the pediment.
    p.append(part(s.box(-13.8, 7.9, 15.0, 19.4), 0, FLOOR))
    for a0, a1 in ((-13.8, -12.4), (6.5, 7.9)):
        p.append(part(s.box(a0, a1, 15.0, 19.2), FLOOR, CAP))
    for a in (-11.2, -8.8, -4.9, -1.1, 2.8, 5.2):
        p.append(part(s.circle(a, 18.6, 0.6, 12), FLOOR, CAP))
    p.append(part(s.box(-13.8, 7.9, 12.0, 19.4), CAP, CORNICE))
    p.append(gable(s.box(-13.8, 7.9, 12.0, 19.4), CORNICE, APEX, APEX - CORNICE, across=1))
    # The raised block behind the pediment, and the statue of Liverpool on it.
    p.append(part(s.box(-7.5, 1.5, 5.0, 12.0), TOP, 21.5))
    p.append(part(s.box(-4.5, -1.5, 7.0, 10.0), 21.5, 25.0, 1.5, 'pyramidal'))

    # Behind the front: the entrance and sculpture hall in the middle, a little higher than the galleries.
    p.append(part(s.box(-13.0, 2.0, -9.5, 4.0), 0, 15.5))
    # Top-lit rooms either side of it.
    p.append(gable(s.box(-24.9, -13.0, -9.8, 4.0), 0, RIDGE - 0.5, 3.0))
    p.append(gable(s.box(2.0, 19.1, -9.5, 4.0), 0, RIDGE - 0.5, 3.0, across=1))
    # The long west gallery beside the Hornby Library, its ridge running back from the front.
    p.append(part(s.box(-25.0, -13.0, -33.4, -9.8), 0, RIDGE, RIDGE - WALL, 'hipped'))
    # The two big galleries in the middle, side by side, their glazed ridges running with the front.
    p.append(gable(s.box(-13.0, 8.0, -31.5, -20.5), 0, RIDGE, RIDGE - WALL))
    p.append(gable(s.box(-13.0, 8.0, -20.5, -9.5), 0, RIDGE, RIDGE - WALL))
    # The east galleries of the extensions.
    p.append(part(s.box(8.0, 15.0, -27.7, -20.0), 0, RIDGE - 0.5, 2.5, 'hipped'))
    p.append(gable(s.box(8.0, 25.5, -21.0, -9.5), 0, RIDGE, RIDGE - WALL))

    g = [
        '.....#.....',
        '....###....',
        '...#####...',
        '..#######..',
        '###########',
        '##.#.#.#.##',
        '##.#.#.#.##',
        '##.#.#.#.##',
        '###########',
    ]
    return {'o': [outline], 'p': p, 'v': 330, 'g': g}
