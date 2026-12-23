"""Gibbes Museum of Art, 135 Meeting Street, Charleston, South Carolina (Frank Pierce Milburn, 1903 to 1905, Beaux-Arts,
built as the James S. Gibbes Memorial Art Gallery; galleries behind; restored to its 1905 layout, 2014 to 2016).

OpenStreetMap maps the building as way 173699965 'Gibbes Museum of Art' (135 Meeting Street, wikidata Q15221656), one
block of 17 m, with a dome part (way 1389422998, 20 m) drawn hard against the front. The outline is kept: it matches an
aerial photograph (Esri World Imagery) in size and shape, about 33 m along Meeting Street and 52 m deep, with the front
range on the street about 16 m deep (the notches in both side walls) and the larger flat-roofed galleries behind it.
The aerial view puts the dome in the middle of the front range, about 8 m behind the facade, not at the facade as the
mapped dome part has it, so the dome is placed from the aerial view and the street photographs (it rises behind the
pediment, set well back).
Photographs seen: Wikimedia Commons "GibbesMuseumofArt.jpg" (the front and north side from the south-east),
"135 Meeting Street.JPG" (the front from the south-east), the postcard "Gibbes Art Gallery c. 1907.PNG" (the front
square on) and the aerial view. The front is a rusticated ground floor with the door in the middle, a piano nobile
with four columns between pilastered end bays under a pediment over the middle three bays, an attic parapet over the
cornice, and behind the pediment the low copper dome over the rotunda with its stained-glass skylight, crowned by a
red cresting.
Published: nothing but the plan (OpenStreetMap's height of 17 m, the dome 20 m). Estimated from the square-on postcard
against the 28.5 m width of the front: cornice 14 m, attic parapet 15.7 m, pediment apex 18.3 m; the dome's drum to
17.3 m, the dome about 11 m across rising to 20.5 m and its cresting to 21.3 m; the galleries behind 14 m with a raised
skylight to 16 m (seen only from above, so its height is a guess).
Frame: h.site(354) at the front's south-east corner on Meeting Street (-79.931472, 32.778404): `along` runs north
along the Meeting Street front, `out` runs east towards the street, so the building lies at negative `out`; the
portico steps reach out = 3.6. In metres.
"""

LAT, LON = 32.778404, -79.931472


def draw(h):
    s = h.site(354, LAT, LON)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', across=0):
        q = part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[6] = across
        p.append(q)

    # The galleries behind the front range, on the mapped outline, and the raised skylight down their middle.
    rear = s.ring([(-4.4, -16.1), (28.9, -16.1), (29.2, -41.1), (28.3, -45.0), (19.2, -45.0), (19.3, -48.7),
                   (9.9, -48.7), (10.0, -44.1), (1.2, -44.2), (-4.4, -44.2)])
    p.append(part(rear, 0, 14.0))
    box(4.0, 24.0, -17.5, -37.0, 14.0, 16.0)
    # The front range on Meeting Street to its cornice, and the attic parapet over it.
    box(0.0, 28.6, -16.1, 0.0, 0, 14.0)
    box(0.3, 28.3, -15.8, -0.3, 14.0, 15.7)
    # The middle three bays stand forward a little, with the columns, under the pediment (its ridge runs back from the
    # street); the steps up to the door.
    box(6.4, 22.2, 0.0, 1.3, 0, 14.0)
    box(6.4, 22.2, -3.0, 1.3, 14.0, 18.3, 4.3, 'gabled', 1)
    box(7.3, 21.4, 1.3, 2.5, 0, 1.2)
    box(7.3, 21.4, 2.5, 3.6, 0, 0.6)
    # The rotunda's drum, the low copper dome over the stained-glass skylight, and the red cresting on top.
    p.append(part(s.circle(14.3, -8.5, 5.9), 15.7, 17.3))
    p.append(part(s.circle(14.3, -8.5, 5.5), 17.3, 20.5, 3.2, 'dome'))
    p.append(part(s.circle(14.3, -8.5, 1.6, 16), 20.3, 21.3))
    # Its mark: the front square on, the dome over the pediment, the four columns, the rusticated ground floor.
    mark = ['....###....',
            '...#####...',
            '.#########.',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Meeting Street: the camera looks west, square to the front.
    return {'o': [outline(s)], 'p': p, 'v': 264, 'g': mark}


def outline(s):
    """The ground the building covers: OpenStreetMap's outline of way 173699965, in this frame."""
    pts = [(1.2, -45.1), (7.5, -45.1), (7.5, -44.1), (10.0, -44.1), (9.9, -48.7), (19.3, -48.7), (19.2, -44.1),
           (21.5, -44.0), (21.5, -45.1), (28.3, -45.0), (28.4, -41.1), (29.2, -41.1), (29.0, -24.2), (28.2, -24.2),
           (28.0, -17.7), (28.9, -17.7), (28.8, -12.9), (26.4, -12.8), (26.3, -9.9), (28.7, -9.9), (28.5, 0.2),
           (25.5, 0.1), (25.4, 1.0), (22.2, 0.9), (22.2, 1.5), (21.4, 1.5), (21.5, 2.3), (20.6, 2.3), (20.6, 3.6),
           (8.3, 3.4), (8.3, 2.4), (7.3, 2.4), (7.2, 1.3), (6.4, 1.3), (6.4, 0.9), (3.2, 0.8), (3.1, 0.0), (0.0, 0.0),
           (-0.1, -10.6), (2.2, -10.5), (2.2, -12.6), (0.1, -12.6), (0.0, -16.2), (-4.4, -16.1), (-4.4, -44.2),
           (1.2, -44.2)]
    return s.ring(pts)
