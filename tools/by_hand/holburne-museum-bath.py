"""Holburne Museum, Bath: the former Sydney Hotel at the head of Great Pulteney Street, in Sydney Gardens (Charles
Harcourt Masters, built 1796 to 1799 after a design by Thomas Baldwin; a storey added in 1836; remodelled as a museum by
Sir Reginald Blomfield, 1913 to 1916), with Eric Parry's glass and glazed-ceramic gallery extension behind it (opened
May 2011; three storeys, about 800 sq m of galleries). The 2025 galleries were made inside the existing building and
add no volume.

Sources: the OpenStreetMap outline (way 493435132, "The Holburne Museum", NHLE 1395305), which fits Esri aerial imagery
and is kept as the outline; Wikipedia (dates, storeys, the extension's three floors and cladding); Eric Parry
Architects' project pages; Wikimedia Commons photographs "The Holburne Museum, July 2016" (the front, square on),
"The Holburne Museum viewed from Sydney Road" (front three-quarter) and "Holburne Museum extension" (the extension
from the garden, with the old block's side).

No heights are published. All are estimated from the square-on front photograph, scaled by the mapped front width
(21.6 m): main cornice 12.6 m, attic storey to 15.7 m, pediment 13.6 to 16 m, the raised balustrade over the centre
17.2 m, the arcaded centre and flanking colonnades 4.6 m with their balustrades to 5.6 m. The extension (about 15.5 m,
level with the old building's attic, glass ground floor about 4.6 m) is estimated from the garden photograph against
the old block beside it. Its plan (13 by 10 m) and the link are the mapped ones; the colonnade depth (2.5 m) is
estimated, the map draws them as thin strips.

Frame: `along` runs south-east (bearing 148) along the front, which faces south-west down Great Pulteney Street;
`out` runs south-west, towards the street, from the pin. Front wall at out 12.5; the extension behind, at out < 0.
"""

OUTLINE = [[-2.3509435, 51.3858817], [-2.3508849, 51.3858233], [-2.3508365, 51.3858422], [-2.3508531, 51.3858588],
           [-2.3507312, 51.3859064], [-2.3506315, 51.385807], [-2.3507614, 51.3857563], [-2.350772, 51.3857668],
           [-2.3508103, 51.3857519], [-2.3507766, 51.3857182], [-2.3509355, 51.3856561], [-2.3508784, 51.3855991],
           [-2.3508939, 51.3855931], [-2.3509893, 51.3856883], [-2.3510285, 51.3856729], [-2.3511035, 51.3857477],
           [-2.3510611, 51.3857643], [-2.3511724, 51.3858753], [-2.3511576, 51.3858811], [-2.3510978, 51.3858215],
           [-2.3509435, 51.3858817]]


def draw(h):
    s = h.site(148)
    P = h.part
    p = []
    # The Georgian block: five bays, three storeys to the main cornice, then the 1836 attic storey flush above it.
    p.append(P(s.box(-16.8, 4.8, -0.6, 12.5), 0, 12.6))
    p.append(P(s.box(-16.8, 4.8, -0.6, 12.5), 12.6, 15.7))
    # The centre brought forward: rusticated arcade below, four Corinthian columns above, the pediment on top
    # (drawn deep so that its ridge runs to the front and the gable faces the street).
    p.append(P(s.box(-10.9, -0.3, 12.5, 16.7), 0, 13.6))
    p.append(P(s.box(-10.9, -0.3, 4.0, 16.7), 13.6, 16.0, 2.4, 'gabled'))
    # The balustraded raised attic over the centre, with its two urns, and the urns on the outer corners.
    p.append(P(s.box(-11.1, -0.9, 6.0, 12.5), 15.7, 17.2))
    for a, o, base in ((-10.5, 12.0, 17.2), (-1.5, 12.0, 17.2), (-16.3, 12.0, 15.7), (4.3, 12.0, 15.7)):
        p.append(P(s.circle(a, o, 0.35, 10), base, base + 1.2, 0.5, 'cone'))
    # The open colonnades either side of the front, with balustrades on top.
    for a0, a1 in ((-24.6, -16.8), (4.8, 12.3)):
        p.append(P(s.box(a0, a1, 10.8, 13.3), 0, 4.6))
        p.append(P(s.box(a0, a1, 10.8, 13.3), 4.6, 5.6))
    # The link behind: secondary stair, lift and services.
    p.append(P(s.box(-9.1, 0.4, -4.6, -0.6), 0, 12.6))
    # Eric Parry's extension in the garden: a glass ground floor, slightly set in, under two floors of glass and
    # green-glazed ceramic fins.
    p.append(P(s.box(-10.7, 1.2, -14.0, -4.6), 0, 4.6))
    p.append(P(s.box(-11.3, 1.8, -14.6, -4.6), 4.6, 15.5))
    return {
        'o': [OUTLINE],
        'p': p,
        'v': 58,
        'g': [
            '...#####...',
            '.#########.',
            '.##..#..##.',
            '.#.#####.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '###########',
        ],
    }
