"""Palazzo Grassi, Venice (Giorgio Massari, about 1748 to 1772; renovated by Gae Aulenti, 1983 to 1986, and Tadao Ando, 2005).

The record covers two buildings of the Pinault Collection about 500 m apart; its pin stands at San Samuele, by Palazzo
Grassi, so Palazzo Grassi is the one drawn here. Punta della Dogana, across the Grand Canal at the tip of Dorsoduro, is
not drawn. The Teatrino behind the palazzo (Ando, 2013) is a separate building and is left out.

OpenStreetMap outlines the palazzo (way 173619525) but gives no height. The outline is kept: about 34 m along the
Grand Canal and 51 m back along Campo San Samuele, narrowing to about 21 m at the rear. Over it stand the front block on
the canal, the rear block and the two side wings round the central colonnaded court, which Aulenti glazed over and Ando
hung with a velarium; the court is drawn as a lower glazed volume. Heights are estimated from the Commons photograph of
the canal and campo facades (Palais_Grassi.jpg): a rusticated ground floor with its mezzanine, two piani nobili and an
attic behind the bracketed cornice, about 25 m to the cornice, under a hipped tile roof of about 4 m; no height is
published. The court's size (about 12 m square) is estimated.

`along` runs north up the Grand Canal facade from its corner on Campo San Samuele; `out` runs east-north-east, inland,
away from the canal.
"""


def draw(h):
    s = h.site(348, 45.4336007, 12.3276741)
    part = h.part
    cornice, roof = 25.0, 4.0

    # The two side walls, as OpenStreetMap maps them: the campo side leans in by about 7 m over 51 m, the north
    # side by about 6 m.
    def south(o):
        return 0.135 * o

    def north(o):
        return 34.0 - 0.12 * o

    def block(o0, o1, a0=None, a1=None):
        pts = [(south(o0) if a0 is None else a0, o0), (north(o0) if a1 is None else a1, o0),
               (north(o1) if a1 is None else a1, o1), (south(o1) if a0 is None else a0, o1)]
        return s.ring(pts)

    outline = [[s.at(18.4, 50.5), s.at(6.9, 51.3), s.at(4.4, 32.0), s.at(1.9, 12.4), s.at(0.0, 0.0),
                s.at(34.0, -0.2), s.at(33.5, 5.1), s.at(32.4, 20.6), s.at(31.6, 26.4), s.at(27.9, 49.8),
                s.at(18.4, 50.5)]]
    p = []
    # Front block on the Grand Canal, rear block, and the two wings beside the court.
    p.append(part(block(0, 17), 0, cornice + roof, roof, 'hipped'))
    p.append(part(block(30, 50.5), 0, cornice + roof, roof, 'hipped'))
    p.append(part(block(17, 30, None, 11.5), 0, cornice + roof, roof, 'hipped'))
    p.append(part(block(17, 30, 23.0, None), 0, cornice + roof, roof, 'hipped'))
    # The glazed court between them.
    p.append(part(s.box(11.5, 23.0, 17, 30), 0, 21.0))
    # Chimney stacks along the roof, as in the photograph.
    for a, o in ((3, 4), (13, 3), (24, 3), (31, 5), (4, 22), (30, 24), (6, 40), (27, 42)):
        p.append(part(s.box(a - 0.6, a + 0.6, o - 0.6, o + 0.6), cornice, cornice + roof + 2.0))

    # Its mark: the stone canal front, cornice and roof, water portal at the foot.
    mark = ['...........',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#']
    # Seen from the Grand Canal (Ca' Rezzonico side), looking east-north-east at the canal front.
    return {'o': outline, 'p': p, 'v': 78, 'g': mark}
