"""Modern Art Oxford, 30 Pembroke Street, Oxford (built 1892 by Harry Drinkwater as the square room and stores of
Hanley's City Brewery; a gallery since 1965).

The building is a long, narrow brick brewery store. It runs north from Pembroke Street, where its street front stands,
to a back entrance through a passage off St Ebbe's Street. The Pembroke Street front is two tall storeys of painted
brick: three deep openings below, three large factory windows above, and a band of red brick with a cornice at the top.
Behind that front, a pitched roof runs north-south with a row of rooflights on each slope.

Sources: OpenStreetMap relation 2016425 "Modern Art Oxford" (building=brewery, three outer ways, no heights). Its outline
is used as the outline here, and every position is taken from it. Photographs seen: Wikimedia Commons "ModernArtOxford.jpg",
"Modern Art Oxford in Pembroke Street - geograph.org.uk - 5227310" and "- 1322398", "Modern Art Oxford - geograph.org.uk -
5531297" (all of the Pembroke Street front), "Modern Art Oxford.jpg" (the brick back wall seen through the St Ebbe's
passage) and "Back door to MOMA Oxford - geograph.org.uk - 3918050". Also the Esri World Imagery tiles (zoom 19), an
oblique view that shows the south block's ridge and its two rows of rooflights, and lower, darker roofs to the north.
Published: the date and the architect (Wikipedia). Estimated: every height. The front is about 11 m to the top of its
brick band, counted from the two storeys against the three-storey houses beside it. The ridge behind is about 14 m. The
northern parts are drawn lower, at about 9 m to the eaves, as the aerial suggests. Their roof forms are not certain.

Frame: h.site(0) at the pin (51.750964, -1.259078), which stands inside the building: `along` runs north, `out` runs
east, in metres. Pembroke Street is at along -26, the St Ebbe's side is to the west (out about -8).
"""

# The OpenStreetMap outline, (along north, out east) in metres from the pin.
OUTLINE = [(0.5, -6.4), (-5.1, -5.7), (-6.3, -9.1), (-17.1, -7.9), (-17.3, -7.3), (-25.6, -6.5), (-25.6, -4.0),
           (-25.8, 2.0), (-25.9, 5.5), (-2.0, 3.0), (-0.4, 6.4), (26.0, 3.7), (25.0, -3.4), (24.2, -9.9),
           (11.7, -8.2), (6.1, -7.3)]


def draw(h):
    s = h.site(0)
    part = h.part
    p = []
    # South block, the gallery front on Pembroke Street: two storeys and a brick band, a gabled roof running north
    # behind it (ridge north-south, rooflights on both slopes).
    p.append(part(s.ring([(-25.7, -6.5), (-25.9, 5.5), (-23.9, 5.3), (-23.7, -6.4)]), 0, 11.0))
    p.append(part(s.ring([(-23.8, -6.4), (-23.9, 5.3), (-3.5, 3.2), (-5.1, -5.7), (-6.3, -9.1), (-17.1, -7.9),
                          (-17.3, -7.3), (-23.8, -6.6)]), 0, 14.0, 3.6, 'gabled'))
    # The step on the east side and the middle, lower link.
    p.append(part(s.ring([(-3.5, 3.2), (-2.0, 3.0), (-0.4, 6.4), (6.1, 5.7), (6.1, -7.3), (0.5, -6.4),
                          (-5.1, -5.7)]), 0, 10.5, 2.0, 'gabled'))
    # North part, toward the St Ebbe's passage: lower, a gabled roof running north-south.
    p.append(part(s.ring([(6.1, -7.3), (6.1, 5.7), (26.0, 3.7), (25.0, -3.4), (24.2, -9.9), (11.7, -8.2)]),
                  0, 12.0, 3.0, 'gabled'))
    # Its mark: the Pembroke Street front, the brick band on top, three tall windows over three deep openings.
    mark = ['###########',
            '#.........#',
            '#.#..#..#.#',
            '#.#..#..#.#',
            '#.........#',
            '###########',
            '#.##.##.###',
            '#.##.##.###',
            '#.##.##.###',
            '#.##.##.###']
    # The front faces south onto Pembroke Street: the camera looks north, a little west, up the street.
    return {'o': [s.ring(OUTLINE)], 'p': p, 'v': 350, 'g': mark}
