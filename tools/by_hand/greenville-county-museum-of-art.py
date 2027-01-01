"""Greenville County Museum of Art, 420 College Street, Heritage Green, Greenville, South Carolina.

Built for the museum in 1974 (Craig, Gaulden and Davis): one windowless block of ribbed concrete on a wedge-shaped plan,
under a flat roof. Its short south-west face, a little wider than it is high, holds the deep entrance recess above a
flight of steps; the long walls run back from it at an angle to a point on the east side.

Sources: OpenStreetMap way 1020170995 (named for the museum) for the wall lines, which fit the Esri aerial; photographs
of the entrance face with the museum's name on it (visitgreenvillesc.com, Wikipedia, gcma.org).
Height is read from the photographs, none is published: the entrance face is three quarters as high as it is wide
(16.3 m on the map), so 12 m; the long walls behind it stand a little lower (11.2). The ground falls to the north, where the walls stand a storey higher; the drawing keeps
the height at the entrance.
Left out: the entrance steps and their side walls, the recess itself, roof machinery.

`along` runs east, `out` runs south.
"""


def draw(h):
    s = h.site(90, 34.8565, -82.4007)
    o = [(-22.6, -25.7), (34.1, -0.9), (-11.3, 41.7), (-26.1, 34.8), (-21.6, 29.3)]
    return {'o': [s.ring(o)], 'p': [h.part(s.ring(o), 0, 11.2), h.part(s.ring([(-26.1, 34.8), (-11.3, 41.7), (-6.5, 37.2), (-21.6, 29.3)]), 0, 12)], 'v': 25, 'g': [
        '###########',
        '###########',
        '####...####',
        '####...####',
        '####...####',
        '###########']}
