"""Princeton University Art Museum, McCosh Walk between Elm Drive and Chapel Drive (Adjaye Associates with Cooper
Robertson; built 2021-2025, opened 31 October 2025, on the site of the earlier museum).

Sources: the museum's project fact sheet (146,000 gross square feet, three floors, nine interlocked pavilions; galleries
on the second floor, a restaurant and offices on the third); Dezeen's opening report and its photographs (the
serrated precast-concrete pavilions on a dark, recessed ground storey, a band at the first floor, low connectors
between them); Wikimedia Commons photographs from McCosh Walk (2026) and an oblique aerial of December 2025, looking
south-west, that shows the whole roofscape; Esri satellite imagery taken late in construction. OpenStreetMap's outline
(relation 19423335) has the right shape but lies about 6.5 m east-north-east and 2 m north of the roofs in the imagery,
where OpenStreetMap's own neighbours and footpaths do line up with the photo, so the outline is used here moved by that
much.

No heights are published. Estimates from the photographs: the four skylit gallery pavilions (north-west, north-east,
east and south-west) about 20 m, over a ground storey about 5.5 m high that is set back under the box; the west
pavilion, between the north-west and south-west galleries, a little lower (17 m); the flat roof that joins them at
about 14 m (the connector beside the entrance in Dezeen's first photograph stands at about 13 m); the third-floor
block with a band of windows, set back on the north side behind the joining roof, to about 21 m; the low roofs at
the south and on the east side about 9 to 10 m.

`along` runs east-north-east along McCosh Walk (bearing 70.8, the building's grid); `out` runs south-south-east, away
from the walk. Numbers are those of OpenStreetMap's outline in this frame: the north front at out = -48, the south
front at out = 56.5, the west front at along = -45, the east at 58.
"""


def draw(h):
    s0 = h.site(70.8)
    lon, lat = s0.at(-6.5, -2.0)           # OpenStreetMap's outline, moved onto the roofs in the imagery
    s = h.site(70.8, lat, lon)
    part = h.part
    p = []

    def pavilion(a0, a1, o0, o1, top=20.0, inset=1.5):
        # a dark ground storey set back under a box that is banded at the first floor and ribbed above
        p.append(part(s.box(a0 + inset, a1 - inset, o0 + inset, o1 - inset), 0, 5.5))
        p.append(part(s.box(a0, a1, o0, o1), 5.5, top))

    # The four skylit gallery pavilions.
    pavilion(-44.7, -13.4, -48.3, -26.5)    # north-west, on McCosh Walk
    pavilion(25.5, 50.1, -39.5, -17.5)      # north-east, on McCosh Walk
    pavilion(36.8, 58.1, 28.1, 50.8)        # east, towards Prospect Garden
    pavilion(-39.1, -14.2, 30.4, 52.8)      # south-west, on Elm Drive
    # The west pavilion between the north-west and south-west galleries.
    p.append(part(s.box(-40.1, -13.4, -26.5, -5.3), 0, 17.0))
    p.append(part(s.box(-41.8, -24.0, -5.3, 16.3), 0, 17.0))
    # The north block between the two McCosh Walk galleries, and on it the third floor with its band of windows.
    p.append(part(s.box(-13.4, 14.3, -46.0, -11.8), 0, 14.0))
    p.append(part(s.box(-10.0, 11.0, -40.0, -14.0), 14.0, 21.0))
    # The core under the joining roof, with the Grand Hall and the courts lit from above.
    p.append(part(s.box(-13.4, 34.0, -11.8, -5.3), 0, 14.0))
    p.append(part(s.box(-24.0, 38.0, -5.3, 41.2), 0, 14.0))
    # Lower roofs: the east side below the north-east gallery, and the south front between the south galleries.
    p.append(part(s.ring([(25.2, -17.5), (49.4, -17.5), (34.2, -8.4), (36.2, -5.3), (25.2, -5.3)]), 0, 10.0))
    p.append(part(s.box(-5.0, 19.2, 41.2, 56.5), 0, 9.0))

    # The ground it covers: OpenStreetMap's outline in this frame.
    outline = [(-40.1, -26.5), (-44.7, -26.5), (-44.7, -48.3), (-13.4, -48.3), (-13.4, -45.8), (14.0, -46.2),
               (14.5, -11.8), (25.2, -11.7), (25.2, -22.4), (25.5, -39.5), (50.1, -38.7), (49.4, -17.5), (34.2, -8.4),
               (38.0, 0.7), (36.2, 0.7), (36.2, 5.8), (39.9, 5.7), (40.3, 22.7), (36.9, 22.8), (36.8, 27.8),
               (58.1, 28.1), (57.8, 50.8), (33.9, 50.5), (34.0, 41.7), (19.1, 41.5), (19.2, 56.4), (-5.0, 56.5),
               (-5.1, 41.1), (-14.2, 40.9), (-14.2, 52.8), (-39.1, 52.8), (-39.1, 30.4), (-23.8, 30.4), (-24.0, 16.4),
               (-41.8, 16.2), (-41.7, -5.3), (-40.1, -5.3)]
    # Its mark: two ribbed pavilions on recessed ground storeys, a lower connector between them.
    mark = ['#####......',
            '#.#.#.#####',
            '#.#.#.#.#.#',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#####.#####',
            '#####.#####',
            '.###...###.',
            '.###...###.']
    # Seen from McCosh Walk: the camera looks south-south-east at the two north galleries and the block between.
    return {'o': [s.ring(outline)], 'p': p, 'v': 160, 'g': mark}
