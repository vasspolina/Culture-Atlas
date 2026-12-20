"""Frye Art Museum, 704 Terry Avenue, First Hill, Seattle (Paul Thiry, 1952; rebuilt and enlarged by Rick Sundberg of
Olson Sundberg Kundig Allen, 1997).

Sources: OpenStreetMap's multipolygon for the museum (relation tagged name=Frye Art Museum, wikidata Q5506587), whose
outline is right and square and is kept here with its two courtyards; the Wikipedia article (architects, dates); and
the Wikimedia Commons photographs "Frye Museum winter.jpg" and "Seattle - Frye Museum 01.jpg" (the Terry Avenue front
from across the street: a long colonnade of square concrete piers before low galleries and a glazed lobby, and behind
the lobby a concrete drum capped with a band of glass block), "Frye Art Museum, Seattle.jpg" (the concrete entrance
portal with the drum behind it) and "January 2023, Seattle - 030.jpg" (the plain grey gallery boxes on Boren Avenue,
the tallest bearing the large relief panel).

Plan dimensions come from the OpenStreetMap outline. Every height is an estimate from the photographs, scaled from a
storey and the people and cars in them: colonnade 6 m, galleries 7.5 to 8 m, the Boren Avenue boxes 9.5 m, the drum
14 m with its glass-block cap from 11 m. The drum's place (south end, behind the lobby) and its width (about 9 m) are
read from the photographs; the portal's place on the Terry Avenue front is a guess from the entrance photograph.

`along` runs up Terry Avenue from the south corner (towards Cherry Street) north-west towards Columbia Street; `out`
runs north-east from the Terry Avenue front into the block, towards Boren Avenue.
"""


def draw(h):
    lat, lon = 47.606857, -122.324254          # the south corner of the outline, on Terry Avenue
    s = h.site(328, lat, lon)
    part = h.part
    p = []
    # The colonnade along Terry Avenue: a thin roof on square piers, the whole frontage.
    p.append(part(s.box(0.0, 73.6, 0.0, 4.6), 5.3, 6.0))
    a = 1.0
    while a < 73:
        p.append(part(s.box(a, a + 1.0, 0.3, 1.7), 0, 5.3))
        a += 6.0
    # The entrance portal: a concrete frame before the lobby, at the south end.
    p.append(part(s.box(5.0, 6.6, -1.0, 3.0), 0, 6.8))
    p.append(part(s.box(11.4, 13.0, -1.0, 3.0), 0, 6.8))
    p.append(part(s.box(5.0, 13.0, -1.0, 3.0), 4.8, 6.8))
    # The glazed lobby at the south end, and the drum that rises behind it with its glass-block cap.
    p.append(part(s.box(0.7, 14.8, 4.6, 22.0), 0, 5.5))
    p.append(part(s.circle(9.0, 13.0, 4.6), 0, 11.0))
    p.append(part(s.circle(9.0, 13.0, 4.4), 11.0, 14.0))
    # The galleries along the courtyard and the north wing, round the north courtyard.
    p.append(part(s.box(14.8, 35.9, 9.5, 36.7), 0, 7.5))
    p.append(part(s.box(35.9, 46.3, 4.6, 36.7), 0, 7.5))
    p.append(part(s.box(46.3, 50.6, 4.6, 20.4), 0, 7.5))
    p.append(part(s.box(50.6, 60.2, 16.0, 20.4), 0, 7.5))
    p.append(part(s.box(60.2, 73.6, 4.6, 20.4), 0, 7.5))
    # Between the lobby and the Boren Avenue boxes.
    p.append(part(s.box(0.7, 14.8, 22.0, 36.7), 0, 8.0))
    p.append(part(s.box(3.3, 27.3, 36.7, 52.5), 0, 8.0))
    # The grey boxes on Boren Avenue, the tallest with the relief panel.
    p.append(part(s.box(3.3, 15.6, 52.5, 68.3), 0, 8.5))
    p.append(part(s.box(15.6, 29.6, 52.5, 76.5), 0, 9.5))
    p.append(part(s.box(27.3, 31.6, 57.3, 67.6), 0, 8.5))

    outer = [(73.6, 0.1), (73.6, 20.5), (46.3, 20.4), (46.2, 36.7), (27.3, 36.7), (27.3, 57.3), (29.0, 57.2), (29.0, 63.0),
             (31.6, 63.0), (31.6, 67.6), (29.5, 67.6), (29.6, 73.4), (21.7, 73.4), (21.7, 76.5), (15.6, 76.5), (15.6, 66.2),
             (13.2, 66.2), (13.2, 68.3), (3.3, 68.2), (3.3, 52.5), (2.0, 52.4), (2.1, 38.8), (3.2, 38.8), (3.3, 36.1),
             (0.6, 36.1), (0.7, 8.8), (1.8, 8.8), (1.8, 4.4), (0.0, 4.5), (0.0, 0.0)]
    court1 = [(14.8, 4.6), (14.7, 9.5), (35.9, 9.6), (35.8, 4.7)]
    court2 = [(60.2, 16.0), (60.1, 4.6), (50.6, 4.5), (50.6, 9.6), (52.4, 9.6), (52.3, 15.0), (51.0, 15.0), (51.0, 15.9)]
    o = [s.ring(outer), s.ring(court1), s.ring(court2)]
    # Its mark: the drum with its glass cap above the long colonnade.
    mark = ['.###.......',
            '.###.......',
            '.###.......',
            '.###.......',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from across Terry Avenue: the camera looks north-east at the colonnade and the drum.
    return {'o': o, 'p': p, 'v': 58, 'g': mark}
