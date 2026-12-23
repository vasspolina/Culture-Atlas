"""Bluecoat (Bluecoat Chambers), School Lane, Liverpool: built 1716-25 as the Blue Coat charity school, the oldest
surviving building in central Liverpool (builder-architect uncertain, often given as Thomas Ripley); rear remodelled
in 1821 with a convex elevation; badly bombed in May 1941 and restored by 1951; refurbished 2005-08, with a new arts
wing by Biq Architecten (Rotterdam) of about 2,250 m2, in brick with a copper gable roof, replacing a poorly rebuilt
wartime wing. Grade I listed.

The building is an H in plan: the front encloses a forecourt open to School Lane (north), behind it the central block
with a pediment and an octagonal cupola with a copper cap, and behind that the garden court, closed on the east by the
2008 wing (its first-floor performance box over a garden colonnade) and on the west by the older rear range.

Sources: OpenStreetMap way 279397159 "Bluecoat Chambers" (wikidata Q2409878, one ring, no heights), which matches the
roofs on the Esri World Imagery aerial to a few metres, and way 279397179, the low range that closes the garden on
College Lane. Every part's corners are taken from those two outlines. Wikipedia (Bluecoat Chambers): H plan, central
block two storeys and five bays with a pedimented three-bay centre, wings three storeys, octagonal cupola with copper
cap, slate roofs; e-architect and ArchDaily for the new wing (gable roof over a first-floor performance box, galleries
along a garden colonnade). That the 2008 wing is the east rear range is read from those descriptions, the aerial
(a long gable roof on the garden's east side) and the bomb-damaged "East Wing from Hanover Street" of 1941; no plan
naming it was seen. Estimated: every height (wings and central block 10.5 m eaves under 3.5 m hipped roofs, cupola to
21.5 m, the 2008 wing 15 m to its ridge, the rear west range 10.5 m, the College Lane range 6 m).

Frame: h.site(0) at the pin: `along` runs north, `out` runs east, in metres. The pin lies on the central block.
"""

# OpenStreetMap way 279397159, corners as (east, north) metres from the pin, in its order.
V = [(12.0, -35.5), (11.5, -38.6), (-1.1, -35.9), (0.5, -28.7), (5.2, -5.7), (1.6, -6.5), (-2.2, -6.9),
     (-5.7, -6.7), (-6.1, -9.0), (-10.5, -8.2), (-10.2, -5.7), (-13.2, -4.7), (-18.8, -0.4), (-20.0, 0.5),
     (-21.1, -2.0), (-20.4, -2.8), (-24.1, -23.3), (-12.7, -25.8), (-14.3, -33.0), (-39.5, -27.2), (-38.2, -20.1),
     (-37.0, -13.9), (-30.8, -14.7), (-29.0, -4.3), (-35.4, -3.3), (-35.0, -1.4), (-33.9, 5.0), (-33.6, 7.2),
     (-27.6, 6.2), (-24.0, 5.6), (-23.5, 9.0), (-18.4, 39.3), (-14.6, 38.4), (-16.3, 29.1), (-11.3, 27.9),
     (-14.4, 7.9), (-6.3, 6.0), (2.3, 4.5), (6.2, 23.7), (13.8, 22.0), (16.1, 32.9), (25.8, 31.0)]
EAST_CUT = (18.1, -6.0)   # on the east side (41 to 0), where the 2008 wing meets the old east wing
SOUTH = [(-13.0, -26.0), (0.0, -29.0), (-1.0, -36.0), (-14.0, -33.0)]   # way 279397179
CUPOLA = (-5.5, 1.5)      # on the central block's ridge, behind the pediment


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    def idx(*ii):
        return [V[i] if isinstance(i, int) else i for i in ii]

    p = []
    # The front wings, three storeys under hipped slate roofs, framing the forecourt.
    p.append(part(ring(idx(30, 31, 32, 33, 34, 35)), 0, 14, 3.5, 'hipped'))
    p.append(part(ring(idx(37, 38, 39, 40, 41, EAST_CUT, 4)), 0, 14, 3.5, 'hipped'))
    # The central block, two tall storeys, with the 1821 bowed rear on the garden.
    p.append(part(ring(idx(35, 36, 37, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13)), 0, 14, 3.5, 'hipped'))
    # The pediment over the three middle bays of the front: a gable facing the forecourt, its ridge running back.
    p.append(part(ring([(-10.4, 7.3), (-1.6, 5.7), (-3.4, -4.0), (-12.2, -2.4)]), 0, 13.5, 2.5, 'gabled'))
    # The octagonal cupola: drum, open stage, copper cap.
    e, n = CUPOLA
    p.append(part(s.circle(n, e, 2.0, 8), 13, 16))
    p.append(part(s.circle(n, e, 1.7, 8), 16, 18.5))
    p.append(part(s.circle(n, e, 1.8, 8), 18.5, 21.0, 2.5, 'dome'))
    p.append(part(s.circle(n, e, 0.25, 6), 21.0, 22.0))
    # The 2008 wing on the garden's east side: brick box under a copper gable roof; a lower gallery strip on the garden.
    p.append(part(ring(idx(4, EAST_CUT, 0, 1, 2, 3)), 0, 15, 4.5, 'gabled'))
    p.append(part(ring([(0.5, -28.7), (4.2, -29.5), (8.4, -6.4), (5.2, -5.7)]), 0, 5))
    # The older rear range west of the garden and along Peter's Lane.
    p.append(part(ring(idx(13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29)), 0, 13.5, 3, 'hipped'))
    # The low range on College Lane that closes the garden.
    p.append(part(ring(SOUTH), 0, 6))

    o = [s.ring([(n, e) for e, n in V]), ring(SOUTH)]
    # Its mark: the forecourt front, two wings and the pedimented centre with its cupola.
    mark = ['.....#.....',
            '....###....',
            '....###....',
            '###.###.###',
            '###.###.###',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # The forecourt faces School Lane, to the north: the camera looks south over it.
    return {'o': o, 'p': p, 'v': 190, 'g': mark}
