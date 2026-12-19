"""Schaubühne am Lehniner Platz, Kurfürstendamm 153, Berlin: Erich Mendelsohn's Universum cinema (1926-28), rebuilt
inside as a theatre by Jürgen Sawade (1978-81). The WOGA housing that wraps round it is drawn by nobody here.

From two Wikimedia Commons photographs, "Schaubuehne am Lehniner Platz 2009 IMGP1721.JPG" (the east flank and the
rounded end, with the fin seen side-on) and "Berlin Schaubühne nachts.jpg" (the rounded end from Kurfürstendamm, the
fin end-on behind it), and the OpenStreetMap footprint (way 24830308, wikidata Q569461): a block 64 m long and 41 m
wide whose north end is a half-circle of 20.5 m radius facing the boulevard. No heights are published (Wikipedia and a
search found none); all are estimated from the photographs, scaled from a two-storey band of about 9.5 m: a brick band
with a glazed ground floor and a ribbon window runs round the whole block; above it, set back, the brick drum of the
auditorium, rounded at the front and highest there (about 14.5 m), its roof line falling towards the rear; on the
axis at the front of the drum the narrow fin, about 5 m thick and 19 m long, its front end over the band and about 24 m high, its top
sloping down to the back; behind the drum, low service blocks a little above the band. The stage annex to the south
(OSM way 24830311) is not seen in either photograph and is left out.

`along` runs up the building's axis towards Kurfürstendamm (bearing 4.5); `out` runs east, towards Lehniner Platz. The
rear wall is at along = -32, the tip of the rounded end at along = 52, the flanks at out = -20.8 and 20.5.
"""
import math


def draw(h):
    s = h.site(4.5)
    part = h.part

    def stadium(a_back, a_mid, half, r, n=18):
        """A block from a_back to a_mid, half wide, ending in a half-circle of radius r centred at (a_mid, 0)."""
        pts = [(a_back, -half)]
        for i in range(n + 1):
            t = math.radians(-90 + 180 * i / n)
            pts.append((a_mid + r * math.cos(t), r * math.sin(t)))
        pts.append((a_back, half))
        return s.ring(pts)

    p = []
    # The footprint as OpenStreetMap maps it: rectangle and rounded north end.
    osm = [[13.302144, 52.4988188], [13.3022009, 52.4988362], [13.302265, 52.4988444], [13.3023044, 52.4988472],
           [13.3023336, 52.4988468], [13.3024139, 52.4988368], [13.3024644, 52.4988216], [13.3025112, 52.498799],
           [13.30255, 52.4987738], [13.3025736, 52.4987461], [13.3025972, 52.4987179], [13.3026037, 52.4986892],
           [13.3026074, 52.4986464], [13.3025393, 52.4980785], [13.3023629, 52.4980872], [13.3019277, 52.4981092],
           [13.3020104, 52.49868], [13.302016, 52.4987127], [13.3020389, 52.4987453], [13.3020668, 52.4987741],
           [13.3021016, 52.4987957], [13.302144, 52.4988188]]
    # The glazed ground floor, set a little in under the band.
    p.append(part(stadium(-31.4, 31.5, 19.9, 19.7), 0, 4.2))
    # The band: the ribbon-window storey and its parapet, all round the block.
    p.append(part([[q[0], q[1]] for q in osm], 4.2, 9.5))
    # Behind the drum: the low service blocks over the rear, a little above the band.
    p.append(part(s.box(-31.5, 4, -17, 17), 9.5, 11.5))
    p.append(part(s.box(-28, -20, -15, -8), 11.5, 13.0))
    # The auditorium drum, set back from the band, rounded at the front; its roof steps down towards the rear.
    p.append(part(stadium(24, 31.5, 16.0, 16.0), 9.5, 14.5))
    p.append(part(s.box(14, 24, -16, 16), 9.5, 13.6))
    p.append(part(s.box(4, 14, -16, 16), 9.5, 12.4))
    # The fin on the axis at the front of the drum: highest at its front end, its top sloping down to the back.
    z = 24.0
    for a0, a1 in ((44, 50), (39, 44), (35, 39), (31, 35)):
        p.append(part(s.box(a0, a1, -2.5, 2.5), 9.5, z))
        z -= 1.6
    # Its mark: the fin over the drum and the long band, seen from the east flank.
    mark = ['.......##..',
            '.....####..',
            '...######..',
            '....######.',
            '##########.',
            '###########',
            '###########',
            '#.#.#.#.#.#']
    # Seen from Lehniner Platz, as in the 2009 photograph: the camera looks west at the east flank, the rounded end
    # to the right and the fin side-on.
    return {'o': [osm], 'p': p, 'v': 255, 'g': mark}
