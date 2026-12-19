"""Dramaten, the Royal Dramatic Theatre, Nybroplan, Stockholm (Fredrik Lilljekvist, 1902 to 1908).

A five-storey block faced in white Ekeberg marble, about 50 m across its front to Nybroplan and 59 m deep back to
Almlofsgatan. On the front: the ground floor stands out as a portico under a long balcony; above it the main cornice,
the two rounded corner pavilions, and in the middle a raised bay with the sculpture group and the square drum and
dome over the auditorium (added during building so that the theatre would not be overshadowed by its neighbours).
Behind: office and dressing-room ranges round the stage, and the stage house, hipped, with a lantern, at the back.

OpenStreetMap maps it in good detail (way 24210110, named Dramaten, architect and Wikidata Q1140265; building parts
1593612195 to 1593612211, with heights and roof shapes): those 17 parts are kept here as they are, copied in below,
since assets/buildings/dramaten.json is overwritten by this file's output. Checked against Lilljekvist's elevation
"Fasad mot Nybroplan" (1904, Commons "Ritning Dramaten 1.jpg") scaled to the mapped front: main cornice about 20 m,
the middle bay about 21 to 24 m, the drum top about 26.5 m, the dome about 33 m, in line with the mapped 22.9, 23.4,
26.2 and 34.3 m; and against the photographs "Dramaten 2008a.jpg" (from Nybroplan) and "Dramaten 1940-talet.JPG".
Two changes from what the photographs show: the east corner pavilion carries a low copper dome, not a pyramid, and
the dome has a small lantern (about 1 m, estimated). No height is published; all come from OpenStreetMap or the
elevation. `along` runs west-north-west along the front, from the east corner; `out` runs north-north-east, back
from the front towards the stage house.
"""

MAPPED = [
    ([[18.076738,59.333086],[18.076931,59.333043],[18.077004,59.333128],[18.076993,59.333142],[18.076837,59.333176],[18.07681,59.333171],[18.076738,59.333086]], 0.0, 34.3, 8.1, 'dome'),
    ([[18.076412,59.333167],[18.076431,59.333137],[18.076498,59.333122],[18.076554,59.333132],[18.076576,59.333158],[18.076553,59.333188],[18.076491,59.333202],[18.076437,59.333199],[18.076412,59.333167]], 0.0, 23.0, 1.8, 'pyramidal'),
    ([[18.077205,59.33295],[18.077229,59.332957],[18.077266,59.333],[18.077244,59.333021],[18.077177,59.333036],[18.077124,59.333025],[18.077098,59.332995],[18.07712,59.332969],[18.077205,59.33295]], 0.0, 22.8, 1.8, 'pyramidal'),
    ([[18.07673,59.333077],[18.076533,59.333128],[18.076498,59.333122],[18.076518,59.333117],[18.076555,59.333094],[18.077069,59.332962],[18.077133,59.332967],[18.07712,59.332969],[18.077112,59.332979],[18.076727,59.333073],[18.07673,59.333077]], 0.0, 7.8, 0, ''),
    ([[18.076554,59.333132],[18.076533,59.333128],[18.07673,59.333077],[18.076809,59.333169],[18.076473,59.333244],[18.076437,59.333199],[18.076491,59.333202],[18.076553,59.333188],[18.076576,59.333158],[18.076554,59.333132]], 0.0, 22.9, 3.3, 'skillion'),
    ([[18.077002,59.333126],[18.076918,59.333028],[18.077112,59.332979],[18.077098,59.332995],[18.077124,59.333025],[18.077177,59.333036],[18.077244,59.333021],[18.077266,59.333],[18.077315,59.333057],[18.077002,59.333126]], 0.0, 22.9, 3.3, 'skillion'),
    ([[18.076756,59.333414],[18.076633,59.333441],[18.076473,59.333244],[18.076589,59.333218],[18.076756,59.333414]], 0.0, 23.4, 3.4, 'skillion'),
    ([[18.076589,59.333218],[18.076782,59.333175],[18.076949,59.333371],[18.076756,59.333414],[18.076589,59.333218]], 0.0, 23.0, 0, ''),
    ([[18.076949,59.333371],[18.076782,59.333175],[18.076809,59.333169],[18.076837,59.333176],[18.076993,59.333142],[18.077002,59.333126],[18.077033,59.33312],[18.0772,59.333315],[18.076949,59.333371]], 0.0, 24.7, 2.8, 'gabled'),
    ([[18.077033,59.33312],[18.077185,59.333086],[18.077352,59.333282],[18.0772,59.333315],[18.077033,59.33312]], 0.0, 23.1, 1.4, 'skillion'),
    ([[18.077185,59.333086],[18.077315,59.333057],[18.077482,59.333253],[18.077352,59.333282],[18.077185,59.333086]], 0.0, 23.1, 3.8, 'skillion'),
    ([[18.076723,59.333324],[18.076766,59.333314],[18.076836,59.333396],[18.076793,59.333406],[18.076723,59.333324]], 23.0, 25.7, 1.0, 'gabled'),
    ([[18.077239,59.333307],[18.07739,59.333485],[18.077027,59.333562],[18.076878,59.333387],[18.077239,59.333307]], 0.0, 32.0, 5.4, 'hipped'),
    ([[18.077029,59.333421],[18.077181,59.333387],[18.077243,59.333461],[18.077092,59.333494],[18.077029,59.333421]], 29.0, 35.5, 2.5, 'pyramidal'),
    ([[18.076878,59.333387],[18.077027,59.333562],[18.076774,59.333616],[18.076633,59.333441],[18.076878,59.333387]], 0.0, 25.4, 3.3, 'gabled'),
    ([[18.077239,59.333307],[18.077482,59.333253],[18.077636,59.333432],[18.07739,59.333485],[18.077239,59.333307]], 0.0, 25.5, 2.7, 'skillion'),
    ([[18.076738,59.333086],[18.076727,59.333073],[18.076916,59.333025],[18.076931,59.333043],[18.076738,59.333086]], 0.0, 23.4, 0, ''),
]
OUTLINE = [[18.076431,59.333137],[18.076412,59.333167],[18.076774,59.333616],[18.077636,59.333432],[18.077229,59.332957],[18.077205,59.33295],[18.077133,59.332967],[18.077069,59.332962],[18.076555,59.333094],[18.076518,59.333117],[18.076431,59.333137]]


def draw(h):
    part = h.part
    p = [part(ring, base, top, roof, shape) for ring, base, top, roof, shape in MAPPED]
    # The east corner pavilion: a low copper dome, as in the photographs, not the mapped pyramid.
    p[2] = part(MAPPED[2][0], 0.0, 23.2, 2.2, 'dome')
    # The lantern on the dome over the auditorium.
    ring = MAPPED[0][0][:-1]
    lon = sum(q[0] for q in ring) / len(ring)
    lat = sum(q[1] for q in ring) / len(ring)
    s = h.site(295, lat, lon)
    p.append(part(s.box(-1.3, 1.3, -1.3, 1.3), 33.6, 35.2, 0.8, 'dome'))
    # Its mark: the front to Nybroplan, the dome on its drum over the raised middle bay.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '...#.#.#...',
            '#..#####..#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Nybroplan: the front faces south-south-west, so the camera looks north-north-east.
    return {'o': [OUTLINE], 'p': p, 'v': 25, 'g': mark}
