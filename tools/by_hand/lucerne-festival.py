"""Lucerne Festival: its home is the KKL, Kultur- und Kongresszentrum Luzern, Europaplatz 1 (Jean Nouvel, 1995 to 2000).

The record's address and pin are the KKL, the festival's main venue, and no other record stands for the building.
Sources: OpenStreetMap (relation 1661451, the enclosed building, way 388651008, mapped 22 m tall; the roof, way
388652300, mapped 24 m), an Esri aerial view (both outlines fit it within a metre or two), the drone photograph
"Aerial view of KKL Luzern with Pilatus.jpg" (Wikimedia Commons, from the lake to the northeast), and published figures:
the roof 113 by 107 m and 12,000 square metres, its edge thinning almost to nothing (Luzern Tourism), the building 21 m
high and the concert hall itself 22 m high, 22 m wide and 46 m long (German Wikipedia), with two water channels
splitting the building into three blocks.

The roof keeps the mapped ring (114 by 108 m). The aerial view shows it as one plate over the lake-front half and
along the east side, overhanging the open forecourt toward the lake by about 14 m and the east side by 21 m; over the
southern half the three blocks show their own roofs between two glazed strips, which are the water channels. The
blocks' widths and the channels come from the aerial view: the congress and museum wing to the west (out -43.3 to
-30.3), the Luzerner Saal in the middle (-21.2 to 2.5), the concert hall to the east (10.2 to 43.3, with its foyers);
their lake-front ends are OSM's (the middle block set back behind the main entrance). Estimated: the roof plate from
22 to 24 m (top as mapped), the concert hall rising to the plate's top, the other two blocks at 19.5 and 18.5 m where
their roofs show, and every block filling up to the plate's underside where the plate covers it (the foyers).
`along` runs north toward the lake (bearing 354, square to the lake front); `out` runs east. The enclosure spans along
-42.7 to 57.7 and out -43.3 to 43.3; the roof along -42.7 to 71.3 and out -43.3 to 64.6; the pin is in the middle.
"""


def draw(h):
    s = h.site(354, 47.0503, 8.31211)
    part = h.part
    p = []
    south, under, top = -42.7, 22.0, 24.0
    edge = 17.0                      # where the plate's southern edge meets the blocks' own roofs
    # The three blocks: (out from, out to, lake-front end, height where its own roof shows).
    blocks = [(-43.3, -30.3, 57.1, 19.5),    # congress and museum wing (Kunstmuseum on the top floor)
              (-21.2, 2.5, 40.2, 18.5),      # Luzerner Saal, set back behind the main entrance
              (10.2, 43.3, 57.7, top)]       # concert hall and its foyers, the tallest
    for o0, o1, north, height in blocks:
        p.append(part(s.box(south, edge, o0, o1), 0, height))
        p.append(part(s.box(edge, north, o0, o1), 0, under))
    # The roof plate: over the lake-front half and down the east side, cantilevered over the forecourt and the quay
    # with nothing under it there; the blocks' own roofs show through it to the south.
    plate = s.ring([(south, 48.6), (south, 64.6), (71.3, 64.6), (71.3, -43.3), (edge, -43.3), (edge, 48.6)])
    p.append(part(plate, under, top))
    # The ground the building stands on: the mapped enclosure.
    outline = s.ring([(57.7, 7.2), (57.6, 43.2), (-42.7, 43.3), (-42.7, -43.3), (57.1, -43.0), (57.4, -27.1),
                      (40.2, -27.2), (40.4, 7.2)])
    # Its mark: the plate seen from the lake over the three blocks and the two channels, overhanging on the east (left).
    mark = ['###########',
            '###########',
            '..####.##.#',
            '..####.##.#',
            '..####.##.#']
    # Seen from the lake to the north-northeast, as in the drone photograph: the lake front and the east overhang.
    return {'o': [outline], 'p': p, 'v': 205, 'g': mark}
