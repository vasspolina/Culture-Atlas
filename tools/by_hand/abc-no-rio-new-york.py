"""ABC No Rio, 156 Rivington Street, Lower East Side, New York. The organisation owns its lot. The 1880s tenement it
occupied from 1980 was demolished, and a new four-storey Passive House building by Paul A. Castrucci Architects went up in
its place (excavation July 2024, topped out autumn 2025, opening planned for late 2026 or early 2027). What is drawn here
is that new building, which now stands: a narrow concrete-block block faced in zinc and a planted vine screen, with a
solar canopy over the roof.

Sources: OpenStreetMap way 278276337 (name ABC No Rio, addr 156 Rivington Street, wikidata Q4650212; still tagged
landuse brownfield), whose ring is the lot used here: 7.36 m on Rivington Street, 26.2 m deep. Neighbours as mapped: 150
Rivington (way 278276328, 18.5 m) to the west, 158 Rivington (way 278276339, 17.6 m, about 15 m deep) to the east.
Photographs and drawings seen: the DCLA topping-out photograph beside the Castrucci rendering of the street front (6sqft,
Nov 2025), with the scaffolded frame rising to about the parapet of No. 158. Commercial Observer (Aug 2024): about 23 ft
wide, four storeys, an event space on the ground floor and lower level running the full depth of the lot, a stair at the
rear up to a rooftop courtyard over that event space, with skylights. EDC and the city's press release: four storeys, roof
garden, operable skylights.

Published: four storeys, 23 ft wide lot, ground floor running the full depth, rear rooftop courtyard, solar roof.
Estimated: the front block's height (16.5 m, a tall ground floor and three upper floors, level with No. 158 in the
photograph), its depth (16 m, about No. 158's depth; the courtyard takes the rest), the rear ground-floor height (5 m) and
the solar canopy (17.3 to 17.9 m, the full width, as in the rendering).

Frame: origin at the lot's east front corner on Rivington Street; along runs west-north-west along the street front
(bearing 291.8), out runs north-north-east into the lot. The record pin (40.719246, -73.985318) lies about 5 m east, on
No. 158; the building's centre is about 40.71936, -73.98537.
"""


def draw(h):
    s = h.site(291.756, 40.7192443, -73.9853756)
    W, D, FRONT = 7.36, 26.18, 16.0
    lot = s.box(0, W, 0, D)
    parts = [
        h.part(s.box(0, W, 0, FRONT), 0, 16.5, 0, 'flat'),          # four-storey front block
        h.part(s.box(0, W, FRONT, D), 0, 5.0, 0, 'flat'),           # ground-floor event space, courtyard on its roof
        h.part(s.box(0.1, W - 0.1, FRONT - 0.3, FRONT + 2.4), 5.0, 6.2, 0, 'flat'),  # rear stair and skylight head
        h.part(s.box(0, W, -0.4, FRONT - 1.0), 17.3, 17.9, 0, 'flat'),  # solar canopy over the roof
        h.part(s.box(0.3, 0.7, 1.0, 1.4), 16.5, 17.3, 0, 'flat'),     # canopy posts
        h.part(s.box(W - 0.7, W - 0.3, 1.0, 1.4), 16.5, 17.3, 0, 'flat'),
        h.part(s.box(0.3, 0.7, FRONT - 1.8, FRONT - 1.4), 16.5, 17.3, 0, 'flat'),
        h.part(s.box(W - 0.7, W - 0.3, FRONT - 1.8, FRONT - 1.4), 16.5, 17.3, 0, 'flat'),
    ]
    return {
        'o': [lot],
        'p': parts,
        'v': 22,
        'g': [
            '#########',
            '.#######.',
            '.#.....#.',
            '.#.#.#.#.',
            '.#.....#.',
            '.#.#.#.#.',
            '.#.....#.',
            '.#.#.#.#.',
            '.#######.',
            '.#.#.#.#.',
            '.#.#.#.#.',
        ],
    }
