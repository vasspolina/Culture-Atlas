"""Zanabazar Museum of Fine Art, Juulchin Street, Chingeltei District, Ulaanbaatar (built 1913 to 1914 as a Russian
merchant's two-storey trading house; museum since 1966).

The record's pin (47.919, 106.917) is rounded and lies about 560 m east-south-east of the building, near the Modern Art
Gallery. The building is OpenStreetMap way 219748545 "Занабазарын музей" (wikidata Q2370206), on the north side of
Juulchin Street at the corner of the lane to Barilgachdyn Square. It is drawn where it stands.

Sources: the OpenStreetMap outline (an L: a long range on Juulchin Street, about 57 m by 21 to 26 m, with a narrow back
wing at its east end running north), which matches the Esri World Imagery aerial to about 2 m and is kept as `o`.
Photographs seen: Wikimedia Commons "The Fine Arts Zanabazar Museum" (2024, from the south-west corner), "Zanabazar
Fine Arts Museum" (2011, the west front) and "ZanabazarMuseum" (the south-west corner). They show a two-storey
rendered building: the west front, six bays, with a four-column portico and a balcony on it, under a hipped metal roof
with curved eaves, a shaped parapet with the Soyombo rising at the back of that roof; and a long two-storey range of
about thirteen bays down Juulchin Street. The aerial divides the roofs: the front block's hipped roof (about 13 m deep),
a taller gabled hall behind the street range, a lower street range, and the hipped east range with its back wing.
Published: two storeys, 1913 to 1914 (museum site). Estimated from the photographs: eaves 10 m on the front block and
9.5 m elsewhere, roof ridges 12 to 14 m, the Soyombo parapet 15 m, the portico 5 m.

Frame: h.site(85.3) at the building's south-west corner: `along` runs east along Juulchin Street, `out` runs south
(negative out is north, into the block), in metres.
"""

LAT, LON = 47.9199815, 106.9093014


def draw(h):
    s = h.site(85.3, LAT, LON)
    P = h.part
    p = [
        # west front block, two storeys, hipped roof
        P(s.box(0, 13, -26.3, 0), 0, 14, 4, 'hipped'),
        # Soyombo parapet rising at the back of the front block's roof
        P(s.box(12.4, 13.4, -17.6, -8.6), 9.5, 15.2, 1.2, 'gabled'),
        # low annex north of the hall, at the front block's back corner
        P(s.box(13, 18, -26, -21.5), 0, 8, 0, 'flat'),
        # gabled hall behind the street range
        P(s.box(13, 44, -21.5, -9), 0, 13, 3.5, 'gabled'),
        # street range on Juulchin Street
        P(s.box(13, 44, -9, 0), 0, 11.5, 2, 'gabled'),
        # east range at the corner and its back wing to the north
        P(s.box(44, 57, -21, 0.1), 0, 12, 2.5, 'hipped'),
        P(s.box(49.5, 57.5, -38, -20.5), 0, 11.5, 2, 'hipped'),
        # portico on the west front: entablature with balcony over four columns
        P(s.box(-3, 0, -17.6, -8.4), 4.6, 5.4, 0, 'flat'),
    ]
    for o in (-16.8, -14.6, -11.4, -9.2):
        p.append(P(s.circle(-2.4, o, 0.4, 12), 0, 4.6, 0, 'flat'))
    # OpenStreetMap way 219748545
    o = [[[106.909281, 47.9202175], [106.909512, 47.9202265], [106.9095184, 47.9201868], [106.9096669, 47.9201941],
          [106.909938, 47.9202008], [106.9099262, 47.9203427], [106.9099241, 47.9203611], [106.910028, 47.9203624],
          [106.9100586, 47.9200225], [106.9093014, 47.9199815], [106.909281, 47.9202175]]]
    return {
        'o': o,
        'p': p,
        'v': 60,
        'g': [
            '....###....',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '##.#####.##',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
