"""Flux Factory, 39-31 29th Street, Long Island City (Dutch Kills), Queens, New York.

The record is an artist collective. Since 2009 it has worked from one building of its own: a former greeting-card
factory, two storeys of red brick, which it bought in 2021 (QNS and Hyperallergic, November 2021). That building is
drawn here. The second venue, Flux IV, is a ground-floor space inside Gotham Point's South Tower and is not drawn.
The words "Alfred Mainzer" are still painted across the facade, the name of the postcard maker that used the building.

Sources: OpenStreetMap way 281330852 (NYC building footprint, BIN 4436784, height 9.5 m, no address). It stands
between 39-27 and 39-37 on the east side of 29th Street, where 39-31 falls, and the gallery node tagged "Flux
Factory" sits just inside its street front. Its outline is kept as it is. Photograph seen: the Google Street View
frame QNS printed in November 2021, showing the whole street front. Aerial seen: Esri World Imagery, which shows flat
roofs and one rooftop box, about 3 m off the mapped footprint.
Published: two storeys, about 9,000 sq ft (QNS), which fits two floors of the 460 m2 footprint. The 9.5 m roof height
comes from the city's survey through OpenStreetMap. Estimated: the split of the street front into a narrower north
bay and a wider south bay (about 6.5 m and 8.6 m), measured on the photograph against door heights. Also estimated:
the north bay's stepped parapet, the low parapet over the south bay, and the stair or lift bulkhead's size, place
and height (from the aerial and its shadow).

Frame: h.site(35) at the street front's south corner: `along` runs north-north-east along 29th Street, `out` runs
east-south-east into the block, in metres. The street front faces west-north-west, so the camera looks along 125.
"""

LAT, LON = 40.7526135, -73.9351688


def draw(h):
    s = h.site(35, LAT, LON)
    part = h.part
    # The mapped outline (way 281330852): 15.1 m on 29th Street, 30.3 m deep.
    ring = s.ring([(0.0, 0.0), (15.14, -0.07), (15.19, 30.27), (7.86, 30.31), (0.04, 30.35)])
    p = [
        part(ring, 0, 9.0),                              # the two-storey brick block, roof behind its parapet
        part(s.box(0.0, 8.6, -0.05, 0.5), 9.0, 9.5),     # south bay's parapet, a little higher
        part(s.box(8.6, 15.14, -0.05, 0.5), 9.0, 9.5),   # north bay's parapet shoulders
        part(s.box(9.9, 13.8, -0.05, 0.5), 9.5, 10.4),   # north bay's raised centre with its cornice band
        part(s.box(5.0, 9.0, 13.0, 17.5), 9.0, 11.8),    # rooftop bulkhead seen on the aerial
    ]
    g = [
        "...###.....",
        ".#######...",
        "###########",
        "#.#.#.##.##",
        "#.#.#.##.##",
        "###########",
        "#..#.#.#.##",
        "#..#.#.#..#",
        "###########",
    ]
    return {'o': [ring], 'p': p, 'v': 125, 'g': g}
