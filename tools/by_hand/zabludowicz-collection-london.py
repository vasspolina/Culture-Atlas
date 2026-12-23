"""Zabludowicz Collection, 176 Prince of Wales Road, Chalk Farm, London (former Wesleyan Methodist chapel, 1867 to
1871, attributed to Elijah Hoole; Grade II listed; a gallery since 2007).

A classical chapel: a Bath stone temple front on Prince of Wales Road, five bays, with two giant Composite columns in
antis between solid end bays under a full entablature and a pediment (a carved wreath in the tympanum), and behind it a
brick body of two storeys and six bays under a pitched roof running back from the pediment (Historic England list
entry 1139077). OpenStreetMap maps it as one block with no height and calls its shape approximate (way 85252923); its
front, west side and depth are kept (front 21.5 m, about 33 m deep), its tapering north-east corner is not, since the
photographs show a straight east side. Sources: Wikimedia Commons photographs of the front from across the road
("The Zabludowicz Collection, Prince of Wales Road - panoramio.jpg", "Zabludowicz Collection, Prince of Wales Road -
geograph.org.uk - 5148624.jpg") and of the front and east side from the south-east ("Former Methodist Church
(49445140498).jpg"). No heights are published; all are estimated from the straight front photograph, scaled by the
21.5 m front: column tops at 12.2 m, the cornice at 14 m, the pediment apex at about 19.4 m; the brick body's eaves at
about 13 m with its ridge at about 18.5 m. The portico is about 3.5 m deep and 9.6 m wide between the end bays, the
columns about 1.1 m across. The L-shaped building mapped behind the chapel to the north is not drawn: no photograph
seen shows it. `along` runs east along the street front from the south-west corner; `out` runs south, to the road,
so the building lies at negative `out`.
"""


def draw(h):
    # The south-west front corner as OpenStreetMap maps it, the front running at 86.8 degrees.
    s = h.site(86.8, 51.5459347, -0.1533916)
    part = h.part
    p = []
    W, D = 21.5, 33.0        # front width, overall depth
    P = 3.5                  # depth of the portico and the stone front
    # The brick body behind the stone front, under its pitched roof running back from the pediment.
    p.append(part(s.box(0.4, W - 0.4, -D, -P), 0, 18.5, 5.5, 'gabled'))
    # The pilaster strips between the six bays of each brick side, up to the cornice.
    bay = (D - P) / 6
    for i in range(1, 6):
        o = -P - i * bay
        p.append(part(s.box(0.1, 0.4, o - 0.35, o + 0.35), 0, 13.0))
        p.append(part(s.box(W - 0.4, W - 0.1, o - 0.35, o + 0.35), 0, 13.0))
    # The solid end bays of the temple front, each side of the portico.
    p.append(part(s.box(0, 5.95, -P, 0), 0, 12.2))
    p.append(part(s.box(15.55, W, -P, 0), 0, 12.2))
    # The steps up into the portico and its two giant columns.
    p.append(part(s.box(5.95, 15.55, -P, 0), 0, 0.6))
    for a in (8.8, 12.7):
        p.append(part(s.circle(a, -0.8, 0.55, 16), 0.6, 12.2))
    # The entablature across the whole front, and the pediment over it, its gable facing the street.
    p.append(part(s.box(0, W, -P, 0), 12.2, 14.0))
    q = part(s.box(-0.2, W + 0.2, -P, 0.2), 14.0, 19.4, 5.4, 'gabled')
    q[6] = 1
    p.append(q)
    outline = s.box(0, W, -D, 0)
    # Its mark: the pediment with its wreath, the entablature, two columns between the end bays.
    mark = ['.....#.....',
            '....###....',
            '...##.##...',
            '..#######..',
            '###########',
            '###########',
            '##.#...#.##',
            '##.#...#.##',
            '##.#...#.##',
            '##.#...#.##',
            '###########']
    # Seen from Prince of Wales Road, looking north at the temple front.
    return {'o': [outline], 'p': p, 'v': 357, 'g': mark}
