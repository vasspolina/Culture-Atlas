"""Museu Nacional d'Art de Catalunya, in the Palau Nacional, Montjuic, Barcelona (Eugenio P. Cendoya and Enric Cata under
Pere Domenech i Roura, 1926 to 1929, for the 1929 International Exposition; museum works by Gae Aulenti and others).

OpenStreetMap outlines the palace well (the outline is kept here as it maps it, with the two light courts beside the
dome) but stands it all at 8 m, with a 17 m central dome and no towers. Here it stands from the outline, the aerial view
(Esri World Imagery) and photographs on Wikimedia Commons: from the Cascades below the front ("Placa del Marques de
Foronda - View SSE on Les Cascades de Montjuic & Palau Nacional 1929"), from the castle behind ("093 El Palau Nacional
des del Castell de Montjuic"), and from the east end of the front terrace. Published: the Gran Salo (Sala Oval) under
the elliptical vault, 46 by 74 m inside and 30 m high (Catalan Wikipedia); four towers at the corners of that hall,
after those of Santiago de Compostela; the main dome after St Peter's, with a smaller dome on each side. No height
of the dome, towers or cornice is published that I found; all heights are estimates measured off the castle view
(scaled by the towers' 88 m spacing) and the front view: the ranges to the cornice about 20 m, the dome's drum 22 m
across to 38 m, its cupola to 49 m and the lantern's tip to 60 m; the towers to about 50 m; the side domes to 36 m;
the oval vault to 31 m with its lantern to 34 m. Positions of the domes, towers and the vault are the mapped ones,
which fit the aerial view. `along` runs along the main front, east-north-east (bearing 62); `out` runs back from it,
south-south-east, up the hill; the main dome stands at the pin, the front at out = -31, the back at out = 115.
"""
import math

OUTLINE = [[[2.152458,41.368518],[2.152611,41.368578],[2.152647,41.368527],[2.153102,41.368703],[2.153056,41.368771],[2.153172,41.368814],[2.153188,41.368786],[2.153222,41.368799],[2.153423,41.368877],[2.153406,41.368902],[2.153518,41.368945],[2.153561,41.36888],[2.154027,41.369057],[2.153989,41.369109],[2.15414,41.369166],[2.154165,41.369128],[2.154155,41.369124],[2.154241,41.368994],[2.154309,41.369019],[2.154407,41.368872],[2.154342,41.368848],[2.154444,41.368694],[2.154456,41.368699],[2.154467,41.368683],[2.154309,41.368625],[2.1543,41.36864],[2.15431,41.368645],[2.154284,41.368687],[2.154104,41.368617],[2.154219,41.368446],[2.154258,41.368463],[2.15435,41.368335],[2.154303,41.368318],[2.154415,41.368162],[2.15443,41.368168],[2.154498,41.368071],[2.154367,41.368018],[2.15436,41.368028],[2.154112,41.367937],[2.154179,41.367845],[2.154198,41.367852],[2.154261,41.367754],[2.154259,41.367746],[2.154145,41.367702],[2.154132,41.367707],[2.154028,41.367667],[2.154024,41.367656],[2.153904,41.367612],[2.153894,41.367614],[2.153829,41.36771],[2.153846,41.367717],[2.153795,41.367794],[2.153437,41.367652],[2.153263,41.36791],[2.153218,41.367893],[2.153189,41.367935],[2.153198,41.367938],[2.153157,41.367999],[2.153148,41.367996],[2.153122,41.368036],[2.153167,41.368051],[2.153062,41.36821],[2.152899,41.368147],[2.152903,41.368141],[2.152907,41.368142],[2.152934,41.368097],[2.15278,41.368039],[2.15275,41.368081],[2.152756,41.368083],[2.152675,41.368203],[2.152617,41.36818],[2.152543,41.368297],[2.152539,41.368296],[2.152514,41.368333],[2.152575,41.368357],[2.152492,41.368478],[2.152486,41.368476],[2.152458,41.368518]],[[2.153528,41.368748],[2.153669,41.368541],[2.153751,41.368571],[2.153613,41.368781],[2.153528,41.368748]],[[2.153184,41.368615],[2.153322,41.368406],[2.153404,41.368437],[2.153266,41.368646],[2.153184,41.368615]]]


def draw(h):
    s = h.site(62)
    part = h.part
    p = []

    def oval(a, o, ra, ro, k=2.6, n=48):
        """A rounded oval (a superellipse): k = 2 is an ellipse, larger is squarer."""
        pts = []
        for i in range(n):
            t = 2 * math.pi * i / n
            c, sn = math.cos(t), math.sin(t)
            pts.append((a + ra * math.copysign(abs(c) ** (2 / k), c), o + ro * math.copysign(abs(sn) ** (2 / k), sn)))
        return s.ring(pts)

    # The palace on its outline, to the cornice.
    p.append([OUTLINE, 0, 20.0, 0, '', None, 0])
    # The front: the entrance block, a little higher, with its pediment.
    p.append(part(s.box(-21, 22, -33, -10), 0, 24.0))
    p.append(part(s.box(-9, 9, -33, -18), 24.0, 28.0, 4.0, 'gabled'))
    # The pavilions at the two ends of the front, each with a pediment to the front and a small dome on a drum.
    for a0, a1, ad in ((64, 80, 72.0), (-79, -64, -72.0)):
        p.append(part(s.box(a0, a1, -29, 30), 0, 23.0))
        p.append(part(s.box(a0, a1, -29, -11), 23.0, 27.0, 4.0, 'gabled'))
        p.append(part(s.circle(ad, 0.5, 6.0, 24), 23.0, 28.0))
        p.append(part(s.circle(ad, 0.5, 6.0, 24), 28.0, 33.5, 5.0, 'dome'))
        p.append(part(s.circle(ad, 0.5, 1.2, 12), 33.5, 36.0, 2.0, 'cone'))
    # The main dome at the head of the front: a tall drum, the cupola and its lantern.
    p.append(part(s.box(-12, 13, -12, 13), 20.0, 24.0))
    p.append(part(s.circle(0.5, 0, 11.0), 24.0, 38.0))
    p.append(part(s.circle(0.5, 0, 11.0), 38.0, 49.0, 10.5, 'dome'))
    p.append(part(s.circle(0.5, 0, 2.6, 16), 48.5, 55.0, 1.5, 'dome'))
    p.append(part(s.circle(0.5, 0, 1.0, 12), 55.0, 60.0, 5.0, 'cone'))
    # A small cupola over the vestibule in front of it, and one over the back range.
    p.append(part(s.circle(1.0, -22, 3.0, 16), 24.0, 27.0, 2.5, 'dome'))
    p.append(part(s.circle(-1.0, 88, 5.5, 20), 20.0, 23.0))
    p.append(part(s.circle(-1.0, 88, 5.5, 20), 23.0, 27.0, 4.0, 'dome'))
    # The Gran Salo behind the dome: windowed walls under a low elliptical vault, with a long lantern on its crown.
    p.append(part(oval(-1, 50, 44, 30), 0, 21.0))
    p.append(part(oval(-1, 50, 44, 30), 21.0, 31.0, 10.0, 'dome'))
    p.append(part(oval(-0.5, 50, 22, 8, 2.4, 32), 29.5, 34.0, 2.0, 'round'))
    # The four towers at the hall's corners: a square shaft, two stepped belfry stages and a spire.
    for a0, a1, o0, o1 in ((37, 50, 11, 24), (-50, -37, 10, 23), (-51, -39, 80, 92), (36, 49, 80, 93)):
        p.append(part(s.box(a0, a1, o0, o1), 0, 30.0))
        p.append(part(s.box(a0 + 1.5, a1 - 1.5, o0 + 1.5, o1 - 1.5), 30.0, 38.0))
        p.append(part(s.box(a0 + 3.2, a1 - 3.2, o0 + 3.2, o1 - 3.2), 38.0, 43.5))
        p.append(part(s.circle((a0 + a1) / 2, (o0 + o1) / 2, 2.6, 12), 43.5, 50.0, 6.5, 'cone'))
    # Its mark: the front with the dome on its drum, the two towers either side and the small end domes.
    mark = ['.....#.....',
            '..#.###.#..',
            '..#.###.#..',
            '..#######..',
            '#.#######.#',
            '###########',
            '#.#.###.#.#',
            '###########']
    # Seen from the Placa d'Espanya side, looking up the cascades to the front (it faces north-north-west).
    return {'o': OUTLINE, 'p': p, 'v': 152, 'g': mark}
