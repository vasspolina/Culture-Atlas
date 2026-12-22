"""Institut du monde arabe, 1 rue des Fosses-Saint-Bernard, Paris 5e (Jean Nouvel with Architecture-Studio: Gilbert
Lezenes, Pierre Soria; competition 1981, opened 1987).

The building is a quadrilateral cut in two by a narrow fault clad in white marble that opens into a square patio. The
south block faces the forecourt (place Mohammed-V) and the Jussieu campus with its flat glass front of 240
moucharabieh panels; the north block follows the curve of the quai Saint-Bernard and narrows to nothing where the
fault reaches the street. The Tour des livres, a spiral library ramp, stands at the end of the south block behind the
glass. Sources: the Merimee notice ACR0001665 (plan, fault, patio open from the 4th to the 9th floor, ten levels, the
competition height of 36 m cut by about 5 m for the view of the Pantheon), French Wikipedia (about 75 m long), and the
photograph from the Ile Saint-Louis (Wikimedia Commons, "Institut du Monde Arabe au bord de la Seine.jpg"): the curved
glass north block at full height with a set-back top storey and a solid stone-clad east end with antennas.

Plan from OpenStreetMap's outline (way 22870791, cadastre, height 32 m), taken as it is: the long straight
south-west front, the curve, the fault from the quai to the patio, the patio. Published: about 31 to 32 m overall,
75 m long. Estimated: the main body at 28 m with the top storey set back to 31.5 m (north) and 32 m (south, the
terrace level), the glass-block base of the north block at 7 m, the patio floor at 12 m (the patio opens from the 4th floor), the plant on the roof. The Tour des
livres is inside the glass and is not drawn.

The frame is east and north of the pin in metres: `along` runs east, `out` runs south (h.site at bearing 90), so a
point (e, n) is s.at(e, -n).
"""


def draw(h):
    s = h.site(90)
    part = h.part

    def ring(pts):
        return s.ring([(e, -n) for e, n in pts])

    def shrink(pts, f):
        cx = sum(p[0] for p in pts) / len(pts)
        cy = sum(p[1] for p in pts) / len(pts)
        return [(cx + (x - cx) * f, cy + (y - cy) * f) for x, y in pts]

    # OpenStreetMap's outline, east/north of the pin: the ring runs in from the quai along the fault, round the patio
    # and back out.
    outline = [(-33.1, 24.7), (-30.8, 22.2), (-7.1, -2.7), (15.6, -26.4), (20.3, -31.3), (21.8, -29.7), (44.2, -5.8),
               (41.7, -3.2), (34.7, 3.8), (29.5, 9.0), (24.6, 13.2), (19.2, 17.1), (15.7, 19.7), (9.2, 23.4),
               (6.9, 24.3), (2.8, 25.5), (0.0, 25.9), (-14.4, 28.5), (13.4, 1.2), (17.1, 4.8), (27.9, -5.8),
               (17.4, -16.6), (6.5, -5.8), (10.9, -1.2), (-16.9, 25.7), (-24.2, 32.9), (-26.6, 30.6)]
    # The north block: from the mouth of the fault along the curve of the quai to the east end, back along the fault.
    north = [(-14.4, 28.5), (0.0, 25.9), (2.8, 25.5), (6.9, 24.3), (9.2, 23.4), (15.7, 19.7), (19.2, 17.1),
             (24.6, 13.2), (29.5, 9.0), (34.7, 3.8), (41.7, -3.2), (29.6, -4.2), (17.1, 4.8), (13.4, 1.2)]
    # The south block: the moucharabieh front to the south-west, the prow on the rue des Fosses-Saint-Bernard, the
    # patio cut out of its north side.
    south = [(-33.1, 24.7), (-30.8, 22.2), (-7.1, -2.7), (15.6, -26.4), (20.3, -31.3), (21.8, -29.7), (44.2, -5.8),
             (43.0, -4.6), (30.2, -5.9), (27.9, -5.8), (17.4, -16.6), (6.5, -5.8), (10.9, -1.2), (-16.9, 25.7),
             (-24.2, 32.9), (-26.6, 30.6)]
    patio = [(17.1, 4.8), (27.9, -5.8), (17.4, -16.6), (6.5, -5.8), (10.9, -1.2), (13.4, 1.2)]
    p = []
    p.append(part(ring(south), 0, 28.0))
    # The north block: a base of glass block, the banded curtain wall above it.
    p.append(part(ring(north), 0, 7.0))
    p.append(part(ring(north), 7.0, 28.0))
    p.append(part(ring(patio), 0, 12.0))
    # The top storey, set back from the fronts: the terrace level on the south block, a glazed band on the north.
    p.append(part(ring([(-26.0, 23.5), (-6.0, 2.5), (17.0, -24.5), (38.5, -6.5), (28.5, -6.5), (17.4, -14.0),
                        (5.0, -5.8), (9.0, -1.0), (-17.5, 24.5)]), 28.0, 32.0))
    p.append(part(ring(shrink([(-8.0, 26.0), (0.0, 24.6), (6.9, 22.8), (15.0, 18.6), (24.0, 12.0), (33.5, 3.0),
                               (38.5, -2.6), (29.6, -2.8), (17.1, 6.6), (11.0, 4.5)], 0.97)), 28.0, 31.5))
    # The solid east end of the south block, with plant and antennas on its roof.
    p.append(part(ring([(31.0, -18.0), (37.5, -11.2), (34.0, -7.8), (27.5, -14.6)]), 32.0, 34.0))
    p.append(part(ring([(18.0, -26.5), (22.0, -22.3), (19.5, -19.9), (15.5, -24.1)]), 32.0, 33.5))
    p.append(part(ring([(-20.0, 20.5), (-16.0, 16.3), (-13.6, 18.6), (-17.6, 22.8)]), 32.0, 33.5))
    p.append(part(ring([(20.0, 12.5), (24.0, 9.6), (22.5, 7.6), (18.5, 10.5)]), 31.5, 33.0))
    o = [s.at(e, -n) for e, n in outline]
    # Its mark: the moucharabieh front, a grid of square panels.
    mark = ['###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # The moucharabieh front faces south-west across the forecourt: the camera looks north-east at it.
    return {'o': [o + [o[0]]], 'p': p, 'v': 47, 'g': mark}
