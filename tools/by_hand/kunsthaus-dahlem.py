"""Kunsthaus Dahlem, Käuzchensteig 8, Berlin-Dahlem: the former state studio (Staatsatelier) of Arno Breker.

Hans Freese, built 1939 to February 1942 by Carl Burchardt, of yellow Rüdersdorf brick; opened as the Kunsthaus Dahlem
in June 2015. Three sections (German Wikipedia): a central studio block, an east wing (Bernhard Heiliger's studio from
1949, run with the Bernhard-Heiliger-Stiftung, whose works are shown there) and a west wing. One building, so it is drawn
once here, the Heiliger wing included.

Sources: the OpenStreetMap outline (way 32212224, "Kunsthaus Dahlem", from the Berlin Geoportal house outlines) and the
small "Ateliergebäude am Käuzchensteig" (way 112235457) that closes the east wing; Commons photographs "BrekerAtelier.jpg"
(courtyard side: a taller block with one high window at its end, a lower long run of tall windows), "Dahlem Käuzchensteig
Kunsthaus Dahlem" and its -002/-004 (garden side: tall studio windows, cornice and low attic, flat roofs; from the east
the two-storey wing with a balustrade in front of the hall's white end wall), and "Berlin - Bernhard-Heiliger-Stiftung
- 20220929120532" (the long blank street wall on Käuzchensteig with the entrance, the two-storey wing at its far end).
No heights are published: all are estimated from door and window sizes in the photographs (hall about 13 m at its taller
east end and 10.5 m along the lower west run, east wing 8 m, west wing 7.5 m). Plan positions are from the mapped outline.

Frame: origin at the pin, which sits inside the central block; `along` runs east-south-east (bearing 113) with the long
facades, `out` runs south-south-west towards Käuzchensteig, which passes at about out +21. The studio windows face
north-north-east (out negative), onto the garden.
"""


def draw(h):
    s = h.site(113)
    P = h.part
    outline = [[[13.2740837, 52.4664703], [13.2740869, 52.4664748], [13.2739685, 52.466506], [13.2739211, 52.4664392],
                [13.27391, 52.4664236], [13.2737765, 52.4664588], [13.2737472, 52.4664665], [13.2736955, 52.4663936],
                [13.2738955, 52.4663409], [13.2739219, 52.4663782], [13.2741518, 52.4663177], [13.2743854, 52.4662562],
                [13.2743589, 52.4662188], [13.2744378, 52.466198], [13.2745595, 52.466166], [13.2746109, 52.4662384],
                [13.2745881, 52.4662444], [13.2745148, 52.4662637], [13.2744892, 52.4662704], [13.2744479, 52.4662813],
                [13.2745063, 52.4663635], [13.2743892, 52.4663944], [13.2743865, 52.4663906], [13.2740837, 52.4664703]]]
    parts = [
        # central studio block: lower west run, with cornice and a slightly inset attic
        P(s.ring([(-25.0, -8.3), (-16.2, -8.0), (1.0, -7.8), (1.0, 6.2), (-22.3, 6.1), (-22.4, 1.7), (-25.0, 1.7)]), 0, 9.6),
        P(s.ring([(-24.6, -7.9), (-16.2, -7.6), (1.0, -7.4), (1.0, 5.8), (-22.0, 5.7), (-22.0, 2.1), (-24.6, 2.1)]), 9.6, 10.5),
        # the taller great studio at the east end
        P(s.ring([(1.0, -7.8), (6.1, -7.7), (14.8, -7.9), (14.7, 2.1), (11.9, 2.1), (11.9, 6.3), (1.0, 6.2)]), 0, 12.0),
        P(s.ring([(1.0, -7.4), (6.1, -7.3), (14.4, -7.5), (14.4, 5.9), (1.0, 5.8)]), 12.0, 13.0),
        # east wing, Heiliger's studio: two storeys behind a balustrade parapet
        P(s.box(11.9, 26.8, 2.1, 10.9), 0, 7.2),
        P(s.box(12.1, 26.6, 2.3, 10.7), 7.2, 8.0),
        # west wing, lower
        P(s.box(-37.1, -22.4, 1.7, 10.6), 0, 7.0),
        P(s.box(-36.9, -22.6, 1.9, 10.4), 7.0, 7.5),
    ]
    mark = [
        '.......####',
        '.......####',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
    ]
    return {'o': outline, 'p': parts, 'v': 215, 'g': mark}
