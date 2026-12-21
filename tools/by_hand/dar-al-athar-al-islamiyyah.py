"""Dar al-Athar al-Islamiyyah at the Amricani Cultural Centre, Arabian Gulf Street, Qibla, Kuwait City: the former
American Mission Hospital of the Reformed Church in America (first buildings 1911 to 1913, closed about 1967),
restored from about 2000 and opened by Dar al-Athar al-Islamiyyah in 2011.

The record is an organisation that runs two venues: the Amricani Cultural Centre and the Yarmouk Cultural Centre. Its
pin, which is OpenStreetMap's node 5287919839 "Dar al-Athar al-Islamiyyah", stands on the north-west edge of the
Amricani compound. The compound is the block in the corner of Arabian Gulf Street and Hilali Street, across the road
from the Youm al-Bahhar heritage village and south-west of the National Assembly. Its place is confirmed by the
museum's own location map (the "Historic Americani Hospital Buildings" shaded at that corner). So the model is the
Amricani compound.

Sources: OpenStreetMap maps no building here. The plan is traced from the Esri World Imagery aerial at zoom 19: a
block about 44 m by 32 m set square to the coast road. It has a long front range on the north-west side, a hall with a
pale metal roof in the middle, and lower ranges to the south-west and north-east, each with roof plant. Photographs
seen: Wikimedia Commons "Kuwait City Dar al Athar al Islamiyyah Exterior" (the front range: two storeys, two bays of
open pointed-arch verandas on both floors at the left, plastered wall with pointed-arch windows, stone quoins and pilasters,
a flat roof behind a balustrade), and an archive photograph of the hospital on the museum's blog page (the same arcaded
two-storey front). Published: the dates. Estimated: every height. The front range is drawn 10.5 m (two tall floors
and the balustrade, measured against the doors). The hall and the back ranges are drawn 8 to 9 m from their
shadows. The split of the back half into ranges is read from the roofs in the aerial and is approximate.

Frame: h.site(38) at the west corner of the block (29.367895, 47.962083): `along` runs north-east up the front range,
`out` runs south-east into the block, in metres.
"""

LAT, LON = 29.367895, 47.962083


def draw(h):
    s = h.site(38, LAT, LON)
    part = h.part
    p = [
        part(s.box(0, 43, 0, 13), 0, 10.5),       # front range, the arcaded two-storey hospital front
        part(s.box(19, 38, 13, 31), 0, 9.0),      # middle hall under the pale metal roof
        part(s.box(38, 44, 1, 30), 0, 9.0),       # north-east range
        part(s.box(0, 19, 13, 33), 0, 8.5),       # south-west range
        part(s.box(19, 38, 31, 32), 0, 7.5),      # low south-east strip
        part(s.box(8, 14, 4, 10), 10.5, 12.0),    # roof plant on the front range
        part(s.box(26, 31, 3, 8), 10.5, 11.8),    # roof plant on the front range
        part(s.box(5, 11, 20, 27), 8.5, 9.8),     # roof plant on the south-west range
    ]
    o = [s.ring([(0, 0), (43, 0), (43, 1), (44, 1), (44, 30), (38, 32), (19, 32), (19, 33), (0, 33)])]
    # The front: two storeys, an open arcade on both floors at one end, a balustrade along the roof.
    mark = ['#.#.#.#.#.#',
            '###########',
            '#.#.#######',
            '#.#.##.##.#',
            '###########',
            '#.#.##.##.#',
            '#.#.##.##.#',
            '###########']
    # The front range faces north-west onto the service road off Arabian Gulf Street: look south-east at it.
    return {'o': o, 'p': p, 'v': 128, 'g': mark}
