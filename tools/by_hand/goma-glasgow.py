"""Gallery of Modern Art (GoMA), the former Royal Exchange, Royal Exchange Square, Glasgow (William Cunninghame's
mansion, 1778; rebuilt as the Royal Exchange by David Hamilton, 1827 to 1830; east attic by Hamilton, 1880; a gallery
since 1996).

The record is the building that OpenStreetMap maps as way 46738888 "Gallery of Modern Art" (Wikidata Q3094799), a
free-standing block in the middle of Royal Exchange Square. Its outline is used as mapped: about 60 m east to west and
24 m across. OpenStreetMap also maps the portico's columns and pediment, the round lantern, and the six-column screens
on the north and south sides. Their positions are used here; their heights, given in storeys, are not.

Sources: the Historic Environment Scotland listing LB32818 (east front an octostyle Corinthian portico with a
pediment; three storeys and an attic above the cornice at the east end under a slate mansard of 1880; a hexastyle
Corinthian screen on each side of the west part; a peristyle lantern on a base with clock faces, an open crown and a
shallow dome; a three-bay west end with an advanced middle bay). Photographs seen, all on Wikimedia Commons: "Wfm goma
glasgow" (straight on from Ingram Street), "Gallery of Modern Art, Glasgow, angled view, 2018-06-27" and "three-quarter
view, 2018-06-27" (from the south-east, showing the side, the attic and the mansard), "Gallery of Modern Art, Exchange
Square" (geograph 6196878, front), "View from the Lighthouse (5) - East" (geograph 2456657, the lantern from the west
at roof height) and "Glasgow rooftops - the GOMA" (geograph 3629355: glass pyramid rooflights and a glazed box on the
roof of the west part).

No heights are published. Estimated from the photographs, scaled from the mapped 22.3 m width of the portico and the
7.4 m mapped circle of the lantern, which stands 13 m behind the columns: the giant columns about 1.3 m thick, 9.4 m
tall on a 0.9 m stylobate; the entablature to 13 m; the pediment to 16.3 m; the attic to 16.5 m and its mansard to
20 m; the lantern base 20 to 25.5 m, its colonnade to 32 m, the crown to 34.5 m and the dome to 37 m, with the
weathervane to about 39 m. The west part stands to its cornice and parapet at 14 m. The glazed box and the rooflights
on it are placed from the two rooftop photographs and are estimates in plan and height.

Frame: h.site(281.4) at 55.8601, -4.2522, the south-east corner of the portico. `along` runs west-north-west down the
building's axis from the portico's columns to the west end; `out` runs north-north-east across it. The front columns
stand at along = 0, the portico wall at 7, the old mansion runs to 24.5 and Hamilton's west part to 59.
"""

LAT, LON, BEARING = 55.8601, -4.2522, 281.4

# The mapped outline (way 46738888), [lon, lat].
OUTLINE = [
    [-4.2522105, 55.8600267], [-4.2521408, 55.8602233], [-4.2522647, 55.8602363], [-4.2522725, 55.8602371],
    [-4.2522681, 55.8602483], [-4.2525292, 55.860279], [-4.2525306, 55.8602759], [-4.2525412, 55.8602772],
    [-4.2525444, 55.8602691], [-4.2525677, 55.8602709], [-4.2526093, 55.8602756], [-4.2526612, 55.8602814],
    [-4.2526572, 55.8602928], [-4.2529423, 55.8603241], [-4.2529463, 55.8603127], [-4.2530476, 55.8603238],
    [-4.2530483, 55.8603213], [-4.2530545, 55.8603221], [-4.2530571, 55.8603152], [-4.2530681, 55.8603166],
    [-4.2530834, 55.8602742], [-4.2530994, 55.8602763], [-4.2531281, 55.8601901], [-4.2531137, 55.8601881],
    [-4.2531284, 55.8601468], [-4.2531227, 55.8601456], [-4.2531258, 55.8601393], [-4.253119, 55.8601383],
    [-4.2531203, 55.8601343], [-4.2530128, 55.8601219], [-4.2530176, 55.8601084], [-4.2527329, 55.8600766],
    [-4.2527281, 55.8600902], [-4.2526713, 55.8600832], [-4.2526315, 55.8600784], [-4.2526081, 55.8600757],
    [-4.2526124, 55.8600654], [-4.2523485, 55.8600344], [-4.2523476, 55.8600363], [-4.2523396, 55.8600352],
    [-4.2523365, 55.8600424], [-4.2523319, 55.8600419], [-4.2522105, 55.8600267]]


def draw(h):
    s = h.site(BEARING, LAT, LON)
    part = h.part
    p = []
    # Old mansion (east), to the cornice; on it the 1880 attic and its slate mansard.
    p.append(part(s.box(7.0, 24.5, -9.0, 15.4), 0, 13.0))
    p.append(part(s.box(7.4, 24.2, -8.6, 15.0), 13.0, 16.5))
    p.append(part(s.box(7.4, 24.2, -8.6, 15.0), 16.5, 20.0, 3.5, 'mansard'))
    # Hamilton's west part, to the cornice and parapet; the advanced middle bay of the west end.
    p.append(part(s.box(24.5, 57.9, -7.6, 14.0), 0, 14.0))
    p.append(part(s.box(57.9, 59.0, -1.6, 8.1), 0, 14.0))
    # The hexastyle screens on the north and south sides, with their entablatures.
    for o, e0, e1 in ((-8.4, -9.1, -7.6), (14.7, 14.0, 15.4)):
        for a in (33.3, 36.5, 39.7, 42.9, 46.0, 49.2):
            p.append(part(s.circle(a, o, 0.6, 12), 0.6, 11.4))
        p.append(part(s.box(32.1, 50.3, e0, e1), 11.4, 13.4))
    # On the west part's roof: a glazed box and two rows of glass pyramid rooflights (positions estimated).
    p.append(part(s.box(25.5, 35.5, -4.0, 10.0), 14.0, 18.0))
    for o in (-1.5, 6.5):
        for a in (39.0, 42.5, 46.0, 49.5, 53.0):
            p.append(part(s.box(a - 1.3, a + 1.3, o - 1.3, o + 1.3), 14.0, 16.2, 2.2, 'pyramidal'))
    # The portico: stylobate and steps, eight columns across and two behind each end, entablature, pediment.
    p.append(part(s.box(-3.0, 7.0, -9.0, 15.1), 0, 0.9))
    cols = [-7.3 + 2.96 * i for i in range(8)]
    for o in cols:
        p.append(part(s.circle(0.0, o, 0.65, 12), 0.9, 10.3))
    for o in (cols[0], cols[1], cols[6], cols[7]):
        p.append(part(s.circle(3.05, o, 0.65, 12), 0.9, 10.3))
    p.append(part(s.box(-1.0, 7.4, -8.1, 14.2), 10.3, 13.0))
    q = part(s.box(-1.0, 7.4, -8.1, 14.2), 13.0, 16.3, 3.3, 'gabled')
    q[6] = 1   # ridge runs back from the pediment, along the axis
    p.append(q)
    # The lantern: channelled base with clocks, Corinthian peristyle, open crown, shallow dome, weathervane.
    ta, to = 12.9, 3.05
    p.append(part(s.box(ta - 4.0, ta + 4.0, to - 4.0, to + 4.0), 20.0, 25.5))
    p.append(part(s.circle(ta, to, 3.2, 24), 25.5, 32.0))
    p.append(part(s.circle(ta, to, 3.7, 24), 32.0, 34.5))
    p.append(part(s.circle(ta, to, 2.9, 24), 34.5, 37.0, 2.5, 'dome'))
    p.append(part(s.circle(ta, to, 0.4, 8), 37.0, 39.0, 2.0, 'cone'))
    # Its mark: the lantern over the pedimented portico of the Queen Street front.
    mark = ['.....#.....',
            '....###....',
            '....#.#....',
            '....###....',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Queen Street and Ingram Street, looking west-north-west at the portico.
    return {'o': [OUTLINE], 'p': p, 'v': 281, 'g': mark}
