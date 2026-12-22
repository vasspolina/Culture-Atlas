"""Siida, the Sámi Museum and Northern Lapland Nature Centre, Inarintie 46, Inari, Finland (Juhani Pallasmaa,
opened 1998; extended by Soini & Horto with a new wing at each end, completed spring 2021; the old building renovated
and the whole reopened in June 2022).

The record stands for the museum building at Inarintie 46. OpenStreetMap's museum node (450530767, wikidata
Q946264) sits on the roof of the old building, way 155570438 (two storeys, no height). The two wings of 2021 are mapped
as separate ways: 418308598 on the west, sharing the old building's west wall, and 1239144067 and 1239144068 at the
south-east end. All four outlines match the buildings on the Esri World Imagery aerial (taken after the extension: the
west wing carries solar panels) to within a few metres, and are used as they are.

Pallasmaa's building is long and low, under shallow curved metal vaults that run along its length, with glazed roof
lanterns along the ridge and rounded ends; the entrance front with its red timber screens faces south-west onto the
car park and the road. Photographs seen: Wikimedia Commons "SIIDA Inari, Suomi Finland 2013-03-10 001" (the entrance
front), "Siida 27 5 2016" (a two-storey red end block under a curved roof, the lower storey half below ground),
"Entrance to Siida" (the front during the works), "Lake Inari plane OCT2022 IMG4454a" (the roofs seen across the
water). Published: only floor areas (the extension adds about 1,400 m2, half again the old area). Estimated: every
height. The entrance strip is drawn 7 m to its eaves under a 1.5 m vault, the northern two-storey strip 9.5 m under a
2 m vault, a ridge lantern 1.2 m above that, the narrow northern arm (a long roof strip running towards the lake on the
aerial) 8 m, the flat-roofed new wings 8 m (west) and 7 m (south-east).

Frame: h.site(103) at the pin: `along` runs east-south-east down the length of the old building, `out` runs
south-south-west, towards the entrance front; metres.
"""

WEST = [(27.0124843, 68.9111595), (27.0128199, 68.9111222), (27.0127989, 68.9111003), (27.0130378, 68.911075),
        (27.0130085, 68.91103), (27.0129295, 68.9108012), (27.0126605, 68.9108306), (27.0125871, 68.9107463),
        (27.0123599, 68.9107725), (27.0123876, 68.9108033), (27.0121846, 68.9108246)]
EAST1 = [(27.0146562, 68.9106274), (27.014386, 68.9106571), (27.0145045, 68.9107967), (27.0147747, 68.9107671)]
EAST2 = [(27.0143578, 68.9106327), (27.0146345, 68.9105994), (27.0145179, 68.910474), (27.0144194, 68.9104859),
         (27.0143777, 68.9104411), (27.0141994, 68.9104625)]
OLD = [(27.0130085, 68.91103), (27.0129295, 68.9108012), (27.0135618, 68.9107721), (27.0141118, 68.9107094),
       (27.0143384, 68.9106835), (27.0145291, 68.9108965), (27.0141243, 68.910946), (27.0142872, 68.9111281),
       (27.0141891, 68.9111392), (27.014026, 68.9109594), (27.0138332, 68.9109803), (27.0138352, 68.9109906)]


def closed(pts):
    r = [list(p) for p in pts]
    return r + [r[0]]


def draw(h):
    s = h.site(103)
    P = h.part
    parts = [
        # old building, Pallasmaa 1998: north two-storey strip and the lower entrance strip, both vaulted
        P(s.ring([(-18.6, -13.1), (14.3, -16.3), (22.5, -14.6), (26.7, -14.0), (43.7, -12.3), (42.7, 0.0), (-17.6, 0.0)]),
          0, 9.5, 2.0, 'round'),
        P(s.ring([(-17.6, 0.0), (42.7, 0.0), (41.6, 12.5), (32.1, 11.7), (9.1, 9.9), (-16.3, 12.4)]), 0, 7.0, 1.5, 'round'),
        # glazed lanterns along the high vault
        P(s.box(-12, 8, -7.5, -5.5), 9.5, 10.7),
        P(s.box(14, 38, -7.5, -5.5), 9.5, 10.7),
        # narrow arm running north towards the lake
        P(s.ring([(22.5, -14.6), (26.7, -14.0), (28.5, -35.3), (24.4, -35.6)]), 0, 8.0, 1.0, 'round'),
        # 2021 wings, Soini & Horto, flat roofs
        P(closed(WEST), 0, 8.0),
        P(closed(EAST1), 0, 7.0),
        P(closed(EAST2), 0, 7.0),
    ]
    return {
        'o': [closed(OLD), closed(WEST), closed(EAST1), closed(EAST2)],
        'p': parts,
        'v': 13,
        'g': [
            '...........',
            '...........',
            '...........',
            '....#####..',
            '..#########',
            '.##########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '...........',
        ],
    }
