"""Dia Chelsea, 535, 541 and 545 West 22nd Street, New York (three brick industrial buildings of the early twentieth
century; joined into one by Architecture Research Office, reopened April 2021; entrance at No. 537).

Three contiguous buildings on the north side of West 22nd Street between Tenth and Eleventh Avenues: at the east end
No. 535, a six-storey brick loft that holds the entrance, bookshop and talk space below and offices and library above;
then two single-storey brick galleries with bowstring-truss roofs, No. 541 (the former Alcamo Marble Works, a grey
roll-up door in the middle of its front) and No. 545 (a glass storefront at its west end). Sources: Wikipedia's article,
Interior Design's account of ARO's project (a six-storey building at the east end, two single-storey structures, new
skylights duplicating the originals), the four street views "Dia Chelsea 01.jpg" to "04.jpg" on Wikimedia Commons (the
whole front from across the street: one parapet line along both galleries, the loft rising beside them), Esri aerial
imagery (a three-by-three grid of square pyramidal skylights on No. 545; No. 541's roof lies in the loft's shadow, so
none is drawn there), and OpenStreetMap's outlines of the three buildings (ways 264656570, 264656584, 264656592, whose
house numbers are each one lot off: the loft is tagged 533, No. 541 is tagged 537). Those outlines match the aerial and
are kept as mapped. Published: six storeys and one storey. The loft's 29.6 m is the city's measured roof height carried
in OpenStreetMap; the galleries' 7.8 m walls are estimated from the photographs (about 1.8 times the roll-up door,
taken as 4.3 m), and the skylights (3.5 m square, 1.2 m high) from the aerial. `along` runs west-north-west along the
22nd Street front from the corner where the loft meets No. 541 (bearing 299); `out` runs north-north-east into the
block.
"""


def draw(h):
    s = h.site(299, 40.7478263, -74.0063376)
    part = h.part
    p = []
    # No. 535: the six-storey loft at the east end, flat roofed (mapped outline, with its small step at the back).
    loft = s.ring([(-22.9, 0), (0, 0), (0.1, 29.9), (0.1, 31.1), (-22.9, 31.1)])
    p.append(part(loft, 0, 29.6))
    # No. 541: the middle gallery, one storey behind a straight parapet.
    p.append(part(s.ring([(0, 0), (15.1, 0), (15.1, 12.2), (15.2, 29.9), (0.1, 29.9)]), 0, 7.8))
    # No. 545: the west gallery, one storey, its mapped outline notched at the sides and the back.
    g545 = s.ring([(22.8, 28.4), (16.5, 28.3), (16.4, 12.2), (15.1, 12.2), (15.1, 0), (38.2, 0), (38.2, 12.4),
                   (36.9, 12.4), (36.9, 27.3), (38.3, 27.3), (38.3, 30.2), (22.8, 30.2)])
    p.append(part(g545, 0, 7.8))
    # Its roof: nine square pyramidal skylights in three rows.
    for a in (21.4, 27.7, 34.2):
        for o in (10.2, 16.3, 21.6):
            p.append(part(s.box(a - 1.75, a + 1.75, o - 1.75, o + 1.75), 7.8, 9.0, 1.0, 'pyramidal'))
    o = [s.ring([(-22.9, 0), (38.2, 0), (38.2, 12.4), (36.9, 12.4), (36.9, 27.3), (38.3, 27.3), (38.3, 30.2),
                 (22.8, 30.2), (22.8, 28.4), (16.5, 28.3), (16.4, 12.2), (15.1, 12.2), (15.2, 29.9), (0.1, 29.9),
                 (0.1, 31.1), (-22.9, 31.1)])]
    # Its mark: the front from across the street, the low galleries (storefront, roll-up door) and the loft beside them.
    mark = ['.......####',
            '.......#.##',
            '.......####',
            '.......#.##',
            '.......####',
            '.......#.##',
            '###########',
            '#...##..###',
            '#...##..#.#',
            '#...##..#.#',
            '###########']
    # The front faces south-south-west onto 22nd Street, so the camera looks north-north-east.
    return {'o': o, 'p': p, 'v': 29, 'g': mark}
