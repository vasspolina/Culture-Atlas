"""Explosion Museum of Naval Firepower, Heritage Way, Priddy's Hard, Gosport: the brick powder store called the Grand Magazine (dated
1771 by a review of the museum) and the later brick ranges of the naval armaments depot joined to it.

The Grand Magazine is a long, low-walled building under one big steep roof, end gables to north-west and south-east, standing alone in a
grass court. A narrow passage joins it to a long two-storey range behind; a wing closes the court on the north-west, and on the side of
the old camber (the boat basin) lie lower halls and sheds.

Sources: photographs from Heritage Way of the magazine's side and both gables and of the whole site from the air (stock, press, blogs),
Esri aerial, Environment Agency 1 m lidar, OpenStreetMap's outlines (its three buildings tagged as the museum). Measured in the lidar,
above the court: magazine 9.6 m at the ridge and 4.1 at the eaves, long range 8.6 and 6.1, wing 7.6 and 4.6, front hall 6, passage 3.6, the
sheds by the water 3.3 to 4.9. The plans are read from the lidar, which lies up to 1.5 m north-west of the map. Estimated: the joints
between the low sheds. Left out: the raking buttresses of the magazine (not seen on every side), the guns and lamps, and the other
buildings of the depot along Heritage Way.

Frame: h.site(145) at 50.8075, -1.12635: `along` runs south-east with the magazine, `out` south-west to Heritage Way, in metres.
"""


def draw(h):
    s = h.site(145, 50.8075, -1.12635)
    P, b, r = h.part, s.box, s.ring

    def gab(a0, a1, o0, o1, eaves, ridge, across=False):
        q = P(b(a0, a1, o0, o1), 0, ridge, round(ridge - eaves, 2), 'gabled')
        q[5] = 145 if across else 55                      # the way the roof slopes
        return q

    p = [gab(-24.5, 12.8, 8, 25.8, 4.1, 9.6),             # Grand Magazine
         gab(-9.2, -4.8, -.5, 8, 2.2, 3.6, True),         # passage
         gab(-37.8, 24.6, -8.6, -.5, 6.1, 8.6),           # long range
         gab(-49.6, -37.4, -10, 24, 4.6, 7.6, True),      # north-west wing
         gab(-42.5, -20.2, -15.6, -8.6, 3.8, 6),          # hall in front of the long range
         gab(-20.2, -13.2, -30.6, -8.6, 3.2, 4.6, True),
         P(b(-9.2, -1, -30, -8.6), 0, 3.3), P(b(-13.2, -9.2, -11.5, -8.6), 0, 3.3),
         gab(-1, 16.8, -30.6, -22.6, 3.2, 4.5), P(b(-1, 20.8, -22.6, -15.6), 0, 3.4),
         gab(3.2, 20.8, -21.4, -15.6, 3.4, 5), P(b(-1, 23.6, -15.6, -8.6), 0, 3.6)]
    o = [b(-24.5, 12.8, 8, 25.8),
         r([(-49.6, -10), (-42.5, -10), (-42.5, -15.6), (-20.2, -15.6), (-20.2, -30.6), (-13.2, -30.6), (-13.2, -11.5), (-9.2, -11.5), (-9.2, -30), (-1, -30), (-1, -30.6), (16.8, -30.6),
            (16.8, -22.6), (20.8, -22.6), (20.8, -15.6), (23.6, -15.6), (23.6, -8.6), (24.6, -8.6), (24.6, -.5), (-4.8, -.5), (-4.8, 8), (-9.2, 8), (-9.2, -.5), (-37.4, -.5), (-37.4, 24), (-49.6, 24)])]
    return {'o': o, 'p': p, 'v': 15, 'g': [
        '.......#...',
        '..######...',
        '.########..',
        '###########',
        '####.....##',
        '####.....##',
        '####..#..##',
        '####..#..##',
        '###########']}
