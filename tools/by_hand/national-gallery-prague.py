"""National Gallery Prague: the Trade Fair Palace (Veletrzni palac), Dukelskych hrdinu 47, Prague 7 (Oldrich Tyl and
Josef Fuchs, 1925 to 1928; burnt 1974, reopened as the gallery's modern collection 1995).

The gallery runs several buildings; the record's pin stands in Veletrzni street just north of this one, its largest,
which the record names. OpenStreetMap maps it as a cadastral outline (relation 18088834) with building parts: an
eight-storey ring round a two-storey court, two nine-storey pieces either side of a light well at the north end. The
outline is kept as it is. Published: 130 m by 70 m and 37 m high (Czech Wikipedia), eight storeys (English Wikipedia).
From photographs (Wikimedia Commons, "Praha Veletrzni palac vychod.jpg", "Veletrzni palac, z krizovatky.jpg",
"Praha Veletrzni palac jih.jpg", "Veletrzni palac 01.jpg"): the long east front on Dukelskych hrdinu, with the main
entrance, is ribbon windows, a tall glazed ground floor and four bands, under a set-back top storey; the north front
on Veletrzni street is a plain block of punched windows the full eight storeys, wrapping round the north-east corner;
a narrower punched block stands at the south-east corner and rises above the roof; the south front on Heřmanova has
ribbon bands too. Estimated: the storey heights (eaves of the ribbon fronts 29 m, the punched blocks 33 m, the
raised pieces 36 to 37 m), the court roofed over at 12 m (the Great Hall, two storeys in OpenStreetMap), and the
Small Hall's glazed roof a little below the parapet. The west front on Veverkova was not seen; it stands at eight
storeys, as mapped. `along` runs north up Dukelskych hrdinu from the south-east corner; `out` runs east, so the
building lies at negative out, the east front at out = 0 and the west front at about out = -63 to -72.
"""


def draw(h):
    s = h.site(351.88, 50.100665, 14.432929)
    part = h.part
    # The west front is not square to the east one: about -71.6 at the south end, -63.3 at the north.
    def west(a):
        return -71.6 + (a - 3.9) * 8.2 / 117.2

    def quad(a0, a1, o_east, o_west=None):
        """A piece from along a0 to a1, from out = o_east westward to o_west (default: the west front)."""
        w0 = west(a0) if o_west is None else o_west
        w1 = west(a1) if o_west is None else o_west
        return s.ring([(a0, o_east), (a1, o_east), (a1, w1), (a0, w0)])

    p = []
    # The south wing on Heřmanova: ribbon bands to 29 m, a set-back top storey to 33 m.
    p.append(part(s.ring([(0, -10), (16, -10), (16, west(16)), (3.9, west(3.9)), (2.6, -45)]), 0, 29.0))
    p.append(part(s.ring([(4, -12), (14, -12), (14, west(14) + 4), (6, west(6) + 4)]), 29.0, 33.0))
    # The south-east corner: a narrow punched block that stands above the roof.
    p.append(part(s.box(0, 10, -10, 0), 0, 36.0))
    # The east front: ribbon windows to 29 m, the top storey set back 4 m, to 33 m.
    p.append(part(s.box(10, 114, -19, 0), 0, 29.0))
    p.append(part(s.box(10, 114, -19, -4), 29.0, 33.0))
    # The court behind it, roofed over: the Great Hall.
    p.append(part(s.box(16, 86, -49, -19), 0, 12.0))
    # The west wing on Veverkova, at the mapped eight storeys.
    p.append(part(quad(16, 86, -49), 0, 33.0))
    # The north end: eight storeys round the Small Hall's light well, with a taller piece either side of it.
    p.append(part(quad(86, 109, -42), 0, 33.0))
    p.append(part(s.box(86, 109, -42, -19), 0, 31.0))
    p.append(part(s.box(86, 109, -50, -42), 0, 37.0))
    p.append(part(s.box(86, 109, -20, -11.5), 0, 37.0))
    # The north block on Veletrzni street: punched windows, the full height, round the corner onto the east front.
    p.append(part(s.ring([(109, 0), (132.4, 0), (132.5, -63.3), (109, west(109))]), 0, 33.0))
    # The ground the building covers, as the cadastre outlines it.
    outline = [(108.7, 0.0), (104.5, 0.1), (15.6, 0.0), (0.0, 0.0), (0.0, -3.5), (0.0, -14.1), (2.9, -55.5), (3.3, -63.0),
               (3.5, -64.7), (3.9, -71.6), (121.1, -63.4), (125.3, -63.4), (132.5, -63.3), (132.4, 0.0)]
    o = s.ring(outline)
    # Its mark: the east front, ribbon bands between the punched end blocks, the top storey set back.
    mark = ['##.......##',
            '##.#####.##',
            '###########',
            '##.......##',
            '###########',
            '##.......##',
            '###########',
            '##.......##',
            '###########',
            '##.#.#.#.##',
            '###########']
    # Seen from Dukelskych hrdinu near the Veletrzni corner: the camera looks west-south-west at the east front.
    return {'o': [o], 'p': p, 'v': 250, 'g': mark}
