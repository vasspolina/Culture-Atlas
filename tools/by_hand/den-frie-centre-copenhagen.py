"""Den Frie Udstillingsbygning, Oslo Plads 1, Copenhagen (J.F. Willumsen, 1898, a wooden exhibition building first
put up in Aborreparken; octagonal pavilion added by Willumsen 1905; taken down and rebuilt by Osterport station in
1913-14; wing by Tyge Hvass 1954; listed 1986, restored 2002).

Sources: the Danish and English Wikipedia articles (history, the 1905 octagon); OpenStreetMap's outline of the
building (way 113974090, named "Den Frie"); Esri World Imagery at zoom 19 (the roofs from above); and four photographs
on Wikimedia Commons ("Den frie udstilling 2005-01.jpg", "Kopenhagen - Den Frie Udstillingsbygning - panoramio.jpg",
"Den Frie Udstillingsbygning - Main entrance.jpg", "Den Frie Centre of Contemporary Art - Copenhagen - DSC07300.JPG").
From above the building is a long top-lit hall on a north-east to south-west axis, with a pair of square pavilions
across its north-east half and a pair of octagonal pavilions across its south-west half, each pavilion under a hipped
or eight-sided roof with a glazed top. The entrance is the north-east end towards Oslo Plads and the station: a
projecting bay under a tall pediment with the gilded Pegasus, low panelled walls with an attic band on either side.

No dimensions are published. Plan positions are the mapped outline, which matches the aerial. Estimated from the
photographs (door, cars, the pediment's slope): walls with their attic band 6.3 m; the entrance pediment's ridge 12 m;
the hall's ridge 11 m; the pavilion roofs to 10.3 m.

`along` runs north-east (bearing 43), down the hall towards the entrance; `out` runs south-east, towards the
Dag Hammarskjolds Alle side. The hall's middle line is at out = -1.2; the entrance front at along = 23, the
south-west end at along = -12.7. The pin stands on the north-east half of the building.
"""

OUTLINE = [[12.5871171, 55.6915273], [12.5871022, 55.691535], [12.5872381, 55.6916185], [12.5873106, 55.691581],
           [12.5873487, 55.6916045], [12.5875249, 55.6915135], [12.5874867, 55.69149], [12.5875544, 55.691455],
           [12.5874185, 55.6913715], [12.587411, 55.6913754], [12.5873827, 55.691358], [12.5873957, 55.6913513],
           [12.5873989, 55.6913087], [12.5873145, 55.6912568], [12.5872357, 55.6912529], [12.5871697, 55.691287],
           [12.5871702, 55.6913314], [12.5871078, 55.6912931], [12.586988, 55.6913551], [12.5870503, 55.6913934],
           [12.5869799, 55.6913891], [12.586914, 55.6914232], [12.5869089, 55.6914665], [12.5869934, 55.6915183],
           [12.5870738, 55.6915214], [12.5870921, 55.6915119]]

WALL = 6.3


def draw(h):
    s = h.site(43, 55.6914, 12.5872)
    part = h.part
    o = OUTLINE + [OUTLINE[0]]

    def octagon(a, b, half_a, half_o, cut):
        return s.ring([(a - half_a + cut, b - half_o), (a + half_a - cut, b - half_o), (a + half_a, b - half_o + cut),
                       (a + half_a, b + half_o - cut), (a + half_a - cut, b + half_o), (a - half_a + cut, b + half_o),
                       (a - half_a, b + half_o - cut), (a - half_a, b - half_o + cut)])

    p = []
    # The walls with their attic band, on the whole outline.
    p.append(part(o, 0, WALL))
    # The long top-lit hall, under a gabled roof.
    p.append(part(s.box(-12.7, 19.6, -6.4, 3.9), WALL, 11.0, 4.7, 'gabled'))
    # The entrance bay at the north-east end, pushed forward, under the Pegasus pediment.
    p.append(part(s.box(7.0, 23.0, -8.7, 6.3), WALL, 12.0, 5.7, 'gabled'))
    # The square pavilions across the north-east half, hipped roofs with glazed tops.
    p.append(part(s.box(6.8, 19.5, -14.8, -5.5), WALL, 10.3, 4.0, 'hipped'))
    p.append(part(s.box(6.9, 19.6, 3.0, 12.2), WALL, 10.3, 4.0, 'hipped'))
    # The octagonal pavilions across the south-west half (the 1905 octagon and its pair), eight-sided roofs.
    p.append(part(octagon(-2.9, -12.4, 7.4, 6.1, 3.4), WALL, 10.3, 4.0, 'pyramidal'))
    p.append(part(octagon(-3.0, 9.95, 7.4, 6.15, 3.4), WALL, 10.3, 4.0, 'pyramidal'))
    # Its mark: the entrance front, the pediment over the panelled attic band and the portal.
    mark = ['.....#.....',
            '....#.#....',
            '...#.#.#...',
            '..#.....#..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.........#',
            '#...###...#',
            '#...#.#...#',
            '###########']
    # The camera looks south-west at the entrance front on Oslo Plads.
    return {'o': [o], 'p': p, 'v': 223, 'g': mark}
