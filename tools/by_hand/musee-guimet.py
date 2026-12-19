"""Musee Guimet (Musee national des Arts asiatiques), Paris (Jules Chatron, for Emile Guimet, 1889; central court roofed
over 1938; galleries rebuilt by Henri and Bruno Gaudin, 1996 to 2001).

The museum fills the wedge between the rue Boissiere (west) and the avenue d'Iena (east), with its round corner tower
on the place d'Iena. OpenStreetMap (way 79641993, from the cadastre) outlines the wedge well, with the curve of the
tower and the small projections of the pavilions, and the central court (way 1214372325), but stands all of it at one
height of 12.8 m, so it rose as a flat slab with no tower. Here the outline is kept and stands to 13 m, the height
given to the court roof (covered since 1938; its height is estimated); on it the wings to a cornice of 16.5 m under low
hipped tile roofs; the pavilions where the outline projects (the one beside the tower and the four-column portico on
the rue Boissiere carry pediments, as the photographs show); and the tower: the stone drum to its cornice, the ring of
columns round the upper storey, the entablature, the low slate dome and the finial.

Sources: two Wikimedia Commons photographs from the place d'Iena (Le musee Guimet November 20, 2011.jpg; Musee
Guimet en 2013 1.jpg), OpenStreetMap, Wikidata Q860994, guimet.fr (history). No heights are published: all are
estimated from the photographs, scaled by the drum's diameter taken from the mapped curve (16.2 m): drum cornice
17.5 m, colonnade entablature 24.3 m, dome 27.2 m, finial tip about 31.8 m; wing cornice 16.5 m, pediments 20 m.

`s`: along runs north, out runs east, both from the pin (x east, y north below are written as (out, along) pairs).
`w`: along runs up the rue Boissiere from the tower's west corner, north-west; out runs into the building (east).
`e`: along runs up the avenue d'Iena from the tower's east corner, north-north-east; out runs out to the street (east).
"""
import math


def draw(h):
    part = h.part
    s = h.site(0)

    def xy(pts):
        return s.ring([(y, x) for x, y in pts])

    # The mapped outline (OpenStreetMap way 79641993), [lon, lat].
    outline = [[
        [2.2933724, 48.8657247], [2.293349, 48.8657307], [2.2933003, 48.8656973], [2.293324, 48.8656724],
        [2.2931475, 48.8655915], [2.2931362, 48.8655837], [2.293072, 48.865553], [2.2930798, 48.865545],
        [2.2930598, 48.8655349], [2.293117, 48.8654799], [2.2931401, 48.8654903], [2.2932446, 48.8653925],
        [2.2932399, 48.86539], [2.293262, 48.8653679], [2.2932425, 48.8653585], [2.2932703, 48.8653308],
        [2.2932693, 48.8653292], [2.2932929, 48.8653074], [2.2932955, 48.8653077], [2.2933243, 48.865281],
        [2.2933454, 48.8652904], [2.2933685, 48.8652695], [2.2933736, 48.865272], [2.293478, 48.8651752],
        [2.2934559, 48.8651636], [2.2935147, 48.8651095], [2.2935558, 48.865128], [2.2935641, 48.8651278],
        [2.2935642, 48.86512], [2.2935654, 48.8651098], [2.2935687, 48.8650997], [2.2935734, 48.8650901],
        [2.2935678, 48.8650879], [2.2935736, 48.8650802], [2.2935793, 48.8650815], [2.2935814, 48.8650799],
        [2.2935903, 48.8650729], [2.2935989, 48.8650672], [2.2936111, 48.8650612], [2.2936231, 48.8650567],
        [2.2936356, 48.865053], [2.2936336, 48.8650484], [2.2936455, 48.8650466], [2.293648, 48.8650513],
        [2.2936594, 48.8650507], [2.2936595, 48.8650488], [2.2936808, 48.8650504], [2.293705, 48.8650522],
        [2.293705, 48.8650531], [2.2937194, 48.8650573], [2.2937236, 48.8650533], [2.2937334, 48.8650567],
        [2.2937323, 48.8650607], [2.2937426, 48.8650667], [2.2937569, 48.8650776], [2.2937605, 48.865081],
        [2.2937671, 48.8650891], [2.2937727, 48.8650978], [2.2937799, 48.8650975], [2.2937829, 48.865105],
        [2.2937767, 48.8651065], [2.2937772, 48.8651087], [2.2937775, 48.8651254], [2.2937774, 48.8651263],
        [2.2937753, 48.865135], [2.293772, 48.8651436], [2.2937782, 48.8651461], [2.2938239, 48.8651343],
        [2.2938603, 48.865198], [2.2938364, 48.8652049], [2.2939017, 48.8653195], [2.2939966, 48.8654859],
        [2.2940215, 48.8654802], [2.2940584, 48.8655432], [2.294034, 48.8655502], [2.294037, 48.8655555],
        [2.2933724, 48.8657247]]]
    # The whole wedge to the court roof.
    p = [[outline, 0, 13.0, 0, '', None, 0]]

    # The wings round the court, to the cornice, under low hipped roofs.
    wing = dict(base=13.0, top=19.0, roof=2.5, shape='hipped')
    for pts in (
            [(-5.5, -30.1), (-38.8, 17.2), (-20.6, 16.4), (1.8, -15.9)],                        # rue Boissiere
            [(-38.8, 17.2), (-33.2, 22.7), (-19.5, 32.5), (-17.6, 39.0), (-15.9, 38.4),
             (-7.0, 26.1), (-20.6, 16.4)],                                                     # north-west corner
            [(32.7, 19.5), (-15.9, 38.4), (-7.0, 26.1), (17.3, 16.6)],                         # rear, on the party wall
            [(17.1, -27.4), (19.8, -20.3), (34.3, 18.2), (32.7, 19.5), (17.3, 16.6), (5.2, -15.4)],  # avenue d'Iena
            [(-5.5, -30.1), (1.8, -15.9), (5.2, -15.4), (17.1, -27.4)]):                       # behind the tower
        p.append(part(xy(pts), wing['base'], wing['top'], wing['roof'], wing['shape']))

    # Pavilions on the rue Boissiere: beside the tower and the portico (pediments to the street), and the far one.
    w = h.site(325.3, *s.at(-30.1, -5.5)[::-1])
    p.append(part(w.box(-2.0, 7.5, -0.2, 14.0), 0, 20.0, 3.5, 'gabled'))
    p.append(part(w.box(23.6, 34.2, -0.8, 13.5), 0, 20.0, 3.5, 'gabled'))
    p.append(part(w.box(50.4, 57.8, -0.5, 13.5), 0, 19.0, 2.5, 'hipped'))
    # Pavilions on the avenue d'Iena: beside the tower and at the far end.
    e = h.site(20.6, *s.at(-27.4, 17.1)[::-1])
    p.append(part(e.box(-1.0, 7.6, -15.0, 0.0), 0, 19.0, 2.5, 'hipped'))
    p.append(part(e.box(41.2, 48.7, -15.0, 0.0), 0, 19.0, 2.5, 'hipped'))

    # The tower, centred on the mapped curve.
    ca, co = -28.8, 5.9
    p.append(part(s.circle(ca, co, 8.1), 0, 17.5))                 # stone drum to its cornice
    p.append(part(s.circle(ca, co, 8.3), 17.5, 18.6))              # the balustrade the columns stand on
    p.append(part(s.circle(ca, co, 6.4), 18.6, 23.2))              # the upper storey's wall, behind the columns
    for i in range(16):                                            # the ring of columns
        t = 2 * math.pi * (i + 0.5) / 16
        p.append(part(s.circle(ca + 7.5 * math.cos(t), co + 7.5 * math.sin(t), 0.45, 8), 18.6, 23.2))
    p.append(part(s.circle(ca, co, 8.2), 23.2, 24.3))              # entablature
    p.append(part(s.circle(ca, co, 7.2), 24.3, 27.2, 2.9, 'dome'))  # low slate dome
    p.append(part(s.circle(ca, co, 1.4, 16), 26.8, 28.6))          # base of the finial
    p.append(part(s.circle(ca, co, 0.9, 16), 28.6, 30.4, 0.8, 'dome'))
    p.append(part(s.circle(ca, co, 0.6, 12), 30.4, 31.8, 1.4, 'dome'))  # the pine cone

    # Its mark: the round tower with its colonnade and dome, between the two wings.
    mark = ['.....#.....',
            '....###....',
            '..#######..',
            '..#######..',
            '..#.#.#.#..',
            '..#######..',
            '#.#######.#',
            '###.###.###',
            '###.###.###',
            '###.#.#.###',
            '###########']
    # Seen from the place d'Iena, looking up the tower's axis into the wedge.
    return {'o': outline, 'p': p, 'v': 352, 'g': mark}
