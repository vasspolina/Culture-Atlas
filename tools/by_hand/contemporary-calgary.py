"""Contemporary Calgary in the Centennial Planetarium, 701 11 Street SW (McMillan Long and Associates, 1964 competition,
built 1966-67; later additions to the north and over the south plaza; renovated for Contemporary Calgary, opened 2020).

There was no mapped file. OpenStreetMap's way 495087804 ("Centennial Planetarium", Wikidata Q21188164, 13 m from the
pin) gives the outline, which fits Esri satellite imagery well. The volumes are placed on that imagery: the geodesic
dome of the star theatre (65 ft screen inside) on its drum to the west, the small observatory dome on a battered tower
at the northwest corner, the central bay with its round stair drum on the south side, the lecture-hall wing to the
northeast, the box to the north, the plaza deck to the southwest and the low south block by the east entrance.
Photographs used: the Wikimedia Commons aerial ("Calgary Centennial Planetarium Aerial Photo.jpg", seen from the
northwest), the 1970 postcard ("CentennialPlanetarium1970.jpg") and "Contemporary Calgary September 2020.png" (the east
entrance). No heights are published. All are estimated from those photographs: walls of the dome wing 7 m, the drum
9 m, the dome's top about 21 m, the lecture-hall wing about 13 m, the central bay 10.5 m, the stair drum 13 m, the north
box 10 m, the plaza deck 5 m. The KPMB / GGA expansion (east pavilion, new south and west buildings) is planned or
under construction, so it is left out. Plan positions are in metres east (e) and north (n) of the pin; `along` runs
north and `out` east in the frame.
"""

OUTLINE = [(-6.6, -29.6), (2.3, -27.9), (10.0, -28.0), (10.3, -25.7), (10.4, -13.3), (12.1, -6.3), (14.2, -0.4),
           (16.7, 4.2), (24.9, 9.0), (26.1, 8.2), (27.1, 8.2), (28.9, 9.4), (29.6, 11.5), (30.4, 13.2), (27.4, 15.5),
           (30.6, 19.4), (31.5, 20.5), (29.0, 21.6), (29.2, 22.3), (20.1, 25.3), (19.9, 26.4), (17.1, 27.4),
           (16.8, 28.8), (10.0, 31.2), (5.6, 26.5), (3.4, 26.4), (2.5, 28.9), (3.3, 35.6), (12.6, 39.1), (11.9, 40.9),
           (11.3, 42.8), (10.8, 44.1), (5.1, 60.0), (-27.0, 47.8), (-26.9, 47.4), (-19.1, 27.9), (-2.9, 33.4),
           (-0.6, 27.9), (-1.3, 27.4), (-2.2, 28.4), (-6.0, 25.4), (-6.5, 23.9), (-6.4, 22.2), (-8.5, 21.2),
           (-9.6, 22.8), (-14.1, 23.0), (-12.6, 18.8), (-13.9, 18.3), (-16.4, 21.9), (-19.9, 20.3), (-21.1, 21.5),
           (-26.0, 24.0), (-30.2, 23.6), (-36.3, 22.9), (-37.9, 20.9), (-39.7, 23.2), (-47.7, 23.7), (-50.0, 20.6),
           (-46.3, 13.4), (-43.5, 13.0), (-46.8, 10.2), (-43.8, 8.0), (-45.3, 7.5), (-42.9, 1.6), (-41.2, -1.6),
           (-42.4, -2.4), (-41.9, -4.1), (-40.9, -4.0), (-42.0, -9.2), (-49.8, -7.5), (-52.3, -17.9), (-53.0, -20.7),
           (-33.7, -25.0), (-33.0, -25.1), (-33.2, -26.0), (-27.3, -27.1), (-26.1, -27.3), (-22.9, -12.0),
           (-20.3, -11.0), (-14.8, -11.3), (-14.6, -7.5), (-8.1, -10.7), (-9.1, -12.7), (-6.5, -12.9), (-6.6, -15.8),
           (-9.5, -15.5), (-9.8, -23.9), (-7.0, -24.4), (-7.2, -28.1)]


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    def box(e0, e1, n0, n1):
        return ring([(e0, n0), (e1, n0), (e1, n1), (e0, n1)])

    def circle(e, n, r, k=36):
        return s.circle(n, e, r, k)

    p = []
    # The dome wing: low battered walls round the drum, the drum, a short band and the faceted dome.
    de, dn = -30.0, 6.5
    p.append(part(ring([(-50.0, 20.6), (-47.7, 23.7), (-39.7, 23.2), (-37.9, 20.9), (-36.3, 22.9), (-26.0, 24.0),
                        (-21.1, 21.5), (-16.4, 21.9), (-14.5, 18.0), (-14.5, -7.0), (-20.3, -11.0), (-24.0, -9.0),
                        (-41.0, -4.0), (-42.4, -2.4), (-41.2, -1.6), (-42.9, 1.6), (-45.3, 7.5), (-43.8, 8.0),
                        (-46.8, 10.2), (-43.5, 13.0), (-46.3, 13.4)]), 0, 7.0))
    p.append(part(circle(de, dn, 13.5, 8), 0, 9.0))
    p.append(part(circle(de, dn, 12.5, 16), 9.0, 11.0))
    p.append(part(circle(de, dn, 12.5, 16), 11.0, 21.0, 10.0, 'dome'))
    # Battered blocks round the drum, stepping in.
    for e0, e1, n0, n1 in ((-46.5, -40.5, 6.0, 12.5), (-43.0, -37.0, -4.0, 2.0), (-24.0, -17.0, -9.0, -4.0)):
        p.append(part(box(e0, e1, n0, n1), 0, 8.0))
        p.append(part(box(e0 + 1, e1 - 1, n0 + 1, n1 - 1), 8.0, 9.0))
    # The observatory: a battered tower at the northwest corner with its small dome.
    p.append(part(box(-52.0, -44.5, 16.5, 24.0), 0, 8.5))
    p.append(part(box(-51.0, -45.5, 17.5, 23.0), 8.5, 11.0))
    p.append(part(circle(-48.2, 20.2, 2.2, 16), 11.0, 13.5, 2.2, 'dome'))
    # The central bay, its raised skylight strips, and the round stair drum on the south side.
    p.append(part(ring([(-14.5, -7.5), (-8.1, -10.7), (-6.5, -12.9), (10.4, -13.3), (12.1, -6.3), (14.2, -0.4),
                        (16.7, 4.2), (5.0, 10.0), (3.4, 26.4), (-0.6, 27.9), (-2.2, 28.4), (-6.0, 25.4), (-6.4, 22.2),
                        (-8.5, 21.2), (-9.6, 22.8), (-14.1, 23.0), (-14.5, 18.0)]), 0, 10.5))
    p.append(part(ring([(-10.0, 11.0), (-3.0, 11.0), (-1.0, 28.0), (-6.0, 25.0), (-8.0, 21.0)]), 10.5, 12.5))
    p.append(part(box(-18.5, -11.0, 10.0, 22.0), 10.5, 12.0))
    p.append(part(circle(0.5, -12.0, 2.3, 16), 0, 13.0))
    # The lecture-hall wing to the northeast, a stepped top above its battered walls.
    p.append(part(ring([(16.7, 4.2), (24.9, 9.0), (28.0, 10.5), (28.5, 21.8), (20.1, 25.3), (19.9, 26.4), (17.1, 27.4),
                        (16.8, 28.8), (10.0, 31.2), (5.6, 26.5), (3.4, 26.4), (5.0, 10.0)]), 0, 11.0))
    p.append(part(ring([(16.0, 6.5), (25.5, 11.5), (26.0, 20.5), (11.0, 28.5), (6.5, 25.0), (7.0, 11.0)]), 11.0, 13.0))
    p.append(part(ring([(26.1, 8.2), (27.1, 8.2), (28.9, 9.4), (29.6, 11.5), (30.4, 13.2), (27.4, 15.5), (30.6, 19.4),
                        (31.5, 20.5), (29.0, 21.6), (28.5, 21.8), (28.0, 10.5)]), 0, 5.0))
    # The north box and the link to it.
    p.append(part(ring([(12.6, 39.1), (11.9, 40.9), (11.3, 42.8), (10.8, 44.1), (5.1, 60.0), (-27.0, 47.8),
                        (-26.9, 47.4), (-19.1, 27.9), (-2.9, 33.4), (3.3, 35.6)]), 0, 10.0))
    p.append(part(ring([(2.5, 28.9), (3.3, 35.6), (-2.9, 33.4), (-0.6, 27.9)]), 0, 6.0))
    # The plaza deck to the southwest, with the raised box on it.
    p.append(part(ring([(-49.8, -7.5), (-52.3, -17.9), (-53.0, -20.7), (-33.7, -25.0), (-27.3, -27.1), (-26.1, -27.3),
                        (-22.9, -12.0), (-24.0, -9.0), (-42.0, -9.2)]), 0, 5.0))
    p.append(part(box(-41.5, -34.0, -14.0, -5.5), 5.0, 8.0))
    # The low south block by the east entrance, with its taller middle.
    p.append(part(ring([(-6.6, -29.6), (2.3, -27.9), (10.0, -28.0), (10.3, -25.7), (10.4, -13.3), (-6.5, -12.9),
                        (-6.6, -15.8), (-9.5, -15.5), (-9.8, -23.9), (-7.0, -24.4), (-7.2, -28.1)]), 0, 6.0))
    p.append(part(box(-6.0, 6.0, -27.0, -17.0), 6.0, 7.5))
    o = ring(OUTLINE)
    # Its mark: the dome over the battered walls, the observatory's small dome on its tower in front.
    mark = ['....####...',
            '..########.',
            '.##########',
            '.##########',
            '.#.........',
            '###.#######',
            '###.#######',
            '###.#######',
            '###########']
    # Seen from the lawn to the west-northwest, as in the aerial photograph: the dome with the observatory before it.
    return {'o': [o], 'p': p, 'v': 125, 'g': mark}
