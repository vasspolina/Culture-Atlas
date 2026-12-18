"""Klassik Stiftung Weimar: Goethe's house on the Frauenplan, Weimar (built 1707 to 1709 for Georg Caspar
Helmershausen; remodelled for Goethe 1792 to 1795, the staircase after his design, works led by Heinrich Meyer).

The record is the foundation, which runs more than twenty sites; its pin and address (Frauenplan 1) are the
Goethe-Nationalmuseum, and the pin falls on Goethe's house, which OpenStreetMap maps as the multipolygon
"Goethe-Wohnhaus" (relation 3145143, wikidata Q882721): the house with its two inner courts, given one height of
9.6 m. That outline is kept here and split into what the
photographs show: the front house on the Frauenplan, two full storeys under a slate mansard with a row of dormers;
the rear house on the garden, one storey under a tall tiled mansard with dormers; and the two-storey wings and the
bridge range that close the courts. The museum's exhibition building to the east (its own OpenStreetMap way) is not
drawn here.

Sources: the de.wikipedia article "Goethes Wohnhaus" (front and rear house, ground floor and upper floor each, the
courts and the bridge room between them, dates); OpenStreetMap (outline, building:levels 2, roof:levels 1, mansard);
Wikimedia Commons photographs of the Frauenplan front (030430-goethehaus.jpg), of the garden side
(Goethes Garten in Weimar.jpg; 19750528109UR ... HH.jpg) and of the court (Exkursion nach Weimar, Innenhof). No
heights are published; all are estimated from the photographs against people and windows: front cornice 9.6 m,
front mansard to 14.5 m (facade about 34 m long, fourteen window bays); rear eave 4.5 m, its roof to 9 m; wings and
bridge range 8.5 m to the eave, 10.5 m to the top.

`along` runs east-north-east along the Frauenplan front (bearing 69); `out` runs square to it, south-south-east, from
the front (out = -7) back to the garden (out = 13). The square lies on the north-north-west side, so the camera looks
south-south-east at the front.
"""


def draw(h):
    s = h.site(69, 50.97756, 11.32874)
    part = h.part
    # OpenStreetMap's outline of the house (relation 3145143), with its two courts: [lon, lat].
    outline = [
        [[11.328689,50.977424], [11.328454,50.97737], [11.328438,50.977449], [11.328483,50.977462], [11.328413,50.977533], [11.328497,50.977562], [11.328761,50.977638], [11.328861,50.977648], [11.328889,50.97757], [11.328946,50.977507], [11.328847,50.977483], [11.328856,50.977462], [11.328689,50.977424]],
        [[11.328671,50.977489], [11.328657,50.977509], [11.328549,50.977482], [11.328575,50.977442], [11.328684,50.97747], [11.328671,50.977489]],
        [[11.328861,50.977563], [11.328717,50.977528], [11.328747,50.977485], [11.328826,50.977505], [11.328821,50.977515], [11.32888,50.977529], [11.328861,50.977563]],
    ]
    p = []
    # Front house on the Frauenplan: two storeys to the cornice, a slate mansard with dormers above.
    front = s.ring([(-22.5, -5.4), (-15.8, -6.3), (4.5, -7.6), (11.4, -6.1), (10.1, 2.7), (-20.9, 2.7)])
    p.append(part(front, 0, 14.5, 4.9, 'mansard'))
    # Rear house on the garden: one storey under a tall tiled mansard.
    rear = s.ring([(-25.2, 8.1), (3.6, 8.0), (3.7, 13.1), (-8.8, 12.9), (-26.3, 12.6)])
    p.append(part(rear, 0, 9.0, 4.5, 'mansard'))
    # The wings and the bridge range between the courts: two storeys under low roofs.
    west = s.ring([(-20.9, 2.7), (-15.6, 2.7), (-15.6, 8.1), (-25.2, 8.1), (-24.2, 4.0), (-20.7, 3.7)])
    middle = s.ring([(-7.4, 2.7), (-2.8, 2.7), (-2.5, 8.0), (-7.3, 8.0)])
    east = s.ring([(8.0, 2.7), (10.1, 2.7), (11.4, 10.7), (3.9, 10.7), (3.6, 8.0), (3.4, 7.9), (3.5, 6.7), (7.9, 6.7)])
    for ring in (west, middle, east):
        p.append(part(ring, 0, 10.5, 2.0, 'hipped'))

    # The fourteen dormers of the front, one over each window bay (three, eight, three), set back from the cornice.
    def facade(a):
        pts = [(-22.5, -5.4), (-15.8, -6.3), (4.5, -7.6), (11.4, -6.1)]
        for (a0, o0), (a1, o1) in zip(pts, pts[1:]):
            if a <= a1:
                return o0 + (o1 - o0) * (a - a0) / (a1 - a0)
        return pts[-1][1]
    bays = [-21.0, -18.6, -16.3] + [-12.4 + 2.4 * i for i in range(8)] + [6.3, 8.4, 10.4]
    for a in bays:
        o = facade(a)
        p.append(part(s.box(a - 0.6, a + 0.6, o + 0.4, o + 1.9), 9.6, 11.7, 0.6, 'gabled'))
    # The four large dormers of the rear house, on the garden side.
    for a in (-19.5, -12.5, -5.5, 0.5):
        p.append(part(s.box(a - 0.8, a + 0.8, 10.6, 12.3), 4.5, 7.0, 0.7, 'gabled'))
    # Its mark: the long front, two rows of windows, the door in the middle, the mansard with its dormers.
    mark = ['..#######..',
            '.#.#.#.#.#.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    # Seen from the Frauenplan, looking south-south-east at the front.
    return {'o': outline, 'p': p, 'v': 159, 'g': mark}
