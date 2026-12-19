"""Tandanya National Aboriginal Cultural Institute, 253 Grenfell Street, Adelaide: the former Grenfell Street Power
Station of the Adelaide Electric Supply Company, on the south-west corner of Grenfell Street and East Terrace
(generating halls 1901; the Grenfell Street office block and its front 1912 to 1913, attributed to Alfred Wells in the
1982 heritage nomination; Tandanya there since 1989; State Heritage Place 10984).

The record's pin stands about 90 m west of the building, on the north side of Grenfell Street. OpenStreetMap's node
"Tandanya National Aboriginal Cultural Institute" (node 4457115693, Wikidata Q7682408) lies inside way 258502039
(building=civic, 3 levels, no name), a 64 by 35.5 m block from Grenfell Street to the car park on the south, and from
the two-storey shop on the west to the East Terrace footpath. Its outline matches the Esri World Imagery aerial to
about 2 m and is kept. Inside it the aerial shows four roofs from north to south: the office block along Grenfell
Street (about 11 m deep, with a bluish square at the corner under the cupola); the generating hall behind it, a long
gabled roof running the full length; a lower flat roof over the south-west quarter; and two narrow lower roofs and
plant over the south-east quarter.

Photographs seen: Wikimedia Commons "Tandanya National Aboriginal Cultural Institute, Adelaide, 4 November 2026"
(028A5334: the corner from across East Terrace; 028A5338 and 028A5339: the Grenfell front and entrance; 028A5342: the
north-west corner) and "Grenfell Street in Adelaide (028A8691)" (from the East Terrace crossing, looking west). They
show a two-storey office block of red brick banded in stone, on a cream rendered ground floor, with a cornice and
parapet, segmental pediments raised on the parapet near both ends, and a rounded north-east corner carrying a louvred
octagonal cupola. On East Terrace, south of the office block, the hall shows its brick gable end, its apex held between
two tall brick piers with a round-arched window between them; south of it is a smaller, lower gable, and lower walls.

Published: the dates and uses above. No height or plan dimension was found. Estimated: every height, from a person on
the East Terrace footpath in 028A5334 (scaled down by about a tenth for depth): office block about 13 m to the top of
the parapet, cupola top about 15.6 m, hall piers about 14.6 m, hall eaves about 10 m and ridge about 14 m (its roof
shows above the office parapet), the small south gable about 10 m, the south-west roof about 9 m and the south-east
sheds 6.5 m. The depths of the parts are read from the aerial.
A pale stone feature with a roundel that stands above the trees east of the entrance in 028A5338 could not be placed
and is not drawn.

Frame: h.site(86.9) at the north-west corner of way 258502039: `along` runs east along the Grenfell Street front,
`out` runs south from it, in metres.
"""

NW = (-34.9239723, 138.6100877)    # north-west corner of way 258502039; the front runs 64.2 m east to East Terrace
L, D = 64.2, 35.5                  # length along Grenfell Street, depth to the south


def draw(h):
    s = h.site(86.9, *NW)
    part = h.part
    p = []
    # The outline: way 258502039 as mapped.
    o = [s.ring([(0, 0), (L, 0), (L, D), (0, D)])]

    # Office block on Grenfell Street, two tall storeys and a parapet, the north-east corner rounded.
    front = [(0, 0), (L - 2.6, 0), (L - 1.3, 0.35), (L - 0.35, 1.3), (L, 2.6), (L, 11), (0, 11)]
    p.append(part(s.ring(front), 0, 13.0))
    # Segmental pediments raised on the parapet near each end of the front.
    for a in (8.5, 51.5):
        p.append(part(s.box(a, a + 4.5, 0, 1.2), 13.0, 14.2, 0.7, 'gabled'))
    # The cupola over the rounded corner: a square pedestal, a louvred octagonal drum and a low pointed cap.
    ca, co = L - 2.4, 2.4
    p.append(part(s.box(ca - 1.6, ca + 1.6, co - 1.6, co + 1.6), 13.0, 13.9))
    p.append(part(s.circle(ca, co, 1.35, 8), 13.9, 14.9))
    p.append(part(s.circle(ca, co, 1.7, 8), 14.9, 15.6, 0.7, 'pyramidal'))

    # The generating hall behind it: a long gabled roof running the full length, its gable on East Terrace.
    p.append(part(s.box(0, L, 11, 23), 0, 14.0, 4.0, 'gabled'))
    # The gable end on East Terrace: its apex walled up between two tall brick piers.
    p.append(part(s.box(L - 1.0, L, 15.0, 19.0), 10.0, 14.1))
    for o0 in (14.2, 18.8):
        p.append(part(s.box(L - 1.2, L, o0 - 1.0, o0 + 1.0), 0, 14.6))

    # South-west quarter: a lower flat roof.
    p.append(part(s.box(0, 25, 23, D), 0, 9.0))
    # South-east quarter: the small gabled bay on East Terrace and a lower shed beside the car park.
    p.append(part(s.box(25, L, 23, 28), 0, 10.0, 1.6, 'gabled'))
    p.append(part(s.box(25, L, 28, D), 0, 6.5))
    # Plant on the south-east roofs.
    p.append(part(s.box(25, 35, 23.5, 27.5), 10.0, 11.2))

    # Its mark: the corner from across East Terrace, the hall's gable between its piers and the office block's cupola.
    mark = ['........#..',
            '.......###.',
            '.#.#...###.',
            '.###.######',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from across the Grenfell Street and East Terrace crossing, looking south-west at the cupola corner.
    return {'o': o, 'p': p, 'v': 215, 'g': mark}
