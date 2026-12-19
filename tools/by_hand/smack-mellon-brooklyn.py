"""Smack Mellon, 92 Plymouth Street (22-24 Washington Street, 92-102 Plymouth Street), DUMBO, Brooklyn: Robert Gair's
former boiler house on the south-west corner of Washington and Plymouth Streets.

The building went up in c. 1891 as a six-storey brick mill extension of Gair's first DUMBO factory (Benjamin
Finkensieper, per the Landmarks Preservation Commission; Smack Mellon's own history names William Higginson). Its
fifth and sixth storeys were taken off, probably in 1918-19, when it became the boiler house for Gair's buildings.
Smack Mellon moved in in 2005; the conversion is by Sage & Coombe Architects. What stands is a flat-roofed block of
four storeys and a basement in red brick, with segmental-arched windows: five bays on Washington Street, seven on
Plymouth Street. One concrete box with a pediment sits on the roof edge over the Washington Street front. The taller
six-storey Gair mill (26-38 Washington Street) adjoins it to the south. The base of the Clocktower Building
(1 Main Street) adjoins it to the west. Neither is drawn here.

Sources: LPC, DUMBO Historic District Designation Report (2007), the entry for 22-24 Washington Street and its
Figure 15 (a photograph from the Washington/Plymouth corner looking south-west, the only view seen). OpenStreetMap way
250402671 (NYC building BIN 3344162, height 19.5 m from the city's survey) fits the walls on the Esri World Imagery
aerial within about 1 m, and its outline is used as it is. The aerial shows one flat roof. Published: storeys,
bays, dates. Taken from the city survey: the 19.5 m roof height. Estimated from the photograph: the rooftop box, about
4 m wide and 4.5 m tall, standing slightly proud of the Washington Street wall.

Frame: h.site(91.6) at the building's north-east corner (Washington and Plymouth): `along` runs east along the
Plymouth Street front (the building lies at negative along), `out` runs south into the block, in metres.
"""

CORNER = (40.7038038, -73.9896579)   # north-east corner, Washington Street at Plymouth Street

# OpenStreetMap way 250402671, [lon, lat], closed.
RING = [[-73.9900858, 40.7037008], [-73.9900842, 40.7037393], [-73.990046, 40.7037384], [-73.9900428, 40.7038133],
        [-73.9896579, 40.7038038], [-73.9896628, 40.7036902], [-73.9899317, 40.7036969], [-73.9900858, 40.7037008]]
TOP = 19.5


def draw(h):
    s = h.site(91.6, *CORNER)
    part = h.part
    p = [part(RING, 0, TOP)]
    # The concrete box over the middle of the Washington Street front, overhanging the wall a little.
    p.append(part(s.box(-3.2, 0.5, 4.3, 8.3), TOP - 1.5, TOP + 3.0))
    mark = ['....###....',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#...#.#',
            '###########']
    # From the Washington/Plymouth corner, looking south-west at both brick fronts, as in the LPC photograph.
    return {'o': [RING], 'p': p, 'v': 220, 'g': mark}
