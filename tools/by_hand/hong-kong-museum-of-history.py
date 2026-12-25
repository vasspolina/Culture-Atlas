"""Hong Kong Museum of History, 100 Chatham Road South, Tsim Sha Tsui East (P&T Architects and Engineers, opened 1998;
it shares a piazza with the Hong Kong Science Museum of 1991 to the south).

OpenStreetMap maps the building as a relation ('Hong Kong Museum of History', relation 10331794: outer way 99148524 and
an inner way 749325698, the open planted void in the middle) with no heights. The outline agrees with Esri satellite
imagery once that imagery is moved about 6 m west, and is kept as it is. Published: gross floor area 17,500 m2 (museum
website). No height or storey count is published; all heights here are estimates from photographs.

What the aerial view shows, and what is drawn: along the curved north-west side, toward Cheong Wan Road, a row of five
gallery halls under rounded grey roofs, stepping out and growing toward the north-east, with a small drum at the
north-east end; in front of them, toward the piazza, a flat-roofed block of about four storeys (the facade seen in
photographs: grey-blue panels, ribbon windows, glass entrance porch) with the round drum of the entrance hall rising
above it at its south-west end and two small round stair towers beyond; a lower two-storey wing with a ribbed glazed
roof running south-east beside the piazza; and a block on the east side of the void. Heights (estimated): front block
20 m, gallery halls 17 m at the eaves and 23 m at the crown, entrance drum 25 m, east block 18 m, south-east wing 12 m.
Photographs seen: the piazza facade and entrance from the south (several, 2011 to 2017), the temporary porch of 2014,
the south-east wing from the piazza, and the Esri aerial view. The glass porch and canopies are not drawn.
`along` runs north-east along the piazza front (bearing 49); `out` runs south-east toward the piazza; the pin is the
origin, and the piazza face of the front block is at out = 23.
"""

OUTLINE = [[114.1769371, 22.3015748], [114.176967, 22.3015984], [114.1768792, 22.3017132], [114.1769176, 22.3017941],
           [114.1769882, 22.3018579], [114.1769768, 22.3018709], [114.1769904, 22.3018876], [114.1769929, 22.3019224],
           [114.1770033, 22.3019566], [114.1770206, 22.301989], [114.1770405, 22.3020174], [114.177067, 22.3020453],
           [114.1770955, 22.3020657], [114.1770831, 22.3020782], [114.1770945, 22.302112], [114.1771072, 22.3021464],
           [114.1771243, 22.302178], [114.1771458, 22.3022109], [114.1771723, 22.3022395], [114.1772021, 22.3022655],
           [114.1771944, 22.3022837], [114.1772089, 22.3023262], [114.1772285, 22.3023657], [114.1772529, 22.3024022],
           [114.1772813, 22.3024352], [114.1773156, 22.3024662], [114.1773608, 22.3024973], [114.1774111, 22.3025221],
           [114.1774654, 22.3025398], [114.1775143, 22.3025385], [114.1776568, 22.3023896], [114.1776982, 22.302412],
           [114.1777226, 22.3024148], [114.1777468, 22.3024114], [114.1777692, 22.3024022], [114.1777881, 22.3023877],
           [114.1778026, 22.3023683], [114.1778107, 22.3023459], [114.1778117, 22.3023223], [114.1778055, 22.3022994],
           [114.1777877, 22.3022594], [114.1778511, 22.3021843], [114.1778136, 22.3021576], [114.1778397, 22.3021414],
           [114.1778241, 22.3018761], [114.1778775, 22.3018187], [114.178026, 22.3016662], [114.1778701, 22.3015367],
           [114.1777442, 22.3014216], [114.1774552, 22.3017189], [114.1772647, 22.3015553], [114.17697, 22.3013204],
           [114.1768541, 22.3014465], [114.176952, 22.3015229], [114.1769279, 22.301546], [114.1769218, 22.3015392],
           [114.1769043, 22.301532], [114.1768852, 22.3015327], [114.1768684, 22.3015412], [114.1768574, 22.3015558],
           [114.1768546, 22.3015731], [114.1768603, 22.3015897], [114.1768733, 22.3016024], [114.176891, 22.3016085],
           [114.1769081, 22.3016073], [114.1769232, 22.3015999], [114.1769339, 22.3015874], [114.1769371, 22.3015748]]


def draw(h):
    s = h.site(49)
    part = h.part
    p = []

    def hall(a0, a1, o_top, o_bot, bulge):
        """A gallery hall: square to the piazza front at the back, its north-west end rounded in plan."""
        pts = [(a0, o_bot)]
        for i in range(9):
            t = i / 8
            pts.append((a0 + (a1 - a0) * t, o_top + bulge * (2 * t - 1) ** 2))
        pts.append((a1, o_bot))
        return s.ring(pts)

    # The front block toward the piazza, about four storeys, reaching back to the gallery halls.
    p.append(part(s.ring([(-79.6, 0.0), (-62.0, 0.0), (-62.0, -4.0), (7.0, -4.0), (7.0, 23.2), (-79.6, 23.2)]), 0, 20))
    # The entrance hall's drum, rising above the front block at its south-west end, under a shallow dome.
    p.append(part(s.circle(-47.3, 12.9, 10.8), 0, 25, 2, 'dome'))
    # Two round stair towers at the south-west corner.
    p.append(part(s.circle(-74.6, 10.0, 5.0, 24), 0, 22))
    p.append(part(s.circle(-66.7, -2.5, 3.6, 24), 0, 22))
    # The five gallery halls along the curved north-west side, under rounded roofs.
    for a0, a1, o_top, o_bot in [(-58.9, -37.8, -21.6, -4.0), (-37.8, -14.9, -29.0, -4.0), (-14.9, 8.3, -35.6, -3.5),
                                 (8.3, 31.5, -46.0, -13.0), (31.5, 51.4, -48.0, -12.0)]:
        p.append(part(hall(a0, a1, o_top, o_bot, 4.0), 0, 23, 6, 'round'))
    # The small drum at the north-east end of the halls.
    p.append(part(s.circle(54.4, -12.4, 7.5), 0, 20, 2, 'dome'))
    # The block on the east side of the planted void.
    p.append(part(s.ring([(36.0, -12.0), (51.0, -12.0), (51.0, 9.0), (28.0, 32.0), (25.0, 25.0), (36.0, 5.0)]), 0, 18))
    # The narrow strip on the void's west side, joining the front block to the halls.
    p.append(part(s.box(7.0, 9.0, -13.0, 23.2), 0, 18))
    # The lower south-east wing beside the piazza, with its ribbed glazed roof.
    p.append(part(s.ring([(-19.8, 23.2), (7.0, 23.2), (7.0, 29.0), (28.0, 32.0), (28.2, 65.5), (-11.6, 65.5), (-11.6, 30.0),
                          (-19.8, 30.0)]), 0, 12))
    p.append(part(s.box(-9.0, 26.0, 27.0, 63.0), 12, 14, 2, 'gabled'))
    # Its mark: the four-storey piazza front, the entrance drum rising over it, the gallery roofs behind.
    mark = ['..###......',
            '.#####.....',
            '.#####.####',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '##..#######',
            '##..#######']
    # Seen from the piazza: the camera looks north-west at the entrance front.
    return {'o': [OUTLINE], 'p': p, 'v': 319, 'g': mark}
