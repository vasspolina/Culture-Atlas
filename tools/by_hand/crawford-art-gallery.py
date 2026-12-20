"""Crawford Art Gallery, Emmet Place, Cork: the old Custom House (1724), the Crawford School of Art range by Arthur and
Henry Hill (1884), and Erick van Egeraat's wing on Half Moon Street (completed 2000).

The building stands on the west side of the Emmet Place square, which was King's Dock until it was filled in. Its east
front, facing the square, is in three pieces, north to south: the seven-bay, three-storey red-brick Custom House with
breakfront end bays and a hipped slate roof; the octagonal brick turret with its green copper spire (north-east corner
of the 1884 range); and the short entrance face of the 1884 range with its round-arched doorways. The 1884 range, twelve
bays and three storeys behind a brick and limestone balustrade, runs south-west from there. Van Egeraat's wing fills the
wedge-shaped former courtyard in the north-west against Half Moon Street and the Opera House: a glazed ground floor
under a bulging, brick-clad upper volume.

Sources: the OpenStreetMap outline (way 174496082, 'Crawford Art Gallery'), whose east edge records the turret's bump
and the Custom House breakfronts; the National Inventory of Architectural Heritage records 20512753 (Custom House: seven
bays, three storeys, breakfront end bays, hipped roofs, chimneystacks) and 20512754 (1884 range: twelve bays, three
storeys, octagonal north-east turret, balustraded parapet, north-west extension); Wikimedia Commons photographs of the
east front from the square, the 1884 corner from the south-east, the entrance from Opera Lane, and the van Egeraat
wing's bulge. Bay and storey counts are published; every height is estimated from the photographs (Custom House eaves
about 12.5 m, ridge 16.5 m; 1884 parapet 15 m; spire tip about 21.5 m; van Egeraat wing about 13.5 m). The depths of
the Custom House (about 15 m) and of the 1884 range (12 m) are estimated. The Grafton Architects extension under
construction on Half Moon Street (2024 onwards) is not drawn.

Frame: bearing 0 at the pin, so `along` runs north and `out` runs east; the pin is in the square about 20 m east of the
east front.
"""


def draw(h):
    s = h.site(0)
    P = h.part

    def R(pts):            # points given as (east, north) metres from the pin
        return s.ring([(n, e) for e, n in pts])

    def B(e0, e1, n0, n1):
        return R([(e0, n0), (e1, n0), (e1, n1), (e0, n1)])

    parts = []
    # back-of-house galleries filling the old courtyard between the ranges (sculpture gallery and links)
    parts.append(P(R([(-61.2, -30.1), (-24.0, -12.5), (-23.2, -9.5), (-38.0, -9.5), (-38.0, 14.0), (-42.4, 14.1),
                      (-42.6, 11.9), (-58.6, 13.7), (-59.8, -7.4), (-60.9, -14.7)]), 0, 9))

    # Custom House, 1724: main block, hipped roof running north-south
    parts.append(P(B(-38.0, -23.2, -9.5, 19.2), 0, 16.5, 4, 'hipped'))
    # breakfront end bays on the east front
    parts.append(P(B(-23.2, -21.3, -9.5, -2.8), 0, 12.5))
    parts.append(P(B(-23.2, -19.3, 9.8, 19.2), 0, 12.5))
    # chimneystacks
    parts.append(P(B(-25.5, -23.8, 15.5, 17.5), 12, 18.3))
    parts.append(P(B(-36.5, -34.8, 15.5, 17.5), 12, 18.3))
    parts.append(P(B(-25.5, -23.8, -7.5, -5.5), 12, 17.8))

    # 1884 range (Arthur and Henry Hill): long south-east front behind a balustrade, entrance face on Emmet Place
    ring84 = R([(-55.1, -40.6), (-26.0, -27.9), (-22.4, -25.3), (-18.3, -23.6), (-22.3, -14.4), (-24.0, -12.5),
                (-61.2, -30.1), (-60.3, -31.9)])
    parts.append(P(ring84, 0, 15))
    # slate roof behind the parapet
    parts.append(P(R([(-53.5, -37.5), (-22.5, -23.3), (-24.5, -16.0), (-58.0, -31.0)]), 14, 17, 3, 'hipped'))

    # octagonal turret at the junction, with its copper spire
    parts.append(P(s.circle(-12.0, -21.6, 2.6, 8), 0, 15.5))
    parts.append(P(s.circle(-12.0, -21.6, 2.7, 8), 15.5, 21.5, 6, 'pyramidal'))

    # van Egeraat wing, 2000: glazed ground floor, bulging brick volume above, overhanging Half Moon Street
    parts.append(P(B(-59.5, -42.6, -15.0, 12.0), 0, 5))
    parts.append(P(R([(-60.5, -14.0), (-57.0, -16.5), (-46.0, -16.0), (-42.6, -13.0), (-42.6, 11.5),
                      (-47.0, 12.5), (-58.0, 12.0), (-61.0, 8.0), (-61.5, -3.0)]), 5, 13.5, 2, 'round'))

    outline = R([(-59.3, -31.6), (-55.1, -40.6), (-26.0, -27.9), (-22.4, -25.3), (-18.3, -23.6), (-22.3, -14.4),
                 (-21.4, -14.0), (-20.6, -11.8), (-21.3, -10.0), (-22.2, -9.5), (-21.3, -2.8), (-23.2, -2.7),
                 (-21.2, 9.8), (-19.3, 9.5), (-18.2, 19.2), (-37.8, 21.7), (-38.8, 13.8), (-42.4, 14.1),
                 (-42.6, 11.9), (-58.6, 13.7), (-59.8, -7.4), (-60.9, -14.7), (-61.4, -28.0), (-61.2, -30.1)])

    return {
        'o': [outline],
        'p': parts,
        'v': 280,
        'g': [
            '.#.........',
            '.#.........',
            '###........',
            '###.....##.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########',
        ],
    }
