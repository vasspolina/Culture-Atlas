"""Centre Pompidou-Metz, 1 parvis des Droits de l'Homme, Metz (Shigeru Ban and Jean de Gastines, 2006 to 2010).

A hexagonal timber roof about 90 m across, drawn up like a hat towards a hexagonal steel tower that ends in a spire,
with three concrete gallery tubes stacked through it whose glazed ends stand out of the roof. OpenStreetMap maps the
outline, the ground floor, the three tubes and the tulip feet well, but the roof as one pyramid to 16 m and no spire.
Published (French and English Wikipedia, the museum's architecture page): the roof hexagon 90 m wide; the galleries
80 m long, 15 m wide and 7 m high, at 7, 14 and 21 m; the terrace on the tower at 37 m; the spire to 77 m. The
tubes, the ground floor and the tulip feet keep OpenStreetMap's positions (their 85 m length too). The tower's place
is taken from Esri aerial imagery (its 15 m terrace ring south-east of the middle, corrected for the lean that the
tube ends show) and is good to about 5 m; the same imagery shows only the tubes' ends standing out of the roof.
Estimated: the roof's profile (eaves near 8 m, a low dome to 31 m and a point at 35 m by the tower, after construction
photographs on Wikimedia Commons of the timber arch over gallery 1 and
the frame round the tower), the ground floor's 9 m and the spire's taper. Gallery 3 points north to the cathedral,
gallery 2 north-west to the station, gallery 1 west over the forecourt. `along` runs north, `out` runs east, in
metres from the pin, which sits in the middle of the roof hexagon.
"""


def draw(h):
    s = h.site(0)
    part = h.part
    p = []
    # The ground floor and the Grande Nef under the roof, as OpenStreetMap outlines it, to the roof's underside.
    ground = [(-16.1, -21.0), (-30.8, -15.4), (-27.8, 12.7), (-31.6, 13.6), (-35.8, 16.0), (-39.0, 19.7), (-40.3, 22.5),
              (-41.0, 24.8), (-41.1, 27.9), (-40.5, 31.4), (-39.2, 34.7), (-36.2, 38.4), (-31.8, 41.0), (-28.4, 42.0),
              (-26.2, 42.2), (-21.2, 41.2), (-17.8, 39.5), (-16.6, 42.6), (-18.0, 43.1), (-14.6, 52.2), (40.7, 30.9),
              (36.8, 21.0), (42.9, 18.7), (39.5, 10.1), (40.0, 9.9), (28.9, -18.6), (15.3, -24.8), (14.0, -22.2),
              (14.4, -22.1), (13.2, -19.6), (-2.2, -26.4)]
    p.append(part(s.ring(ground), 0, 9.0))
    # The tulip feet where the roof comes down to the ground, and the service block on the south side.
    for a, o in ((-41.2, 16.0), (-31.9, -25.5), (6.6, -40.2), (41.3, -15.6)):
        p.append(part(s.circle(a, o, 2.2, 12), 0, 9.0))
    p.append(part(s.ring([(7.9, -21.9), (10.1, -27.0), (15.3, -24.8), (13.2, -19.6)]), 0, 7.0))
    # The three galleries, stacked: 1 at 7 m (west to east), 2 at 14 m (north-west to south-east), 3 at 21 m (north to south).
    p.append(part(s.ring([(23.5, 39.8), (9.5, 45.2), (-21.4, -34.6), (-7.5, -40.0)]), 7.0, 14.0))
    p.append(part(s.ring([(33.7, -29.3), (19.9, -35.3), (-14.7, 42.7), (-0.9, 48.8)]), 14.0, 21.0))
    p.append(part(s.ring([(43.1, -7.4), (-36.8, 23.5), (-31.4, 37.4), (48.4, 6.6)]), 21.0, 28.0))
    # The roof: the hexagon as a low dome from the eaves at 8 m, and over it a smaller hexagon drawn in towards the
    # tower, a pyramid, so that the hat rises to a point at the tower. Only the tubes' ends stand out of it, gallery 3's
    # the most.
    hexagon = [(-8.1, 52.5), (41.4, 33.5), (49.6, -18.8), (8.2, -52.2), (-41.4, -32.9), (-49.4, 19.5)]
    ta, to = -9.0, 6.0            # the tower
    def tier(f):
        return s.ring([(ta + f * (a - ta), to + f * (o - to)) for a, o in hexagon])
    p.append(part(tier(1.0), 8.0, 31.0, 23.0, 'dome'))
    p.append(part(tier(0.32), 26.0, 35.0, 9.0, 'pyramidal'))
    # The tower, its terrace at 37 m, and the spire to 77 m.
    p.append(part(s.circle(ta, to, 4.0, 6), 0, 35.0))
    p.append(part(s.circle(ta, to, 7.3, 6), 35.0, 37.0))
    p.append(part(s.circle(ta, to, 3.0, 6), 37.0, 52.0))
    p.append(part(s.circle(ta, to, 2.2, 6), 52.0, 77.0, 25.0, 'pyramidal'))
    # The ground it covers: OpenStreetMap's outline of the roof.
    o = [[6.181847, 49.107756], [6.18194, 49.107831], [6.181989, 49.107833], [6.182033, 49.107841], [6.182073, 49.107855],
         [6.182107, 49.107875], [6.182133, 49.1079], [6.18215, 49.107926], [6.182159, 49.107965], [6.182149, 49.108003],
         [6.182202, 49.108045], [6.182296, 49.108069], [6.182275, 49.108105], [6.182301, 49.108127], [6.18204, 49.108572],
         [6.181686, 49.108609], [6.181671, 49.108635], [6.181601, 49.108618], [6.181322, 49.108646], [6.180864, 49.108274],
         [6.181128, 49.107828], [6.181847, 49.107756]]
    # Its mark: the spire over the hat-shaped roof, a gallery's glazed end standing out on each side.
    mark = ['.....#.....',
            '.....#.....',
            '.....#.....',
            '....###....',
            '##..###..##',
            '##.#####.##',
            '.#########.',
            '###########',
            '#.........#',
            '#.........#']
    # Seen from the forecourt on the station side, looking south-east along gallery 2.
    return {'o': [o], 'p': p, 'v': 120, 'g': mark}
