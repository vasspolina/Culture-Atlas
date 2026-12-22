"""Museo de Arte Costarricense, San José: the old terminal of La Sabana airport (Aeropuerto La Sabana / El Coco), at
the east end of Parque Metropolitano La Sabana.

Neocolonial terminal and control tower, designed by Teodorico Quirós (per Spanish Wikipedia), built in the late
1930s (the Salón Dorado relief by Louis Féron is dated 1940); a museum since 1978. White stucco, orange tile roofs.

Sources: the OpenStreetMap outline of way 38934051 (tagged Museo de Arte Costarricense, 2 levels; about 58 m north to
south), the main Commons photograph (Museo_de_Arte_Costarricense.jpg, 2013) taken from the east across the forecourt:
from left (south) a low flat-roofed wing with a curved end, a one-storey front block under a tiled hipped roof, the
two-storey range behind it, the control tower rising behind the front roof, the arched carriage passage with a terrace
over it, and a two-storey hipped block at the north end that steps forward. No published heights or plan dimensions
were found: every height here is estimated from that photograph, scaled by the mapped length (58 m), so about +-1.5 m.
Plan positions follow the mapped outline; how far back the tower and the rear range stand is estimated.

Frame: `along` runs north along the east (front) facade (bearing 3); `out` runs east, toward the forecourt; the front
face is at out = 10. The camera looks west at the front (v = 270).
"""


def draw(h):
    s = h.site(3)
    P = h.part

    osm = [[-84.0990997, 9.9356809], [-84.0990863, 9.9356968], [-84.0990595, 9.9357007], [-84.0990327, 9.9356928],
           [-84.0990206, 9.9356769], [-84.099019, 9.9356558], [-84.0988637, 9.9356459], [-84.0988705, 9.9355436],
           [-84.0989282, 9.9355463], [-84.0989435, 9.9352843], [-84.0988977, 9.9352814], [-84.0989005, 9.9352452],
           [-84.0989751, 9.935251], [-84.0989817, 9.9352292], [-84.0989971, 9.935208], [-84.0990245, 9.9351871],
           [-84.0990537, 9.9351772], [-84.0990793, 9.9351766], [-84.0991111, 9.9351838], [-84.0991369, 9.9352017],
           [-84.0991565, 9.9352216], [-84.0991681, 9.9352467], [-84.0991731, 9.9352768], [-84.0991719, 9.9353073],
           [-84.0991634, 9.9353316], [-84.0991497, 9.935348], [-84.0991479, 9.9353898], [-84.0991194, 9.9353877],
           [-84.0991171, 9.935446], [-84.0991672, 9.9354479], [-84.0991639, 9.9355116], [-84.0991152, 9.9355104],
           [-84.0991078, 9.9356611], [-84.0990997, 9.9356809]]
    pts = [s.of(p) for p in osm[:-1]]

    parts = []
    # south wing: one storey, flat roof with a balustrade, curved south end (the mapped curve, cut at along -10)
    south = [(a, o) for a, o in pts if a < -9.5]
    parts.append(P(s.ring([(-10, 10)] + south + [(-10, -13.6)]), 0, 5))
    # west annexes, one storey
    parts.append(P(s.box(-8.4, -3.8, -13.6, -9.5), 0, 5))
    parts.append(P(s.box(2.5, 9.5, -15.6, -9.5), 0, 5))
    # the two-storey range behind the front, tiled hipped roof
    parts.append(P(s.box(-10.5, 14.8, -10, 3), 0, 10, 2, 'hipped'))
    # one-storey front block under a hipped tiled roof
    parts.append(P(s.box(-10.5, 8, 3, 10), 0, 7, 2.2, 'hipped'))
    # carriage passage with a terrace above it
    parts.append(P(s.box(8, 14.8, 3, 10), 0, 8))
    # north block: two storeys, steps forward, hipped tiled roof
    parts.append(P(s.box(14.8, 26.2, -10.2, 16.6), 0, 11, 2, 'hipped'))
    # rounded north tip behind it (the mapped curve)
    north = [(a, o) for a, o in pts if a > 26]
    parts.append(P(s.ring([(26.2, -10.2)] + north + [(26.2, 1)]), 0, 7.5))
    # control tower: shaft with corner piers, balcony, lantern, tiled pyramid roof
    parts.append(P(s.box(3, 9, -4, 2), 0, 14.5))
    for a, o in ((3, -4), (8.2, -4), (3, 1.2), (8.2, 1.2)):
        parts.append(P(s.box(a - 0.3, a + 1.1, o - 0.3, o + 1.1), 9.5, 11.6, 0.6, 'pyramidal'))
    parts.append(P(s.box(2.6, 9.4, -4.4, 2.4), 14.5, 15.0))
    parts.append(P(s.box(3.6, 8.4, -3.4, 1.4), 15.0, 19.6, 2, 'pyramidal'))

    return {
        'o': [s.ring(pts)],
        'p': parts,
        'v': 270,
        'g': ['....#......',
              '...###.....',
              '....#......',
              '....#......',
              '....#...###',
              '..#####.###',
              '###########',
              '###########'],
    }
