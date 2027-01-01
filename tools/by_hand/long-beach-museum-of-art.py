"""Long Beach Museum of Art, 2300 East Ocean Boulevard, Long Beach, California.

Three buildings on the bluff above the beach. The Elizabeth Milbank Anderson house of 1912 (Milwaukee Building Company), a
brick and shingle Craftsman house of two storeys under broad gables, with gabled bays toward the boulevard and the ocean;
its carriage house to the south-east, cross-gabled; and west of the lawn the long gabled pavilion of galleries opened in
2000, its glazed gable end toward the boulevard and a balcony on the end above the bluff.
Sources: the Los Angeles County laser survey (USGS 3DEP, CA_LosAngeles_1_B23): every eave and ridge height, above the lawn
(17.4 m above sea). OpenStreetMap ways 440740756 (the house, named), 440740755 (pavilion) and 441318165 (carriage house),
from the county's building outlines, which agree with the survey to about half a metre. Esri aerial. Photographs with the
museum's lettering on the house front and on both ends of the pavilion (museum's own pages, Visit Long Beach, City of
Long Beach, Here Comes The Guide).
Measured: house ridge 10.3 with eaves 7, its front gable 10.4, the lower east end 9.6, bays 8.2 to 9.1, terraces 3.4 to 4;
pavilion ridge 10.8 with eaves 8.7; carriage house ridges 7.7 with eaves 5.5.
Left out: chimneys, the pavilion's balcony, the fountain and the terrace umbrellas, porch piers.

`along` runs with Ocean Boulevard toward the east-south-east (bearing 103.7); `out` runs toward the ocean.
"""


def draw(h):
    B = 103.7
    s = h.site(B, 33.7635, -118.165)
    p = []

    def gab(a0, a1, o0, o1, eave, ridge, axis):
        q = h.part(s.box(a0, a1, o0, o1), 0, ridge, round(ridge - eave, 2), 'gabled')
        q[5] = B if axis == 'out' else (B + 90) % 360      # the bearing the roof falls toward
        p.append(q)

    def box(a0, a1, o0, o1, top):
        p.append(h.part(s.box(a0, a1, o0, o1), 0, top))

    # pavilion of 2000
    gab(-30.5, -13.8, -18, 24.2, 8.7, 10.8, 'out')
    # Anderson house
    gab(5.5, 27.5, -8.5, 4.5, 7, 10.3, 'along')
    gab(27.5, 33.5, -10.5, 1.5, 7, 9.6, 'along')
    gab(16, 31, -9.8, -2, 7.3, 10.4, 'out')
    gab(11.2, 21, -12, -8.5, 6.8, 8.2, 'out')
    gab(23.1, 33, -11.7, -9.8, 6.9, 8.4, 'out')
    gab(11.3, 19.5, 4.5, 8.6, 6.8, 9.1, 'out')
    gab(19.5, 24, 4.5, 7.3, 7, 9.1, 'out')
    box(6.4, 11.3, 4.5, 6.5, 4)
    box(24, 37, 1.5, 6.6, 3.4)
    box(33.5, 35.5, -1, 1.5, 3.4)
    # carriage house
    gab(27.1, 44.4, 14.5, 22.5, 5.5, 7.7, 'along')
    gab(29.5, 37, 13.3, 24.1, 5.6, 7.7, 'out')
    o = [s.box(-30.5, -13.8, -18, 24.2),
         s.ring([(5.5, -8.5), (11.2, -8.5), (11.2, -12), (21, -12), (21, -9.8), (23.1, -9.8), (23.1, -11.7), (33, -11.7), (33.5, -10.5), (33.5, -1),
                 (35.5, -1), (35.5, 1.5), (37, 1.5), (37, 6.6), (24, 6.6), (24, 7.3), (19.5, 7.3), (19.5, 8.6), (11.3, 8.6), (11.3, 6.5), (6.4, 6.5),
                 (6.4, 4.5), (5.5, 4.5)]),
         s.ring([(27.1, 14.5), (29.5, 14.5), (29.5, 13.3), (37, 13.3), (37, 14.5), (44.4, 14.5), (44.4, 22.5), (37, 22.5), (37, 24.1), (29.5, 24.1),
                 (29.5, 22.5), (27.1, 22.5)])]
    return {'o': o, 'p': p, 'v': 194, 'g': [
        '.......#...',
        '..#...###..',
        '.###.#####.',
        '####.######',
        '####.######',
        '####.######',
        '####.######']}
