"""Gallerie d'Italia, Milan: the Palazzo della Banca Commerciale Italiana on Piazza della Scala (Luca Beltrami, 1906 to
1911), with the two palaces on Via Manzoni that the museum also occupies, Palazzo Brentani (Luigi Cantoni, 1829 to
1831) and Palazzo Anguissola Antona Traversi (Carlo Felice Soave, 1775 to 1778; facade Luigi Canonica, 1829). The
museum opened in them in 2012 (Italian Wikipedia, "Gallerie di piazza Scala").

There is no mapped file. OpenStreetMap maps the three palaces without heights: the bank as relation 6552702 (outer way
44447732, the glazed hall's court as way 342536095 and a light well as way 44447731), Palazzo Brentani as way
440457159 and Palazzo Anguissola as relation 6552701 (outer way 440457122, court way 253196161); their corners are kept
here. The museum's own node (Piazza della Scala 6) is the record's pin and lies in the bank's front wing, on the axis
of its pedimented centre. The unnamed way 440457172 behind the bank is left out: Esri World Imagery shows it to be
mostly a garden. Sources for the massing: Esri World Imagery (the glazed hipped roof in the large court, the attic
along the square, the tiled roofs of the two palaces) and photographs on Wikimedia Commons ("Veduta del Palazzo della
Banca Commerciale Italiana, piazza della Scala, Milano.jpg" and its "tre quarti da sinistra" companion, "Banca
Commerciale Italiana, Milan, Italy (9474228368).jpg", "Milan Comit.jpg", the last from the corner of Via Manzoni).
Published: architects and dates only. Estimated from the photographs, with people at the corner of Via Manzoni as
the scale: the bank's main cornice 21 m, its set-back attic 23.5 m, the corner blocks' attic 24.2 m, the pediment's
apex 24.8 m; the 13-bay facade of 1911 about 70 m long, centred on the pin, and the stretch beyond it to the south-east
a little lower (19 m); the courtyard wings 19 m; the glazed hall's roof about 12 m. The two Via Manzoni palaces' eaves
16 to 17 m under tiled roofs of 3 m.
`along` runs south-east along the facade on Piazza della Scala, from the corner of Via Manzoni (along = 0); `out`
runs south-west, so the building lies at negative `out`; the helper R takes (along, depth into the building).
"""

BANK = [[9.1912818, 45.4673686], [9.1911185, 45.4673091], [9.1911495, 45.4672544], [9.1911076, 45.4672365],
        [9.1910069, 45.4671229], [9.1910855, 45.4670877], [9.1912089, 45.4671254], [9.1912234, 45.4671066],
        [9.1912782, 45.4670281], [9.1911811, 45.4669988], [9.1910215, 45.4669507], [9.1907345, 45.4670876],
        [9.1906441, 45.4671298], [9.1904099, 45.467239], [9.1901037, 45.4673855], [9.190104, 45.4673972],
        [9.1901466, 45.4674373], [9.1901499, 45.4674355], [9.1902491, 45.4675263], [9.1902442, 45.4675295],
        [9.1903557, 45.4676347], [9.1903617, 45.4676312], [9.1904583, 45.4677184], [9.1904547, 45.4677196],
        [9.1904743, 45.4677365], [9.1905001, 45.4677628], [9.1906054, 45.4677073], [9.1905626, 45.46767],
        [9.1906391, 45.4676342], [9.1906392, 45.4676163], [9.1906818, 45.4675979], [9.1909665, 45.4674452],
        [9.1911171, 45.4673629], [9.1912577, 45.4674053], [9.1912818, 45.4673686]]
HALL = [[9.1905088, 45.4675203], [9.1904229, 45.4674309], [9.1904253, 45.4674035], [9.1905877, 45.467326],
        [9.1906445, 45.4673343], [9.1907211, 45.4674154], [9.1907154, 45.4674506], [9.1905557, 45.4675255],
        [9.1905088, 45.4675203]]
WELL = [[9.1907535, 45.4672382], [9.1908344, 45.4673242], [9.1909782, 45.4672594], [9.190888, 45.4671742],
        [9.1907535, 45.4672382]]
BRENTANI = [[9.190845, 45.4678495], [9.1909078, 45.4679117], [9.1909269, 45.4679251], [9.190945, 45.4679404],
            [9.1909128, 45.467957], [9.190984, 45.4680203], [9.1909945, 45.4680276], [9.1908532, 45.4681097],
            [9.1906179, 45.4678811], [9.1904926, 45.4677653], [9.1905001, 45.4677628], [9.1906054, 45.4677073],
            [9.1905626, 45.46767], [9.1906391, 45.4676342], [9.1906854, 45.4676796], [9.1906653, 45.4676885],
            [9.190845, 45.4678495]]
ANGUISSOLA = [[9.1912939, 45.4679679], [9.1910546, 45.4678879], [9.191011, 45.4679243], [9.1909961, 45.4679389],
              [9.1910565, 45.4679737], [9.190984, 45.4680203], [9.1909945, 45.4680276], [9.1908532, 45.4681097],
              [9.1909921, 45.4682381], [9.1911276, 45.468375], [9.1914307, 45.4682065], [9.1913835, 45.4681647],
              [9.1913885, 45.4681379], [9.1913669, 45.4681166], [9.1914642, 45.4680673], [9.1915029, 45.4680472],
              [9.1912924, 45.4679784], [9.1912939, 45.4679679]]
COURT = [[9.1911867, 45.4680595], [9.1910861, 45.4681105], [9.1910786, 45.4681399], [9.1911541, 45.4682091],
         [9.1911985, 45.4682131], [9.1912979, 45.4681636], [9.1912993, 45.4681385], [9.1912283, 45.4680659],
         [9.1911867, 45.4680595]]


def draw(h):
    s = h.site(124, 45.4673855, 9.1901037)     # the bank's corner on Via Manzoni and the square
    part = h.part

    def R(pts):
        return s.ring([(a, -d) for a, d in pts])

    def B(a0, a1, d0, d1):
        return s.box(a0, a1, -d1, -d0)

    p = []
    # The bank: everything it covers, round the hall's court and the light well, to the courtyard wings' height.
    p.append([[BANK, HALL, WELL], 0, 19.0, 0, '', None, 0])
    # The glazed hall in the large court, under its hipped glass roof.
    p.append(part(B(20.5, 35.5, 18, 30.5), 0, 12.0, 2.5, 'hipped'))
    # The marble wings on the square (the facade of 1911, 13 bays) and on Via Manzoni, to the main cornice.
    front = [(-0.7, 1.1), (0, 0), (70, 0), (70, 15), (16, 15), (16, 46.3), (12.0, 46.3), (12.4, 51.6), (2.2, 52.1),
             (1.9, 46.2), (1.4, 33.9), (0.6, 19.3), (-0.4, 6.7)]
    p.append(part(R(front), 0, 21.0))
    # The attic, set back behind the cornice.
    p.append(part(R([(1.2, 1.5), (68.5, 1.5), (68.5, 13.5), (14.5, 13.5), (14.5, 44.5), (3.4, 44.5), (2.0, 19)]), 21.0, 23.5))
    # The two corner blocks of the square's facade, their attic a little higher.
    p.append(part(B(0.3, 8, 0.3, 8), 21.0, 24.2))
    p.append(part(B(62, 70, 0.3, 8), 21.0, 24.2))
    # The pediment over the four giant Ionic columns at the centre, its ridge running back into the building.
    p.append(part(B(28, 42, 0, 16), 21.0, 24.8, 3.8, 'gabled'))
    # The stretch beyond the facade of 1911, towards Via Case Rotte, a little lower.
    p.append(part(R([(70, 0), (86.5, -0.1), (93.8, 11.3), (82.1, 15.4), (74.8, 15.2), (70, 15)]), 0, 19.5))
    # Palazzo Brentani on Via Manzoni, under a tiled hipped roof.
    p.append([[BRENTANI], 0, 17.0, 0, '', None, 0])
    p.append(part(R([(4.5, 54), (16.5, 54), (17.5, 75), (17.0, 96.5), (5.5, 97.5)]), 17.0, 20.0, 3.0, 'hipped'))
    # Palazzo Anguissola round its court, the wings under tiled roofs.
    p.append([[ANGUISSOLA, COURT], 0, 16.0, 0, '', None, 0])
    p.append(part(B(5.2, 15.8, 100.5, 134), 16.0, 19.0, 3.0, 'gabled'))
    p.append(part(B(15.8, 31, 124.5, 133.5), 16.0, 19.0, 3.0, 'gabled'))
    p.append(part(B(15.8, 31, 99, 109.2), 16.0, 19.0, 3.0, 'gabled'))
    p.append(part(B(30.6, 34.2, 99, 133), 16.0, 19.0, 3.0, 'gabled'))
    # Its mark: the facade on the square, attic, pediment over the columns, the arched ground floor.
    mark = ['.....#.....',
            '....###....',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Piazza della Scala: the facade faces south-west, so the camera looks north-east.
    return {'o': [BANK, HALL, WELL, BRENTANI, ANGUISSOLA, COURT], 'p': p, 'v': 34, 'g': mark}
