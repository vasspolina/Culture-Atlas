"""Jim Thompson House, 6 Soi Kasemsan 2, Bangkok (put together by Jim Thompson about 1958 to 1959 from older Thai
wooden houses, most from Ayutthaya and the largest a weaver's house from Ban Krua across the canal, taken
down and put up again here on one rai of land on the south bank of Khlong Saen Saep).

The main house only: the group of joined teak houses on stilts that the museum is known for, at the north of the
compound, between its garden on the south and the canal path on the north. Not drawn: the restaurant, shop and
exhibition houses to the east and south-east, the service houses to the south-west, and the Jim Thompson Art Center
(its own drawing, 40 m to the south).

Sources: satellite imagery (Google, about 0.15 m a pixel, and Esri), which shows five steep roofs joined by gutters:
a long house on the west running north to south; two parallel houses running east to west in the middle (the drawing
room, from Ban Krua, opens north onto a terrace over the canal); a long house running north to south whose south gable
stands over the gravel forecourt, the entrance with the two stone lions; and a wider house on the east. Photographs on
Wikimedia Commons ("Main House of Jim Thompson photo Don Ramey Logan.jpg", "Jim Thompson House courtyard 2.JPG",
"Jim Thompson House complex 1 to 4") show the houses' form: a walled ground storey under the raised living floor, a
small pent roof at floor level, red board walls to the eaves, and steep tiled gables with chofa finials. OpenStreetMap
(way 341577340, "Jim Thompson House Museum") maps the group roughly; the roofs in the imagery are taken instead.
Published: six houses, raised a full storey on teak posts, one rai of land. Estimated: every dimension, read from the
imagery (plan sizes, to about 1 m) and from the photographs (floor at 2.8 m, eaves at 6 m, ridges at 10 to 11.5 m, from
the door heights and the gable's pitch).

`along` runs east by south (bearing 98), with the canal; `out` runs south by west, towards the garden, so the canal side
is at out = -21 and the forecourt at out = -2.4; the west house is at along = -32 and the east house ends at along = 2.7.
The pin stands in the garden about 4 m south of the east house.
"""

FLOOR = 2.8       # the raised living floor
EAVE = 6.0        # the eaves of the upper walls
LIP = 5.6         # the roof's edge, below the eaves where it overhangs


def draw(h):
    s = h.site(98)
    part = h.part
    p = []

    def house(a0, a1, o0, o1, ridge):
        # Ground storey on its posts, set in; the pent roof at floor level; the upper storey; the steep gabled roof.
        p.append(part(s.box(a0 + 1.3, a1 - 1.3, o0 + 1.3, o1 - 1.3), 0, FLOOR - 0.3))
        p.append(part(s.box(a0 + 0.5, a1 - 0.5, o0 + 0.5, o1 - 0.5), FLOOR - 0.3, FLOOR))
        p.append(part(s.box(a0 + 0.9, a1 - 0.9, o0 + 0.9, o1 - 0.9), FLOOR, EAVE))
        p.append(part(s.box(a0, a1, o0, o1), LIP, ridge, ridge - LIP - 0.3, 'gabled'))

    house(-32.3, -26.0, -20.8, -3.9, 10.4)     # the west house, north to south
    house(-26.0, -12.2, -17.6, -10.6, 10.9)    # the drawing room, east to west
    house(-26.0, -12.2, -10.6, -4.4, 10.4)     # its twin to the south
    house(-12.2, -6.8, -20.6, -2.4, 10.0)      # the long house, its gable over the forecourt
    house(-6.4, 2.7, -15.2, -4.3, 11.5)        # the east house
    # The terrace over the canal, between the west house and the long house, and the gutter walk on the east.
    p.append(part(s.box(-26.0, -12.2, -20.6, -17.6), FLOOR - 0.4, FLOOR))
    p.append(part(s.box(-6.8, -6.4, -15.2, -4.3), FLOOR - 0.4, FLOOR))
    outline = s.ring([(-32.3, -20.8), (-26.0, -20.8), (-26.0, -20.6), (-6.8, -20.6), (-6.8, -15.2), (2.7, -15.2),
                      (2.7, -4.3), (-6.8, -4.3), (-6.8, -2.4), (-12.2, -2.4), (-12.2, -4.4), (-26.0, -4.4),
                      (-26.0, -3.9), (-32.3, -3.9)])
    return {
        'o': [outline],
        'p': p,
        # From the forecourt, looking north at the long house's gable and the east house beside it.
        'v': 15,
        'g': [
            '.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '..#######..',
            '..#.#.#.#..',
            '###########',
            '...#...#...',
            '...#...#...',
        ],
    }
