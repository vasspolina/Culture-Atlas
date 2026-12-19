"""Usine Kugler, Avenue de la Jonction 19 / Rue de la Truite 4, Geneva: the former Kugler tap factory at the Pointe de
la Jonction, on the site of the Gardy works (Kugler there 1930-1996; now artists' studios and the Fonderie Kugler).

Sources: OpenStreetMap's outline of the complex (multipolygon 2178318, building=industrial) and of the low west hall
it names "Usine Kügler" (way 81446375), which both fit the swisstopo SWISSIMAGE 10 cm aerial view; the federal building
register (GWR), which gives Avenue de la Jonction 19 (the south block, built before 1919) three storeys and 1662 m2,
Rue de la Truite 4 (the north ring, 1919-45) 1215 m2, and the west hall one storey; a 2020 street photograph looking
south down Rue de la Truite (Wikimedia Commons, Dépôt TPG de La Jonction, 50520724736: the east wing, ground floor and
two upper floors under a low roof); the photograph of the chimney from the Jonction viaduct (Commons, "Toit et
cheminée de l'usine Kugler", 2012); a 1930s-50s aerial view of the Gardy and Kugler works (ETH-Bibliothek, LBS MH03-1229).
Plan positions are read off the aerial view. All heights are estimates: wings from the storey counts (about 11.5 m
to the eaves for three factory storeys), the chimney (about 38 m) from the length of its shadow in the aerial view.

The complex, north to south: a ring of three-storey wings with low grey roofs round a court (Rue de la Truite 4),
crossed in the middle by a lower gabled block, with small tiled buildings in the north half of the court and the brick
chimney in the south half; then the older south block (Avenue de la Jonction 19): a tall hipped block with dormers,
tiled side wings, a row of sawtooth sheds between them and a grey hipped block on the avenue. The single-storey hall
on the west side (the Fonderie side) is lower.

The frame is set at the pin with bearing 0: `along` runs north, `out` runs east, both in metres.
"""


def draw(h):
    s = h.site(0)
    part = h.part
    p = []

    def east_edge(n):
        # The east wall along Rue de la Truite, as OpenStreetMap maps it: from (-57.2, -1.9) to (58.9, 9.2).
        return round(-1.9 + (n + 57.2) * 11.1 / 116.1, 2)

    def west_edge(n):
        # The west wall south of the ring, from (6.5, -32.0) to (-58.3, -38.3); north of 6.5, on to (45.3, -28.2).
        if n >= 6.5:
            return round(-32.0 + (n - 6.5) * 3.8 / 38.8, 2)
        return round(-32.0 + (n - 6.5) * 6.3 / 64.8, 2)

    # The north ring (Rue de la Truite 4): three storeys, low hipped roofs.
    eave, top = 11.5, 13.0
    p.append(part(s.ring([(40, west_edge(40)), (45.3, -28.2), (58.9, 9.2), (40, east_edge(40))]), 0, top, top - eave, 'hipped'))
    p.append(part(s.ring([(-10, -5.0), (-10, east_edge(-10)), (40, east_edge(40)), (40, -5.0)]), 0, top, top - eave, 'hipped'))
    p.append(part(s.ring([(-10, west_edge(-10)), (6.5, -32.0), (40, west_edge(40)), (40, -20.0), (20, -20.0), (20, -21.5),
                          (-10, -21.5)]), 0, top, top - eave, 'hipped'))
    # The block across the court: two storeys under a gabled roof, ridge east-west.
    p.append(part(s.box(8.4, 20.0, -21.5, -5.0), 0, 11.0, 2.5, 'gabled'))
    # Small tiled buildings in the north half of the court: a hipped one with a glazed ridge, and two lower ones.
    p.append(part(s.box(21.6, 31.0, -19.5, -4.5), 0, 8.0, 3.0, 'hipped'))
    p.append(part(s.box(31.0, 35.0, -16.5, -6.0), 0, 6.5, 1.8, 'gabled'))
    p.append(part(s.box(35.0, 39.4, -16.5, -6.0), 0, 6.5, 1.8, 'gabled'))
    # The south half of the court: a low shed, and the brick chimney, tapering.
    p.append(part(s.box(-6.7, -1.0, -9.3, -4.6), 0, 4.0))
    p.append(part(s.circle(-3.0, -15.0, 1.7, 16), 0, 14.0))
    p.append(part(s.circle(-3.0, -15.0, 1.4, 16), 14.0, 28.0))
    p.append(part(s.circle(-3.0, -15.0, 1.1, 16), 28.0, 38.0))

    # The south block (Avenue de la Jonction 19): the tall hipped block with dormers at its north end...
    p.append(part(s.ring([(-10, west_edge(-10) + 3.0), (-10, east_edge(-10)), (-22, east_edge(-22)), (-22, -30.0)]), 0, 16.5, 4.0, 'hipped'))
    # ...a lower hipped range in front of it, facing the sheds...
    p.append(part(s.box(-27.6, -22.0, -28.0, -6.0), 0, 13.0, 3.0, 'hipped'))
    # ...the tiled side wings, ridges north-south...
    p.append(part(s.ring([(-22, -30.0), (-22, -25.7), (-57.6, -25.7), (-57.9, west_edge(-57.9) + 4.0), (-22, west_edge(-22) + 4.0)]),
                  0, 13.0, 4.0, 'gabled'))
    p.append(part(s.ring([(-22, -6.0), (-22, east_edge(-22)), (-57.2, east_edge(-57.2)), (-57.2, -10.7), (-27.6, -10.7),
                          (-27.6, -6.0)]), 0, 13.0, 4.0, 'gabled'))
    # ...a low lean-to along the west wall...
    p.append(part(s.ring([(-22, west_edge(-22)), (-22, west_edge(-22) + 4.0), (-57.9, west_edge(-57.9) + 4.0),
                          (-58.2, west_edge(-58.2))]), 0, 5.0, 1.0, 'skillion'))
    # ...five sawtooth sheds between the wings...
    for i in range(5):
        n1 = -27.6 - i * 4.24
        p.append(part(s.box(n1 - 4.24, n1, -25.7, -10.7), 0, 7.5, 2.0, 'gabled'))
    # ...and the grey hipped block on the avenue.
    p.append(part(s.box(-57.4, -48.8, -25.7, -10.7), 0, 11.5, 3.5, 'hipped'))

    # The single-storey hall on the west side (OpenStreetMap's "Usine Kügler"), with a lower south end.
    hall = [(7.3, -50.4), (6.4, -42.1), (7.4, -42.0), (6.5, -32.0), (-20.0, west_edge(-20.0)), (-20.0, -52.6)]
    p.append(part(s.ring(hall), 0, 8.0))
    p.append(part(s.ring([(-20.0, -52.6), (-20.0, west_edge(-20.0)), (-30.3, -35.0), (-29.9, -39.4), (-25.4, -38.8),
                          (-23.8, -53.1)]), 0, 4.5))

    # The ground: OpenStreetMap's outline of the complex and of the west hall, in metres (along, out) from the pin.
    complex_ = [(58.9, 9.2), (45.3, -28.2), (6.5, -32.0), (-30.3, -35.0), (-58.3, -38.3), (-58.1, -33.3), (-57.2, -1.9)]
    west = [(6.5, -32.0), (7.4, -42.0), (6.4, -42.1), (7.3, -50.4), (-23.8, -53.1), (-24.6, -45.8), (-25.0, -42.0), (-25.4, -38.8),
            (-29.9, -39.4), (-30.3, -35.0)]
    o = [s.ring(complex_), s.ring(west)]

    # Its mark: the long low works with the chimney standing above it.
    mark = ['......#....',
            '......#....',
            '......#....',
            '......#....',
            '......#....',
            '......#....',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the corner of Avenue de la Jonction and Rue de la Truite: the camera looks north-west.
    return {'o': o, 'p': p, 'v': 315, 'g': mark}
