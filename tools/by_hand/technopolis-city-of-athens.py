"""Technopolis City of Athens, the old gasworks of Gazi on Pireos street, today a cultural centre with the Industrial Gas Museum: every main
building of the works, its three gasholders and its three brick chimneys, all run by the City of Athens.

Plan from OpenStreetMap (ways 215710600 to 215710628 and 189636639 to 189636641), checked on Esri's aerial pictures of 2022, 2024 and 2026 and on
the site's own plan; the baths and the forge are moved 3 m to where the aerials show them.
Heights come from no survey (none is open for Athens): solved from seven photographs together against the plan (from a drone, from the watergas
tower, from the park and from between the buildings). Chimneys 34.5, 32.5 and 26.5 m, each within a metre or so; eaves of the old retorts 6.5,
of the machine works 6.7, of the new retorts 5 and of the purifiers 4.5, within a metre; the iron frame of gasholder 3 27, the watergas tower
29 at its ridge and gasholders 1 and 2 13 to 14, within two to three metres.
Estimated: the ridges of the tiled roofs, the hall and annexe beside the watergas tower, the old watergas house, the smaller sheds, the two steel
stacks (30 m) and the number of columns of the gasholders. Not drawn: the pipes of the condensers, stage roofs, kiosks, windows and garden walls.

Each group of buildings has its own frame, all measured from the pin; the number in a frame's name is the bearing it runs along.
"""
import math


def draw(h):
    LAT, LON = 37.9781, 23.7141
    s90, s60, s58, s54, s43, s99, s138 = (h.site(b, LAT, LON) for b in (90, 60, 58.5, 54.2, 42.6, 99.3, 138.4))
    p, outline = [], []

    def box(s, a, b, c, d, lo, hi, roof=0, shape='', falls=None):
        p.append([[s.box(a, b, c, d)], lo, hi, roof, shape, None if falls is None else falls % 360, 0])

    def house(s, brg, a, b, c, d, eaves, ridge, along=True, hip=False, e=.3):
        """walls and a tiled roof; the ridge runs along the frame, or across it"""
        box(s, a, b, c, d, 0, eaves - .1)
        falls = brg + (90 if along else 0)
        box(s, a - e, b + e, c - e, d + e, eaves - .1, ridge, round(ridge - eaves, 2), 'hipped' if hip else 'gabled', None if hip else falls)
        outline.append(s.box(a, b, c, d))

    def slope(s, pts, lo, hi, falls):
        p.append([[s.ring(pts)], lo - .2, hi, round(hi - lo, 2), 'skillion', falls % 360, 0])

    def chimney(s, a, o, top, r0, r1, foot, foot_h):
        box(s, a - foot, a + foot, o - foot, o + foot, 0, foot_h)
        n = 4
        for i in range(n):
            r = r0 + (r1 - r0) * i / (n - 1)
            p.append(h.part(s.circle(a, o, r, 8), foot_h + (top - .9 - foot_h) * i / n, foot_h + (top - .9 - foot_h) * (i + 1) / n))
        p.append(h.part(s.circle(a, o, r1 + .3, 8), top - .9, top))
        outline.append(s.box(a - foot, a + foot, o - foot, o + foot))

    def hoop(s, a, o, r, w, lo, hi, n):
        for d in (0, 180):
            p.append(h.part(s.arc(a, o, r - w, r, d, d + 180, n // 2), lo, hi))

    # the gate side: administration (Δ1), two storeys, with the small house at its end
    house(s90, 90, 34.8, 82.8, -36.2, -29.9, 7.4, 9.0)
    house(s90, 90, 89.9, 98.7, -36.3, -30.2, 7.9, 9.3, hip=True)
    # gasholder 1 (Δ2): a closed drum
    p.append(h.part(s90.circle(53.7, -3.7, 15.6, 24), 0, 13.0))
    hoop(s90, 53.7, -3.7, 15.6, .6, 13.0, 13.6, 24)
    outline.append(s90.circle(53.7, -3.7, 15.6, 24))
    # gasholder 2 (Δ4): a drum inside its iron frame
    p.append(h.part(s90.circle(18.1, .4, 8.7, 12), 0, 12.6))
    p.append(h.part(s90.circle(18.1, .4, 8.7, 12), 12.6, 13.9, 1.3, 'cone'))
    for i in range(12):
        t = math.radians(30 * i + 15)
        a, o = 18.1 + 9.6 * math.cos(t), .4 + 9.6 * math.sin(t)
        box(s90, a - .2, a + .2, o - .2, o + .2, 0, 13.6)
    hoop(s90, 18.1, .4, 9.9, .5, 13.6, 14.1, 12)
    outline.append(s90.circle(18.1, .4, 9.8, 24))
    # gasholder 3 (Δ15): the low iron drum and its tall open guide frame
    p.append(h.part(s90.circle(-106.5, -38.3, 15.8, 28), 0, 8.4))
    p.append(h.part(s90.circle(-106.5, -38.3, 15.8, 28), 8.4, 9.4, 1.0, 'cone'))
    for i in range(14):
        t = 2 * math.pi * i / 14
        a, o = -106.5 + 16.7 * math.cos(t), -38.3 + 16.7 * math.sin(t)
        box(s90, a - .35, a + .35, o - .35, o + .35, 0, 26.4)
    for lo in (17.4, 26.4):
        hoop(s90, -106.5, -38.3, 17.1, .8, lo, lo + .6, 14)
    outline.append(s90.circle(-106.5, -38.3, 17.2, 28))

    # the purifiers (Δ10), a long tiled hall with a short wing at the street end
    house(s43, 42.6, -8.4, 38.2, -19, -6.7, 4.5, 7.2)
    house(s43, 42.6, 24.5, 34.1, -25.7, -19.3, 4.2, 6.4)
    # purifiers and store (Δ9): the tiled house behind, the lower stone front with its gabled middle
    q = [(-35.9, -19.3), (-15.1, -23.8), (-13.0, -14.6), (-35.6, -14.6)]
    p.append(h.part(s54.ring(q), 0, 5.4))
    mid = [(-36.0, -17.0), (-14.0, -19.2)]
    slope(s54, [(-36.1, -19.6), (-15.2, -24.1), mid[1], mid[0]], 5.5, 7.7, 54.2 - 90)
    slope(s54, [mid[0], mid[1], (-12.8, -14.4), (-35.9, -14.4)], 5.5, 7.7, 54.2 + 90)
    outline.append(s54.ring(q))
    box(s54, -35.3, -13.0, -14.6, -5.6, 0, 4.6)
    slope(s54, [(-35.6, -14.4), (-12.7, -14.4), (-12.7, -5.2), (-35.6, -5.2)], 4.7, 6.6, 54.2 + 90)
    house(s54, 54.2, -28.0, -20.6, -14.4, -5.0, 6.7, 8.3, along=False)
    outline.append(s54.box(-35.3, -13.0, -14.6, -5.6))
    # pressure and distribution house (Δ5)
    house(s60, 60, -7.6, 3.8, 20.4, 31.0, 4.5, 7.0)

    # the old retorts (Δ6): the great stone hall to Pireos street, its side hall, and the open bay beside it
    house(s58, 58.5, -32.9, -15.2, 3.4, 52.5, 6.5, 9.6, along=False, e=.15)
    house(s58, 58.5, -15.2, -3.0, 39.3, 52.5, 6.5, 9.3, along=False, e=.15)
    box(s58, -22.7, -20.2, 16, 29, 8.0, 9.5)
    box(s58, -41.2, -32.9, 52.0, 52.5, 0, 5.2)
    box(s58, -41.2, -32.9, 40.2, 52.5, 5.2, 5.6)
    # the new retorts (Δ7): a metal roof with two raised lights
    house(s60, 60, -88.2, -40.1, 41.2, 53.4, 5.0, 8.2)
    for a, b in ((-85, -66), (-62.5, -43.5)):
        box(s60, a, b, 45.7, 48.9, 7.4, 8.9, .7, 'gabled', 150)
    # the three brick chimneys
    chimney(s58, -14.2, 24.1, 26.5, 1.5, 1.05, 1.7, 3.0)
    chimney(s60, -35.8, 47.4, 32.5, 1.75, 1.25, 1.9, 3.5)
    chimney(s60, -81.6, 13.6, 34.5, 2.05, 1.5, 2.4, 6.0)
    # the gate house at the corner of Persefonis street
    house(s138, 138.4, 16.7, 24.9, 103.2, 109.7, 3.0, 4.6, hip=True)

    # the baths (Δ8): two gables side by side and a lean-to
    house(s60, 60, -58.5, -41.5, -18.2, -10.8, 5.0, 7.2, e=.1)
    house(s60, 60, -58.5, -41.5, -10.8, -3.4, 5.0, 7.2, e=.1)
    box(s60, -61.3, -58.6, -17.5, -4.0, 0, 3.0)
    outline.append(s60.box(-61.3, -58.6, -17.5, -4.0))
    # the forge (Δ13) and the small house beside the watergas works
    house(s60, 60, -58.8, -44, -38, -28.2, 4.5, 7.0)
    house(s60, 60, -77.8, -71.8, -46.2, -38.2, 3.0, 4.8, hip=True)
    # the machine works (Δ12) with two roof lights and its lower front hall; sheds along Voutadon street
    house(s99, 99.3, -75.2, -35.6, -42.9, -22.2, 6.7, 10.3)
    house(s99, 99.3, -75.2, -55.5, -21.9, -13.0, 4.6, 7.0)
    for a, b in ((-71.5, -60.5), (-55.5, -41.5)):
        box(s99, a, b, -37.8, -33.2, 8.0, 10.4)
    house(s99, 99.3, -95.7, -78.9, -42.9, -36.0, 3.4, 5.0)
    house(s99, 99.3, -102.2, -96.0, -42.9, -36.6, 3.2, 4.4)
    box(s99, -31.3, -15.7, -42.9, -34.1, 0, 3.5)
    outline.append(s99.box(-31.3, -15.7, -42.9, -34.1))

    # the new watergas works (Δ16): the brick tower with its glazed stair, the hall, the low annexe and the two steel stacks
    house(s60, 60, -107.1, -100.0, -37.5, -24.2, 27.5, 29.0, e=.1)
    box(s60, -107.1, -98.5, -41.0, -37.5, 0, 25.5)
    house(s60, 60, -100.0, -85.1, -37.5, -24.2, 11.7, 13.3, e=.1)
    house(s60, 60, -114.3, -107.1, -37.1, -24.4, 7.0, 9.2, e=.1)
    p.append(h.part(s60.circle(-90.4, -38.2, .45, 8), 0, 30))
    p.append(h.part(s60.circle(-97.4, -30.3, .45, 8), 12, 30.5))
    outline.append(s60.box(-107.1, -98.5, -41.0, -37.5))
    # the old watergas house in front (Δ17)
    house(s60, 60, -89.9, -78.0, -19.7, -8.7, 7.2, 9.6)
    box(s60, -87.5, -80.5, -15.8, -12.6, 8.8, 10.4, .8, 'gabled', 150)
    box(s60, -95.5, -90.0, -23.1, -14.3, 0, 5.0)
    outline.append(s60.box(-95.5, -90.0, -23.1, -14.3))
    # gasholder 3 between two chimneys
    mark = ['.........##',
            '##.......##',
            '##.......##',
            '##.#####.##',
            '##.#.#.#.##',
            '##.#####.##',
            '##.#.#.#.##',
            '##.#####.##',
            '##.#####.##',
            '##.#####.##',
            '###########']
    return {'o': outline, 'p': p, 'v': 325, 'g': mark}
