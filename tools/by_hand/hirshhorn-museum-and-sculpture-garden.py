"""Hirshhorn Museum and Sculpture Garden, Independence Avenue at 7th Street SW (Gordon Bunshaft, Skidmore, Owings &
Merrill; built 1969-1974).

From the view from the sunken sculpture garden across Jefferson Drive (Wikimedia Commons, "Hirshhorn Museum
(3452040774).jpg"), the view from the plaza ("Hirshhorn Museum DC 2007.jpg"), the view from under the drum ("Hirshhorn
Museum (underneath).jpg"), and the dimensions in the building's Wikipedia article: a hollow concrete drum 70 m across
and 25 m tall, raised 4.3 m above the plaza on four sculptural piers, round a court 35 m across with a fountain 18 m
across. Those four figures are published. Estimated from the photographs: the one window, a band on the Mall side
from about 13.7 m to 18.8 m and some 29 m wide, with a balcony slab projecting about 1.5 m under it; the fountain basin's
height. The drum's place, the four piers and the glazed lobby under the south side are OpenStreetMap's (its rings fit
the published diameters within half a metre); OSM's heights are not used.
`along` runs east, `out` runs south, from the middle of the drum.
"""


def draw(h):
    ring = h.mapped['p'][0][0][0]
    lon = sum(q[0] for q in ring[:-1]) / (len(ring) - 1)
    lat = sum(q[1] for q in ring[:-1]) / (len(ring) - 1)
    s = h.site(90, lat, lon)
    part = h.part
    R, r = 35.3, 17.6              # outer and court radii, published as 70 m and 35 m
    lift, top = 4.3, 25.0          # underside of the drum and the parapet, published
    win0, win1 = 13.7, 18.8        # the window band, estimated
    north = -90                    # the Mall side, in arc degrees (0 = along = east, 90 = out = south)
    half = 24.5                    # half the window's angle: a 29 m chord
    cuts = [north - half] + [north + half + 311 / 7 * i for i in range(8)]

    def arc(a, b, radius=R):
        return s.arc(0, 0, r, radius, a, b, max(4, round((b - a) / 5)))
    p = []
    # Under the drum: the four piers and the glazed lobby, as OpenStreetMap outlines them.
    for q in h.mapped['p'][2:7]:
        p.append(part(q[0][0], 0, lift))
    # The fountain in the open court.
    p.append(part(s.circle(0, 0, 9.0, 36), 0, 0.6))
    # The drum, in eight arcs round the court: seven of plain wall from its underside to the parapet ...
    for a, b in zip(cuts[1:], cuts[2:]):
        p.append(part(arc(a, b), lift, top))
    # ... and one over the window, where the glass stands back between the wall below and the wall above.
    a, b = cuts[0], cuts[1]
    p.append(part(arc(a, b), lift, win0))
    p.append(part(arc(a, b, R - 1.2), win0, win1))
    p.append(part(arc(a, b), win1, top))
    # The balcony slab under the window.
    p.append(part(arc(a - 3, b + 3, R + 1.5), win0 - 0.7, win0))
    mark = ['...........',
            '.#########.',
            '###########',
            '###########',
            '###.....###',
            '##.#####.##',
            '###########',
            '###########',
            '.#########.',
            '..##...##..',
            '..##...##..']
    # Seen from the Mall and the sculpture garden, as in the photographs: the camera looks south at the window.
    return {'o': h.mapped['o'], 'p': p, 'v': 180, 'g': mark}
