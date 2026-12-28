"""Kunstsilo, Kristiansand: a grain silo of 1935 (Arne Korsmo and Sverre Aasland, as Dezeen gives it) made into an art museum by Mestres Wåge, BAX and
Mendoza Partida, opened in 2024. Three rows of ten joined cylinders carry a glazed roof terrace; a stair tower with a sloping top stands at the north
end, a white block floats over a glazed ground floor on the quay side, and a taller metal-clad block stands behind.

Plan and heights: the architects' published plan, cross-section and long section, which carry scales (arkitektur.no, hicarquitectura.com), measured
from the ground: silos 37.2 m (Dezeen says 37), terrace glass 40.7, its roof 41.4, tower 43.9 falling to 42.7, quay block 21.2 from 2.4, rear block 27.8.
Placed by the silos in Norway's national 1 m lidar, flown before the conversion (old silo top 34.3), and by OpenStreetMap's outline (way 109879084),
which agrees within a metre. A square-on photograph over the harbour gives the quay block 21.2 m on its measured width.
Left out: the plant storey on the rear block, balconies, the quay crane.

`along` runs south-south-east (bearing 168.4) with the quay, `out` towards the water.
"""
import math


def draw(h):
    s = h.site(168.4, 58.138254586, 7.997124625)
    part = h.part
    X0, W, P, R = -17.7, 2.3, 4.62, 2.62     # first silo's north edge, the rows' west edge, spacing, outer radius

    def scallops(r):
        """The outline round the three rows of ten cylinders, radius r."""
        ca = [X0 + R + P * i for i in range(10)]
        co = [W - R - P * i for i in range(3)]
        t = math.degrees(math.acos(P / 2 / r))      # where two neighbours meet
        pts = []

        def arc(a, o, d0, d1):
            n = max(3, round((d1 - d0) / 24))
            for i in range(n + 1):
                x = math.radians(d0 + (d1 - d0) * i / n)
                pts.append((a + r * math.cos(x), o + r * math.sin(x)))
        for i in range(10):         # east side, going south
            arc(ca[i], co[2], 180 + (0 if i == 0 else t), 360 - (0 if i == 9 else t))
        arc(ca[9], co[2], 0, 90 - t)
        arc(ca[9], co[1], -90 + t, 90 - t)
        arc(ca[9], co[0], -90 + t, 0)
        for i in range(9, -1, -1):  # west side, going back north
            arc(ca[i], co[0], 0 if i == 9 else t, 180 - (0 if i == 0 else t))
        arc(ca[0], co[0], 180, 270 - t)
        arc(ca[0], co[1], 90 + t, 270 - t)
        arc(ca[0], co[2], 90 + t, 180)
        out = []
        for q in pts:
            if not out or math.dist(q, out[-1]) > .05:
                out.append(q)
        return out
    outer = scallops(R)
    p = [part(s.ring(outer), 0, 37.2)]
    glass = part(s.ring(outer), 37.2, 40.7)
    glass[0].append(s.ring(scallops(R - .25))[::-1])
    p.append(glass)
    p.append(part(s.box(-17.3, 20, -10.4, -2.7), 37.2, 41.4))       # the terrace's closed middle and its roof
    tower = part(s.box(-26.2, -17.3, -11.1, 0), 0, 43.9, 1.2, 'skillion')
    tower[5] = 168.4
    p.append(tower)
    p.append(part(s.box(-26.2, 28.8, -.3, 10.7), 2.4, 21.2))
    p.append(part(s.box(-25.6, 28.2, -.3, 6.6), 0, 2.4))
    rear = [(-35.4, -26.4), (11, -26.4), (11, -9.9), (-26.2, -9.9), (-26.2, -10.6), (-35.4, -10.6)]
    p.append(part(s.ring(rear), 0, 27.8))
    o = [(-35.4, -26.4), (11, -26.4), (11, -12.2), (28.6, -12.2), (28.8, 10.7), (-26.2, 10.7), (-26.2, -10.6), (-35.4, -10.6)]
    return {'o': [s.ring(o)], 'p': p, 'v': 105,
            'g': ['##.........',
                  '##.#######.',
                  '##.........',
                  '##.#.#.#.#.',
                  '##.#.#.#.#.',
                  '##.#.#.#.#.',
                  '###########',
                  '###########',
                  '########.##',
                  '###.##.####',
                  '###########']}
