"""Chateau de Fontainebleau, Fontainebleau (medieval keep; Gilles Le Breton and others for Francois I, 1528 to 1547;
Philibert de l'Orme, Primaticcio and Jean Androuet du Cerceau's horseshoe staircase, 1632 to 1634; Henri IV's Cour des
Offices, 1606 to 1609; Ange-Jacques Gabriel's Aile Louis XV, 1738 to 1774).

The file the building view took from OpenStreetMap held four small pieces of the palace at 8 m. OpenStreetMap itself
outlines the whole palace well (site relation 214892: ways 655065732, 655065730, 655065734, 289353388 and the Aile des
Ministres, relation 12351522), and the outlines match the Esri World Imagery aerial view; it gives no heights. Here
those outlines are kept, in metres east and north of the record's pin (which stands in the Galerie Francois Ier, on
the building), and stand to their cornices, with the roofs and pavilions on them where the aerial view and the
photographs show them: the Cour du Cheval Blanc from its gate ("Chateau de Fontainebleau (Fontainebleau) edited (1)",
Wikimedia Commons), the palace across the Etang des Carpes ("Chateau de Fontainebleau-Vue du sud-20170119"), the Porte
Doree, Salle de Bal and Chapelle Saint-Saturnin from the Parterre ("Chateau de Fontainebleau 04"), and the Cour Ovale
("Chateau de Fontainebleau 2011 (21)").

No heights are published. All are estimates from storey counts and proportions in those photographs: the low brick
Aile des Ministres, one storey under dormers, eaves 8 m, ridge 15 m; the ranges round the Cour du Cheval Blanc, the
Cour Ovale and the Galerie de Diane, two storeys under dormers, eaves 12 to 13 m, ridges 19 to 20 m; the Aile Louis XV
and the Aile de la Belle Cheminee a little taller, eaves 14 m; the pavilions of the Cheval Blanc front 26 to 29 m, the
clock lantern at its north end 37 m; the Gros Pavillon on the pond 28 m; the Porte Doree 28 m; the tall pavilion at the
Cour Ovale's west end (taken to be the old keep) 29 m; the Salle de Bal 18 m; the lantern of Saint-Saturnin 27 m.
The pavilions of the Cheval Blanc front are placed by their bearings in the gate photograph and by the steps in the
mapped outline; the others by the aerial view. Plan dimensions are all from the mapped outlines.

`along` runs east (bearing 90), from the gate of the Cour du Cheval Blanc (along -200) to the Cour des Offices (along
234); `out` runs south, to the Etang des Carpes. The helpers below take metres east and north (e, n). The court's
front with the horseshoe staircase stands at e -38, from n -61 to 48; the Galerie Francois Ier at e -21 to 33.
"""

import math

# OpenStreetMap's outlines, in metres east and north of the pin.
PALACE = [(-200.8, -61.0), (-200.7, -71.4), (-192.6, -71.4), (-192.6, -76.3), (-182.5, -76.4), (-182.7, -81.4),
          (-50.9, -78.0), (-50.2, -79.6), (-38.2, -79.5), (-37.9, -82.5), (-32.6, -82.4), (-30.1, -83.6), (-14.9, -83.1),
          (-15.1, -77.0), (-13.8, -76.9), (-14.3, -64.7), (-15.4, -63.2), (-15.5, -59.5), (-19.5, -59.2), (-20.3, -37.8),
          (-21.5, -9.1), (33.4, -7.1), (32.3, 7.7), (24.7, 7.7), (-15.0, 6.3), (-15.4, 8.4), (-21.8, 8.0), (-22.0, 14.0),
          (-22.7, 36.8), (-22.8, 40.8), (-20.9, 41.3), (-21.2, 51.0), (-42.9, 50.4), (-43.7, 83.8), (-59.2, 83.4),
          (-58.2, 47.2), (-42.8, 47.7), (-42.4, 40.9), (-40.5, 40.7), (-40.3, 36.8), (-42.7, 36.6), (-41.6, 13.9),
          (-33.5, 13.9), (-31.8, -20.7), (-39.4, -21.2), (-38.9, -31.3), (-36.9, -31.4), (-36.2, -50.3), (-38.5, -50.4),
          (-38.2, -60.6), (-50.4, -60.6), (-51.4, -61.3), (-117.9, -62.7), (-118.1, -61.4), (-122.9, -61.5),
          (-122.9, -63.2), (-183.6, -65.0), (-191.2, -65.2), (-191.6, -60.8)]
LOUIS_XV = [(-200.8, -61.0), (-191.6, -60.8), (-191.2, -65.2), (-183.6, -65.0), (-122.9, -63.2), (-122.9, -61.5),
            (-117.9, -62.7), (-51.4, -61.3), (-50.4, -60.6), (-38.2, -60.6), (-38.2, -79.5), (-50.2, -79.6),
            (-50.9, -78.0), (-182.7, -81.4), (-182.5, -76.4), (-192.6, -76.3), (-192.6, -71.4), (-200.7, -71.4)]
JEU_DE_PAUME = [(-59.2, 83.4), (-43.7, 83.8), (-42.9, 50.4), (-42.8, 47.7), (-58.2, 47.2)]
MINISTRES = [(-132.5, 46.1), (-74.4, 47.2), (-76.9, 99.3), (-84.4, 97.9), (-84.5, 96.4), (-99.4, 95.7), (-110.5, 88.2),
             (-108.5, 70.1), (-93.9, 70.8), (-93.5, 72.0), (-90.7, 71.8), (-90.1, 57.9), (-93.1, 57.6), (-93.2, 60.6),
             (-99.1, 60.8), (-99.2, 62.3), (-107.9, 62.0), (-108.0, 58.0), (-113.7, 57.6), (-114.2, 58.4),
             (-138.8, 58.0), (-140.0, 82.8), (-140.6, 84.1), (-145.5, 83.9), (-149.5, 80.0), (-149.1, 55.1),
             (-154.1, 54.8), (-154.5, 55.5), (-163.4, 55.2), (-164.1, 54.5), (-166.6, 54.5), (-167.3, 62.4),
             (-178.7, 61.9), (-178.9, 59.1), (-193.2, 58.7), (-193.1, 56.7), (-203.0, 56.2), (-203.0, 41.6),
             (-192.8, 42.0), (-192.5, 45.0)]
OVALE = [(37.8, -65.0), (38.6, -75.1), (56.9, -74.8), (54.3, -46.1), (53.5, -36.7), (55.5, -36.6), (56.0, -39.3),
         (71.0, -38.9), (72.5, -38.5), (71.2, -34.4), (109.2, -15.1), (110.2, -16.8), (113.5, -17.7), (116.0, -16.4),
         (117.2, -13.7), (116.7, -11.4), (125.2, -6.9), (124.6, -5.0), (126.4, -4.4), (129.4, -13.8), (135.6, -10.5),
         (128.7, 13.0), (120.2, 10.1), (120.3, 7.4), (101.8, -2.1), (65.8, -20.5), (66.6, -23.0), (59.7, -23.1),
         (49.8, -16.8), (47.4, -7.6), (47.7, -5.7), (50.3, -4.2), (51.0, 8.3), (49.3, 8.3), (55.9, 17.5), (110.5, 42.2),
         (119.3, 45.1), (114.4, 61.8), (105.5, 58.6), (89.5, 53.0), (72.2, 46.9), (36.1, 30.2), (27.4, 17.3),
         (24.6, 16.9), (22.3, 15.2), (21.5, 12.4), (22.2, 9.7), (24.7, 7.7), (32.3, 7.7), (33.4, -7.1), (35.1, -28.7),
         (39.5, -28.5), (40.8, -46.2), (42.0, -64.7)]
DIANE = [(105.5, 58.6), (114.4, 61.8), (100.4, 110.8), (92.2, 139.5), (94.2, 140.4), (93.3, 144.0), (89.6, 142.7),
         (90.0, 140.7), (44.0, 124.8), (46.1, 117.2), (50.8, 118.6), (72.2, 46.9), (89.5, 53.0), (69.8, 121.2),
         (68.7, 125.0), (86.4, 130.7), (87.4, 127.2), (88.7, 127.6), (105.0, 70.5), (102.3, 69.8)]
OFFICES = [(218.0, 96.8), (208.2, 135.8), (197.8, 132.9), (177.8, 126.3), (176.2, 128.8), (168.6, 126.9),
           (166.3, 122.6), (161.7, 120.1), (158.9, 123.5), (148.4, 121.5), (148.9, 118.1), (130.4, 112.9),
           (116.2, 109.6), (118.8, 100.7), (131.2, 104.0), (167.7, 114.7), (201.0, 124.2), (209.8, 93.4),
           (213.4, 81.2), (221.8, 51.8), (200.0, 43.6), (183.1, 37.0), (172.0, 32.6), (152.8, 25.4), (142.9, 22.5),
           (141.2, 21.9), (144.3, 10.7), (175.3, 23.9), (198.1, 26.8), (223.5, 42.6), (234.1, 45.4), (231.4, 54.5),
           (219.3, 95.5)]
STAIR_N = [(-38.3, -1.9), (-40.0, 0.4), (-44.1, 1.5), (-47.0, -1.1), (-51.2, 0.0), (-56.1, -1.8), (-60.3, -1.9),
           (-59.3, 1.8), (-56.8, 4.2), (-52.6, 4.2), (-51.2, 5.7), (-47.7, 5.5), (-43.8, 7.3), (-40.8, 7.0), (-38.5, 6.4)]
STAIR_S = [(-37.9, -12.6), (-40.7, -14.5), (-44.0, -14.5), (-46.2, -13.4), (-49.9, -13.4), (-51.6, -11.8),
           (-55.8, -11.8), (-58.6, -10.6), (-60.2, -6.7), (-55.8, -6.3), (-55.0, -7.9), (-50.9, -7.8), (-46.8, -6.7),
           (-43.5, -8.6), (-41.8, -8.6), (-39.5, -7.8), (-38.0, -5.5)]
LANDING = [(-38.5, 6.4), (-37.9, -12.6), (-37.6, -21.0), (-31.8, -20.7), (-33.5, 13.9), (-38.7, 13.8)]
BAPTISTERE = [(128.9, 25.7), (120.3, 22.8), (117.3, 31.8), (126.2, 34.6)]


def draw(h):
    s = h.site(90)           # along = east, out = south
    part = h.part

    def ring(pts):
        return s.ring([(e, -n) for e, n in pts])

    def box(e0, e1, n0, n1):
        return ring([(e0, n0), (e1, n0), (e1, n1), (e0, n1)])

    def wing(a, b, width):
        """A rectangle round the line from a to b (metres east, north), `width` across."""
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy)
        px, py = -dy / L * width / 2, dx / L * width / 2
        return ring([(a[0] + px, a[1] + py), (b[0] + px, b[1] + py), (b[0] - px, b[1] - py), (a[0] - px, a[1] - py)])

    p = []
    # The ground storeys, as mapped: the Cheval Blanc ranges, the Galerie Francois Ier, the chapel and the Aile Louis XV
    # to 12 m; the Aile Louis XV rises 2 m more; the Jeu de paume to 10 m; the Aile des Ministres to 8 m; the Cour Ovale
    # and the Galerie de Diane to 13 m; the Cour des Offices to 10 m.
    p.append(part(ring(PALACE), 0, 12.0))
    p.append(part(ring(LOUIS_XV), 12.0, 14.0))
    p.append(part(ring(JEU_DE_PAUME), 12.0, 13.0))
    p.append(part(ring(MINISTRES), 0, 8.0))
    p.append(part(ring(OVALE), 0, 13.0))
    p.append(part(ring(DIANE), 0, 13.0))
    p.append(part(ring(OFFICES), 0, 10.0))
    # The horseshoe staircase: its two arms and the landing before the door, at the first floor.
    p.append(part(ring(STAIR_N), 0, 5.5))
    p.append(part(ring(STAIR_S), 0, 5.5))
    p.append(part(ring(LANDING), 0, 6.5))
    # The Porte du Baptistere, the gate that closes the Cour Ovale to the east.
    p.append(part(ring(BAPTISTERE), 0, 13.0, 3.0, 'hipped'))

    # The Cour du Cheval Blanc. The Aile des Ministres along its north side, low under dormers, and the pavilions at its
    # east end.
    p.append(part(wing((-203, 49.5), (-75, 51.5), 15), 8.0, 15.0, 7.0, 'hipped'))
    p.append(part(wing((-144.5, 56), (-144.5, 82), 9), 8.0, 14.0, 6.0, 'hipped'))
    p.append(part(wing((-104, 62), (-104, 92), 10), 8.0, 15.0, 7.0, 'hipped'))
    p.append(part(wing((-108, 92), (-79, 92), 10), 8.0, 15.0, 7.0, 'hipped'))
    p.append(part(wing((-82, 52), (-82, 96), 12), 8.0, 15.0, 7.0, 'hipped'))
    # The Aile Louis XV along its south side, a mansard over three storeys to the pond.
    p.append(part(ring([(-200, -64.5), (-51, -61.5), (-51, -78.5), (-182.5, -81), (-200, -71)]), 14.0, 21.0, 7.0,
                  'hipped'))
    # The Jeu de paume behind the north end of the front.
    p.append(part(box(-58.5, -43.5, 48, 83), 13.0, 19.0, 6.0, 'hipped'))
    # The front: the range behind the staircase, and its five tall-roofed pavilions, the middle one over the staircase.
    p.append(part(box(-38, -21.5, -60, 36), 12.0, 19.0, 7.0, 'hipped'))
    p.append(part(box(-41.5, -22, 14, 41), 12.0, 20.0, 8.0, 'hipped'))           # the Chapelle de la Trinite
    for n0, n1, top in ((15, 27, 26.0), (-11, 5, 29.0), (-33, -21, 26.0)):
        p.append(part(box(-39, -21.5, n0, n1), 12.0, top, top - 17.0, 'hipped'))
    p.append(part(box(-50, -36.5, -60.5, -47), 12.0, 27.0, 10.0, 'hipped'))     # the corner with the Aile Louis XV
    # The clock pavilion at the north end, and its lantern.
    p.append(part(box(-42.5, -28, 36.5, 48), 12.0, 26.0, 9.0, 'hipped'))
    p.append(part(box(-37.5, -33, 40, 44.5), 26.0, 31.5))
    p.append(part(box(-37.5, -33, 40, 44.5), 31.5, 37.0, 5.5, 'pyramidal'))
    # The Gros Pavillon on the pond, at the south end of the front.
    p.append(part(box(-37.5, -14.5, -83, -60), 12.0, 28.0, 10.0, 'hipped'))

    # The Galerie Francois Ier, from the front to the Cour Ovale.
    p.append(part(box(-21.5, 33, -8.5, 7.5), 12.0, 18.0, 6.0, 'hipped'))
    # The Cour de la Fontaine's east side: the Aile de la Belle Cheminee and its pavilion on the pond.
    p.append(part(wing((47.5, -29), (47.5, -61), 15), 13.0, 21.0, 7.0, 'hipped'))
    p.append(part(box(38.5, 56.5, -75, -60), 13.0, 27.0, 11.0, 'hipped'))

    # The Cour Ovale. The Porte Doree, the Salle de Bal and the Chapelle Saint-Saturnin along the south side.
    p.append(part(box(54.5, 70.5, -38.5, -22.5), 13.0, 28.0, 9.0, 'hipped'))
    p.append(part(wing((68.5, -28.5), (106, -9.5), 11), 13.0, 18.0, 3.0, 'hipped'))
    p.append(part(s.circle(110.5, 9.5, 5.5), 13.0, 21.0, 5.0, 'dome'))
    p.append(part(s.circle(110.5, 9.5, 2.0, 12), 21.0, 24.5))
    p.append(part(s.circle(110.5, 9.5, 2.0, 12), 24.5, 27.0, 2.5, 'dome'))
    # The south side on to the Cour des Offices, beyond the chapel.
    p.append(part(wing((117, -10.5), (132, -2), 9), 13.0, 19.0, 6.0, 'hipped'))
    p.append(part(wing((132.5, -11.5), (124.5, 12), 7), 13.0, 18.0, 5.0, 'hipped'))
    # The north side, and the tall pavilion at the court's west end where the Galerie Francois Ier comes in.
    p.append(part(wing((40, 22), (117, 53), 14), 13.0, 20.0, 7.0, 'hipped'))
    p.append(part(box(35, 50, 3, 19), 13.0, 29.0, 11.0, 'hipped'))

    # The Galerie de Diane (over the Galerie des Cerfs) along the Jardin de Diane, and the thin wings behind it.
    p.append(part(wing((80.8, 50), (59.8, 121.8), 18), 13.0, 20.0, 7.0, 'hipped'))
    p.append(part(wing((109.5, 61), (91.5, 140), 9), 13.0, 18.0, 5.0, 'hipped'))
    p.append(part(wing((45.5, 121), (91.5, 137), 7), 13.0, 17.0, 4.0, 'hipped'))

    # Henri IV's Cour des Offices: three ranges under dormers round the court, open to the west.
    p.append(part(wing((143, 16.5), (232.5, 50), 11), 10.0, 17.0, 7.0, 'hipped'))
    p.append(part(wing((228, 49), (204.5, 133), 9.5), 10.0, 17.0, 7.0, 'hipped'))
    p.append(part(wing((204, 130), (118, 105.5), 9), 10.0, 17.0, 7.0, 'hipped'))

    outline = [ring(r) for r in (PALACE, MINISTRES, OVALE, DIANE, OFFICES, STAIR_N, STAIR_S, BAPTISTERE)]
    # Its mark: the front on the Cour du Cheval Blanc, the clock lantern at its left, the tall middle pavilion and
    # the horseshoe staircase.
    mark = ['.#.........',
            '.#...#.....',
            '###.###....',
            '###.###.###',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '####.#.####',
            '###.#.#.###',
            '##.##.##.##']
    # Seen from the gate of the Cour du Cheval Blanc, looking east at the horseshoe staircase.
    return {'o': outline, 'p': p, 'v': 90, 'g': mark}
