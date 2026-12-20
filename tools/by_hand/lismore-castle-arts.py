"""Lismore Castle, Lismore, Co. Waterford (1st Earl of Cork, 1612; William Atkinson, 1812-22; Joseph Paxton and
G. H. Stokes, from 1850). Lismore Castle Arts has the castle's west range, converted into a gallery in 2005.

There was no mapped file for this record. The outline is OpenStreetMap's (building multipolygon 13223684, inside the
historic=castle relation 13223647 "Lismore Castle"). The volumes come from that outline, Esri aerial imagery, the
National Inventory of Architectural Heritage survey (reg. 22809079: a quadrangle round a courtyard, two to five storeys;
a five-stage entrance tower and a three-stage flanking tower on the south range, a three-stage south-east corner tower
with a four-stage turret, the round King John's Tower on the east, the three-stage Flag Tower at the north-east corner
with a seven-stage round turret, an eight-bay two-storey west range), and two photographs from the Blackwater
(Wikimedia Commons, "Lismore Castle (Lismore, Co. Waterford).jpg" and the Photochrom "LOC ppmsca.52647") and one from
the upper garden ("Lismore Castle entrance IMAG4012.jpg", the pyramid-roofed tower). Stage and storey counts are
published; every height in metres is estimated from them and the photographs (about 4.2 m a stage), and the ground is
taken as level although the north side stands on a cliff over the river. Where along the south range the entrance tower
stands is estimated. The pin lies on the courtyard lawn, inside the quadrangle.
`along` runs east, `out` runs south, metres from the pin, as OpenStreetMap places the walls.
"""


def draw(h):
    s = h.site(90)
    part = h.part

    def B(e0, e1, n0, n1):
        return s.box(e0, e1, -n1, -n0)

    def C(e, n, r, k=16):
        return s.circle(e, -n, r, k)

    p = []
    # North range above the river: the main block with the banqueting hall, three storeys on the cliff side.
    p.append(part(B(-34, -7.5, 18, 26.6), 0, 13.0, 2.5, 'hipped'))
    p.append(part(B(-7.5, 11, 18, 38.8), 0, 16.0, 3.0, 'gabled'))
    p.append(part(B(11, 28, 18, 28.4), 0, 13.0, 2.5, 'hipped'))
    # Flag Tower at the north-east corner and its tall round turret.
    p.append(part(B(28, 41, 22, 34), 0, 22.0))
    p.append(part(C(39.8, 32.8, 2.3), 0, 29.0))
    # The north-west block and the tower that ends the river front on the west.
    p.append(part(B(-42.5, -28.5, 26, 35.6), 0, 14.0, 2.5, 'hipped'))
    p.append(part(B(-49.3, -42.5, 24, 37.8), 0, 19.0))
    p.append(part(B(-65, -49.3, 24.7, 37.8), 0, 11.0, 2.5, 'hipped'))
    p.append(part(B(-44.5, -34, 14.8, 24), 0, 11.0, 2.5, 'hipped'))
    # West range, the gallery: eight bays, two storeys, gabled, with a small round tower on its outer side.
    p.append(part(B(-34, -22, -23, 18), 0, 12.0, 4.0, 'gabled'))
    p.append(part(C(-36.2, 6.2, 2.2), 0, 14.5))
    # East range, with King John's Tower standing into the courtyard.
    p.append(part(B(25, 34.5, -28, 22), 0, 12.0, 3.5, 'gabled'))
    p.append(part(B(34.5, 36.6, -15.8, -6), 0, 9.0))
    p.append(part(C(22.3, -7.8, 2.4), 0, 17.0))
    # South range: the five-stage entrance tower with its pyramid roof, the flanking tower to the west,
    # the range to the east and the south-east corner tower with its turret.
    p.append(part(B(-22, 25, -30.5, -23), 0, 11.0, 2.5, 'hipped'))
    p.append(part(B(-21, -12, -32, -22), 0, 26.0, 5.0, 'pyramidal'))
    p.append(part(B(-33, -22, -36, -26), 0, 15.0))
    p.append(part(B(29.7, 36, -34, -23), 0, 15.0))
    p.append(part(C(32.8, -34.5, 1.8), 0, 19.0))
    # The south-west wing round the outer court.
    p.append(part(B(-57.8, -33, -29, -9.3), 0, 10.0, 3.0, 'gabled'))
    p.append(part(B(-78.4, -57.8, -27.8, -18.5), 0, 8.0, 3.0, 'gabled'))

    outline = [(-78.6, -27.6), (-78.3, -23.7), (-77.8, -18.2), (-57.9, -19.1), (-57.6, -9.1), (-41.2, -9.3), (-34.5, -9.4),
               (-34.1, 5.4), (-34.1, 6.9), (-33.8, 17.0), (-40.7, 17.0), (-40.6, 21.9), (-44.3, 21.9), (-44.9, 14.7),
               (-53.6, 14.9), (-59.2, 15.0), (-58.9, 24.6), (-65.3, 24.8), (-64.9, 38.1), (-49.2, 37.6), (-49.4, 31.4),
               (-42.5, 31.2), (-42.4, 35.9), (-28.4, 35.5), (-28.6, 26.6), (-7.7, 26.0), (-7.3, 39.1), (11.1, 38.6),
               (10.8, 28.5), (27.9, 27.9), (27.9, 33.9), (41.0, 33.9), (41.0, 21.9), (34.8, 21.9), (34.1, -6.0),
               (36.7, -6.0), (36.4, -15.8), (33.2, -15.7), (33.0, -28.1), (36.1, -28.0), (35.9, -33.9), (29.7, -34.1),
               (29.8, -30.7), (22.6, -30.9), (6.5, -30.4), (-23.0, -29.4), (-23.0, -36.1), (-32.9, -35.6),
               (-32.8, -32.8), (-32.7, -29.1)]
    o = [[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in outline]
    # Its mark: the river front, the Flag Tower and its turret on the left, the battlemented ranges, the west tower.
    mark = ['.#.........',
            '.#.........',
            '####.......',
            '####.....##',
            '####.#.#.##',
            '###########',
            '###########',
            '###########']
    # From the Blackwater, downstream to the north-east: the camera looks south-south-west at the river front.
    return {'o': [o + [o[0]]], 'p': p, 'v': 205, 'g': mark}
