"""Het Noordbrabants Museum, 's-Hertogenbosch: the Gouvernement (Verwersstraat 41), the former Provinciale Griffie on the
Waterstraat, the Quist wing south of the palace garden, and the coach house at the gate of the forecourt.

The Gouvernement began as a Jesuit college (1615), was fitted out for the military governor in 1629 and largely rebuilt
in 1768-69 by Pieter de Swart, Louis XVI, a stone front with a pedimented middle bay facing north-east onto the forecourt
(Rijksmonument 21894). Wim Quist added the exhibition wing (BAG year 1986) and the building that joins it to the palace;
in 2011-13 Bierman Henket added a hall with a saw-tooth roof to the wing and the glazed passage along the Griffie and the
Statenzaal. The Griffie (Jacobus van Lokhorst, 19th century) belongs to the Province of Noord-Brabant, not to either
museum (Statenmededeling of 26 March 2024, listed there as offices, apart from both museums); the two museums share it,
and it holds the restaurant and the Statenzaal. It is kept here, as Het Noordbrabants Museum's visitors pass through it.
Not drawn: the Design Museum's 2013 building on De Mortel (design-museum-den-bosch.py; the footprints only touch), the
museum houses on the square behind the Quist wing (a BAG building of their own), and the low house between the
forecourt and the Waterstraat (BAG 0796100000263941, housing; the architects' plan shades it, their model does not).

Measured: the footprints (OpenStreetMap / BAG 0796100000219192 the Gouvernement, 0796100000241245 the Griffie,
0796100000438632 the Quist wing, 0796100000276112 the coach house) and every roof face and height below (3D BAG v2025-09,
LoD 2.2, above the ground at 5.6 m NAP), with corners simplified by a few decimetres.
Checked against pictures: the forecourt front, three storeys with a pediment over the middle three bays (Wikimedia
Commons, "Brabants Museum main entrance building Den Bosch at 21 May 2015", "Rijksmonument 21894 Verwersstraat 41";
Joep Jacobs for the architects, divisare.com project 235956); the garden side with the pavilion's three-sided bay, the
dormers and the glazed passage, the court of the Griffie, and the 2013 hall on the Beurdsestraat (Jacobs, same page); the
Griffie on the Waterstraat (Commons, "Rijksmonument 522527 Waterstraat 16", "Juli 2012 Den Bosch 051"); the architects'
plan and model (same page); Esri World Imagery for the whole roof plan, including the open court behind the palace.
Estimated: how far the pediment bay stands out (0.4 m); the curved roof lights are drawn with straight slopes; the
trophies on the front, the roof plant and the gate of the forecourt are left out.

Frame: h.site(138) at the pin (on the Gouvernement's roof); `along` runs south-east along the palace range, `out` runs
south-west, toward the garden (negative `out` is the forecourt side).
"""

QUIST_WING = [
    (70.1, 84.7), (71.3, 81.4), (72.9, 76.8), (72.5, 76.7), (76.6, 64.8), (81.0, 52.3), (81.4, 50.9), (81.2, 46.6),
    (81.0, 40.9), (84.5, 42.2), (84.7, 41.7), (93.4, 44.7), (100.7, 47.3), (104.1, 38.0), (104.1, 37.8),
    (118.0, 36.1), (121.2, 35.8), (122.0, 41.9), (123.2, 48.0), (124.7, 54.0), (123.6, 55.3), (124.7, 56.3),
    (121.0, 67.2), (128.3, 69.8), (126.7, 74.4), (134.0, 76.9), (127.3, 96.2), (128.1, 96.4), (126.9, 99.8),
    (132.8, 101.9), (132.8, 102.1), (133.2, 102.2), (131.8, 106.2), (130.4, 105.8), (130.2, 106.2), (125.6, 104.4),
    (124.1, 103.9), (122.6, 103.3), (121.1, 102.8), (116.8, 101.2), (85.4, 90.1), (83.8, 89.5), (83.5, 89.4)]

COACH_HOUSE = [
    (1.6, -48.0), (0.7, -37.3), (-3.1, -37.7), (-6.4, -38.0), (-5.5, -48.6)]


def draw(h):
    s = h.site(138)

    def P(ring, base, top, roof=0, shape=''):
        return h.part(s.ring(ring), base, top, roof, shape)

    def slope(ring, low, top, falls, base=0):
        """One sloping roof face with the walls under it; `falls` is the way it falls, in degrees from along to out."""
        return [[s.ring(ring)], base, top, round(top - low, 2), 'skillion', (138 + falls) % 360, 0]

    def gable(ring, base, top, roof, ridge):
        """A gabled part whose ridge runs `ridge` degrees from along."""
        return [[s.ring(ring)], base, top, roof, 'gabled', (138 + ridge + 90) % 360, 0]

    p = [
        # Gouvernement: the 1768-69 range, a hipped roof with a flat top, and its lower-hipped north-west end
        P([(-4.2, 0.5), (21.5, -1.3), (21.7, 3.7), (-3.9, 5.4)], 0, 16.5),
        slope([(-7.6, -2.8), (24.2, -4.4), (21.5, -1.3), (-4.2, 0.5)], 13.0, 16.5, 267),
        slope([(21.7, 3.7), (24.4, 6.7), (-6.9, 8.0), (-3.9, 5.4)], 13.0, 16.5, 87),
        slope([(-7.6, -2.8), (-4.2, 0.5), (-3.9, 5.4), (-6.9, 8.0)], 13.3, 16.5, 177),
        slope([(21.5, -1.3), (24.2, -4.4), (24.4, 6.7), (21.7, 3.7)], 13.1, 16.5, 358),
        P([(-16.6, 0.3), (-10.4, 0.2), (-10.1, 5.5), (-16.6, 5.6)], 0, 16.5),
        slope([(-16.6, -2.6), (-7.6, -2.8), (-10.4, 0.2), (-16.6, 0.3)], 13.7, 16.5, 270),
        slope([(-16.6, 5.6), (-10.1, 5.5), (-6.9, 8.0), (-16.6, 8.4)], 13.4, 16.5, 89),
        slope([(-7.6, -2.8), (-6.9, 8.0), (-10.1, 5.5), (-10.4, 0.2)], 13.3, 16.5, 357),
        gable([(4.2, -4.2), (14.3, -4.7), (14.4, -1.4), (4.3, -1.0)], 0, 16.3, 3.0, 90),       # the pediment bay
        # The steep pavilion with a three-sided bay on the garden
        P([(24.4, -3.0), (32.4, -3.0), (32.5, 7.7), (29.9, 10.1), (27.0, 10.2), (24.6, 7.9)], 0, 18.5, 5.7, 'hipped'),
        # The south-east wing, its dormers on the garden, and the low strip on the forecourt side
        P([(32.3, 0.1), (45.1, 0.1), (45.0, 4.7), (32.3, 4.6)], 0, 13.8),
        slope([(32.3, -3.0), (47.6, -3.0), (45.1, 0.1), (32.3, 0.1)], 9.6, 13.8, 270),
        slope([(32.3, 4.6), (45.0, 4.7), (47.7, 7.5), (32.5, 7.5)], 10.1, 13.8, 90),
        slope([(45.1, 0.1), (47.6, -3.0), (47.7, 7.5), (45.0, 4.7)], 9.7, 13.8, 0),
        P(((35.8, 5.9), (37.6, 5.9), (37.6, 7.4), (35.8, 7.4)), 9, 12.1),
        P(((39.2, 5.9), (41.0, 5.9), (41.0, 7.4), (39.2, 7.4)), 9, 12.1),
        P(((42.1, 5.9), (43.9, 5.9), (43.9, 7.4), (42.1, 7.4)), 9, 12.1),
        P([(24.4, -5.8), (47.6, -6.1), (47.6, -3.0), (24.4, -3.0)], 0, 3.8),
        # Quist: the building that joins the palace to the wing, its strip of roof light, and the gallery along the garden
        P([(47.6, -4.1), (60.5, -4.0), (60.5, -1.8), (77.1, -1.6), (77.2, 6.7), (76.4, 10.7), (63.4, 10.2),
           (60.7, 7.5), (50.5, 7.5), (47.7, 5.0)], 0, 9.6),
        slope([(60.5, -4.0), (76.7, -4.6), (77.1, -1.6), (60.5, -1.8)], 7.9, 10.1, 270),
        P([(77.3, 7.5), (77.6, 9.8), (81.1, 9.8), (80.7, 31.2), (81.4, 50.6), (76.6, 64.5), (76.1, 12.9),
           (74.2, 10.7), (76.4, 10.7)], 0, 3.9),
        # Griffie: the flat north corner, the Waterstraat range with its cross gable and end gable
        P([(-25.7, -2.6), (-16.6, -2.6), (-16.6, 8.4), (-20.1, 18.8), (-24.5, 18.5), (-27.0, 20.0), (-30.8, 18.4)], 0, 14.2),
        slope([(-30.8, 18.4), (-26.8, 20.3), (-33.9, 50.2), (-38.2, 49.5)], 14.1, 18.9, 194),
        slope([(-26.8, 20.3), (-25.0, 20.8), (-32.1, 50.8), (-33.9, 50.2)], 16.8, 18.9, 13),
        P([(-25.0, 20.8), (-22.3, 21.6), (-24.6, 30.3), (-28.8, 47.6), (-29.4, 51.4), (-32.1, 50.8)], 0, 16.8),
        gable([(-38.2, 49.5), (-31.0, 51.2), (-31.3, 57.0), (-39.5, 55.0)], 0, 15.4, 4.8, 104),
        gable([(-24.5, 18.0), (-19.2, 19.2), (-20.0, 22.1), (-25.2, 20.8)], 0, 19.2, 2.2, 14),
        # Griffie: the range between the court and De Mortel, its lift head, and the tower by the Design Museum
        P([(-24.6, 30.3), (-21.0, 31.6), (-15.7, 32.1), (-15.5, 30.3), (-7.1, 30.8), (-7.4, 33.0), (-3.0, 33.1),
           (9.4, 34.2), (13.9, 35.1), (12.2, 51.7), (6.9, 51.0), (-7.0, 49.7), (-7.2, 51.1), (-17.4, 50.1),
           (-17.2, 48.7), (-28.8, 47.6)], 0, 14.5),
        P([(-27.7, 39.4), (-22.6, 40.8), (-23.6, 44.7), (-28.2, 44.0)], 14.5, 20.3),
        P([(6.1, 52.1), (8.7, 53.2), (8.9, 54.3), (7.6, 57.6), (6.7, 57.1), (4.3, 54.8)], 0, 19.2),
        # Statenzaal: a tiled roof, hipped at the Griffie; west of it the court is open
        slope([(-3.0, 33.1), (3.2, 28.5), (4.5, 7.6), (-2.4, 7.8)], 9.3, 14.6, 184),
        slope([(4.5, 7.6), (11.5, 7.8), (9.4, 34.0), (3.2, 28.5)], 9.3, 14.6, 4),
        slope([(9.4, 34.0), (-3.0, 33.1), (3.2, 28.5)], 9.4, 14.6, 93),
        # The glazed passage of 2013
        P([(11.4, 9.9), (18.2, 10.5), (13.7, 60.0), (7.6, 57.6), (8.9, 54.3), (8.5, 51.5), (12.2, 51.7), (13.9, 35.1),
           (9.4, 34.0)], 0, 9.5),
        # Quist wing: the high hall and its roof light, the lower ranges round it, the link to the Design Museum
        P([(100.6, 47.0), (124.1, 55.6), (112.3, 89.1), (104.7, 85.7), (103.3, 89.4), (93.9, 86.7), (88.3, 81.7)], 0, 10.5),
        P([(106.3, 65.3), (108.6, 65.8), (109.4, 62.4), (106.7, 61.8)], 10.5, 11.3),
        slope([(86.1, 80.9), (98.5, 46.3), (100.6, 47.0), (88.3, 81.7)], 8.5, 10.5, 200),
        P([(77.7, 78.0), (88.3, 81.7), (93.9, 86.7), (103.3, 89.4), (104.7, 85.7), (112.3, 89.1), (119.9, 92.5),
           (116.8, 100.9), (75.0, 86.0)], 0, 8.6),
        P([(124.1, 55.6), (124.7, 56.0), (120.9, 66.9), (125.8, 68.6), (126.3, 72.5), (132.3, 76.9), (126.1, 97.5),
           (124.8, 94.6), (119.9, 92.5), (112.3, 89.1)], 0, 7.9),
        P([(119.8, 92.9), (124.8, 94.6), (125.9, 98.0), (125.4, 99.1), (132.8, 101.6), (131.7, 106.0), (116.8, 100.9)], 0, 6.0),
        P([(72.6, 76.3), (77.7, 78.0), (74.9, 86.0), (70.3, 84.4)], 0, 4.2),
        P([(80.9, 40.6), (84.5, 41.9), (81.4, 50.6), (81.1, 46.3)], 0, 3.6),
        # The north light hall: five ridges of glass between two edges of the roof
        slope([(72.5, 76.2), (84.6, 41.5), (85.9, 41.8), (73.8, 76.6)], 8.4, 9.8, 199),
        slope([(73.8, 76.6), (85.9, 41.8), (87.3, 42.3), (75.1, 77.0)], 8.4, 9.8, 19),
    ]
    for a, b in (((75.1, 77.0), (87.3, 42.3)), ((77.7, 77.8), (89.9, 43.2)), ((80.3, 78.8), (92.4, 44.1)),
                 ((82.7, 79.7), (94.9, 45.0))):
        c, d = (a[0] + 2.6, a[1] + 0.9), (b[0] + 2.55, b[1] + 0.9)
        p.append(gable([a, b, d, c], 0, 9.9, 1.5, 109))
    p.append(P([(85.3, 80.5), (97.45, 45.9), (98.5, 46.3), (86.1, 80.9)], 0, 8.5))
    # The hall of 2013 on the Beurdsestraat: a saw-tooth roof of ten teeth, each falling south-east from its glass
    near = [(104.1, 37.6), (106.9, 37.2), (109.3, 36.9), (112.2, 36.6), (114.9, 36.2), (117.8, 35.9), (120.2, 35.6),
            (121.7, 39.6), (122.4, 44.3), (123.3, 48.8), (124.7, 53.7)]
    far = [(100.8, 46.7), (103.3, 47.6), (105.6, 48.4), (107.8, 49.2), (110.1, 50.0), (112.5, 50.9), (114.6, 51.6),
           (117.0, 52.4), (119.3, 53.2), (121.4, 54.0), (123.7, 54.8)]
    for i in range(10):
        p.append(slope([near[i], near[i + 1], far[i + 1], far[i]], 7.2, 9.6, 20))
    # The coach house at the gate, now the ticket office: one storey under a hipped roof
    p.append(P(COACH_HOUSE, 0, 8.9, 3.9, 'hipped'))
    rings = [
        s.ring([(81.0, 40.9), (81.4, 50.9), (76.6, 64.8), (76.2, 13.3), (73.6, 10.6), (63.3, 10.5), (60.7, 7.8),
                (50.5, 7.8), (47.7, 5.1), (47.7, 7.8), (32.5, 7.7), (30.3, 10.4), (26.9, 10.7), (24.4, 8.3),
                (24.4, 7.1), (11.6, 7.7), (-2.3, 8.1), (-16.6, 8.7), (-16.6, -2.4), (24.0, -4.5), (24.1, -7.5),
                (31.1, -7.2), (31.2, -6.0), (47.6, -5.9), (47.6, -3.8), (60.3, -3.7), (68.4, -3.7), (76.7, -4.4),
                (77.1, 7.0), (77.6, 10.1), (81.1, 10.1)]),
        s.ring([(-39.5, 55.3), (-28.3, 8.8), (-25.6, -2.3), (-16.6, -2.4), (-16.6, 8.7), (-19.8, 18.8),
                (-21.1, 27.0), (-25.0, 30.6), (-20.9, 31.9), (-15.7, 32.4), (-15.4, 30.3), (-7.1, 31.1), (-7.3, 33.3),
                (-3.9, 33.6), (-2.3, 8.1), (11.6, 7.7), (11.4, 10.2), (18.3, 10.8), (14.8, 49.2), (13.8, 60.3),
                (4.5, 57.0), (6.9, 51.3), (-7.0, 50.0), (-7.1, 51.3), (-17.3, 50.4), (-17.2, 49.0), (-29.1, 47.8),
                (-31.2, 57.3)]),
        s.ring(QUIST_WING),
        s.ring(COACH_HOUSE),
    ]
    g = [
        '.....#.....',
        '....###....',
        '...#####...',
        '.#########.',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
    ]
    return {'o': rings, 'p': p, 'v': 228, 'g': g}
