"""Haus Wittgenstein (Stonborough House), Kundmanngasse 19 / Parkgasse 18, Vienna (Paul Engelmann and Ludwig
Wittgenstein, 1926-28).

OpenStreetMap's building (way 106609620) outlines the whole plot, house and garden together, about 39 by 31 m, so it is
not used. The plan here is taken from an Esri aerial view at zoom 19 (the flat roofs and their parapets measured in
metres, about 0.2 m a pixel), read against the construction plan of November 1926 signed by Engelmann and Wittgenstein
(reproduced by socks-studio): a service band with the stairs on the Kundmanngasse side (north-west), the hall and the
Saal in the middle with a terrace either side, the dining-room wing projecting south-west, the bedroom wing projecting
north-east to the garden, and the entrance, cloakroom and drawing room on the Parkgasse side (south-east). The plan's
22 m depth and 24 m width agree with the aerial view within about 1.5 m. Heights come from photographs on Wikimedia
Commons ("Stoneborough2.jpg" and "Stoneborough3.jpg" from the garden, "Kundmanngasse 19 Ansicht 1.jpg" and
"Ansicht 2.jpg" from the street, "Wittgenstein haus.jpg"): a three-storey middle block over a raised ground floor and
two-storey wings, the wings two thirds of its height. No heights are published; 13.2 m and 8.8 m are estimates from
storey counts and a person standing by the garden steps. The small roof terrace cut into the north corner of the high
block and the one-storey entrance strip on the Parkgasse side are read from the aerial view. The long single-storey
lodge along Kundmanngasse is a later building and is left out. `along` runs south-east (bearing 128) along the garden
front, from the Kundmanngasse end (along -6) to the Parkgasse front (along 13); `out` runs south-west, from the garden
side (out -13) to the dining-room wing (out 12).
"""


def draw(h):
    s = h.site(128, 48.203458, 16.394155)
    part = h.part
    hi, lo = 13.2, 8.8
    p = []
    # The high block: three storeys over the hall, the Saal, the stairs and the rooms towards Parkgasse.
    p.append(part(s.ring([(-4.7, -7), (13, -7), (13, 4), (-6, 4), (-6, -3), (-4.7, -3)]), 0, hi))
    # The roof terrace in its north corner, a storey lower.
    p.append(part(s.box(-6, -4.7, -7, -3), 0, lo))
    # The bedroom wing projecting to the garden, and the dining-room wing projecting south-west.
    p.append(part(s.box(-6, 0, -13, -7), 0, lo))
    p.append(part(s.box(-6, 0, 4, 12), 0, lo))
    # The two-storey band in front of the hall on the south-west side, over the covered part of that terrace.
    p.append(part(s.box(0, 12, 4, 8.5), 0, lo))
    # The one-storey entrance strip along the Parkgasse front.
    p.append(part(s.box(13, 14.2, -1.5, 4), 0, 4.0))
    # The raised terraces: on the garden side between the wings, and on the south-west side.
    p.append(part(s.box(0, 7.5, -12.7, -7), 0, 1.0))
    p.append(part(s.box(0, 9, 8.5, 12.3), 0, 1.0))
    o = s.ring([(-6, -13), (0, -13), (0, -7), (13, -7), (13, -1.5), (14.2, -1.5), (14.2, 4), (12, 4), (12, 8.5),
                (0, 8.5), (0, 12), (-6, 12)])
    # Its mark: the garden front, the high block with the lower bedroom wing before it and the terrace below.
    mark = ['#######....',
            '##.##.#....',
            '#######....',
            '###########',
            '##.##.##.##',
            '###########',
            '#.......#.#',
            '###########']
    # Seen from the garden, as in the photographs of 1929 and today: the camera looks south-west.
    return {'o': [o], 'p': p, 'v': 218, 'g': mark}
