"""Albertinum, Dresden (arsenal 1559 to 1563; rebuilt as a museum by Carl Adolf Canzler, 1884 to 1889; courtyard roofed
and spanned by the "Arche" depot, Staab Architekten, 2006 to 2010).

OpenStreetMap outlines the block well (way 23059208, "Albertinum") and splits it into four wings and the courtyard, at
23.8 to 27.8 m, with no pavilions. The outline is kept. The rest is from photographs on Wikimedia Commons: the two
views from the Frauenkirche dome ("20061126205DR Dresden Albertinum von der Frauenkirche.jpg", before the Arche, and
"Blick Frauenkirche Dresden 06.jpg", after it), the Salzgasse front ("Dresden, das Albertinum, Suedwestseite.jpg"),
the Brühl Terrace front ("19880512480NR ... Brühlsche Terrasse.jpg", "Dresden Germany Albertinum-01.jpg") and the
Georg-Treu-Platz front ("Albertinum Dresden Eingangsseite.jpg"). The plan is a slightly skewed parallelogram, about
110 by 57 m. Each wing carries a steep red hipped roof with a flat top. The courtyard is covered by the Arche's flat
grey roof, which stands just above the wing roofs. The tall pavilion with its sculpture group is in the middle of the
terrace front, a lower risalit with a bronze group in the middle of the Salzgasse front, and attics over the middles
of the two short fronts. Published: the Arche, 17 m high and 72 m long (German Wikipedia). Estimated from the
photographs (cars and storeys for scale) and OSM's part heights: cornice 20 m, wing roofs 26.5 m, Arche roof
28.5 m, terrace pavilion 26 m with its roof at 29.5 m, attics 23.5 to 24 m. `along` runs north-west down the
Salzgasse front, from Georg-Treu-Platz towards Tzschirnerplatz; `out` runs north-east, towards the Brühl Terrace and
the Elbe. The Salzgasse front is at out = -28.4, the terrace front at out = 28.
"""


def draw(h):
    s = h.site(316.9, 51.05207, 13.74429)
    part = h.part
    # The mapped outline of OpenStreetMap way 23059208, [lon, lat].
    ring = [
        (13.743574, 51.052177), (13.743674, 51.052256), (13.743665, 51.052262), (13.743674, 51.052269),
        (13.743680, 51.052266), (13.743709, 51.052290), (13.743703, 51.052293), (13.743712, 51.052301),
        (13.743722, 51.052296), (13.743772, 51.052337), (13.743757, 51.052344), (13.743851, 51.052423),
        (13.743867, 51.052416), (13.743918, 51.052458), (13.743908, 51.052462), (13.743917, 51.052470),
        (13.743923, 51.052467), (13.743953, 51.052492), (13.743947, 51.052495), (13.743955, 51.052501),
        (13.743966, 51.052496), (13.744067, 51.052584), (13.744116, 51.052550), (13.744123, 51.052554),
        (13.744168, 51.052523), (13.744176, 51.052528), (13.744180, 51.052525), (13.744185, 51.052527),
        (13.744241, 51.052488), (13.744234, 51.052479), (13.744514, 51.052289), (13.744560, 51.052316),
        (13.744566, 51.052312), (13.744570, 51.052315), (13.744620, 51.052281), (13.744625, 51.052284),
        (13.744667, 51.052257), (13.744703, 51.052231), (13.744698, 51.052229), (13.744749, 51.052194),
        (13.744702, 51.052162), (13.744986, 51.051970), (13.745000, 51.051975), (13.745055, 51.051937),
        (13.745057, 51.051933), (13.745049, 51.051927), (13.745093, 51.051897), (13.745088, 51.051894),
        (13.745126, 51.051866), (13.745077, 51.051829), (13.745072, 51.051832), (13.744921, 51.051712),
        (13.744936, 51.051703), (13.744834, 51.051624), (13.744818, 51.051632), (13.744659, 51.051515),
        (13.744666, 51.051511), (13.744616, 51.051475), (13.744194, 51.051761), (13.744179, 51.051753),
        (13.744050, 51.051835), (13.744055, 51.051838), (13.744003, 51.051872), (13.744015, 51.051881)]
    outline = [[list(q) for q in ring] + [list(ring[0])]]
    p = []

    # The two short fronts are not square to the long ones: the plan is a parallelogram.
    def se(o):
        return -60.3 + 0.13 * o

    def nw(o):
        return 47.7 + 0.17 * o

    def quad(a0, a1, o0, o1):
        """A ring between two outs, its ends given as functions of out (or as fixed alongs)."""
        f0 = a0 if callable(a0) else (lambda o: a0)
        f1 = a1 if callable(a1) else (lambda o: a1)
        return s.ring([(f0(o0), o0), (f1(o0), o0), (f1(o1), o1), (f0(o1), o1)])

    # The block to the main cornice, on the mapped outline.
    p.append([outline, 0, 20.0, 0, '', None, 0])
    # The four wings' red roofs: steep hips, truncated by the courtyard roof on their inner side.
    p.append(part(quad(se, nw, -28.4, -10.0), 20.0, 26.5, 6.5, 'hipped'))
    p.append(part(quad(se, nw, 10.0, 28.0), 20.0, 26.5, 6.5, 'hipped'))
    p.append(part(quad(se, lambda o: se(o) + 16, -12.0, 12.0), 20.0, 26.5, 6.5, 'hipped'))
    p.append(part(quad(lambda o: nw(o) - 16, nw, -12.0, 12.0), 20.0, 26.5, 6.5, 'hipped'))
    # The courtyard: the Arche's flat roof over the old court, just above the wing roofs.
    p.append(part(quad(-47.0, 38.0, -17.0, 17.0), 0, 28.5))
    # The terrace front: the projecting middle pavilion, a storey taller, under its own hipped roof, with the group on top.
    p.append(part(s.box(-12.0, 7.0, 26.0, 33.0), 0, 26.0))
    p.append(part(s.box(-14.0, 9.0, 16.0, 33.0), 20.0, 29.5, 3.5, 'hipped'))
    p.append(part(s.box(-4.0, -0.8, 30.0, 33.0), 26.0, 31.0))
    # The Salzgasse front: the middle risalit with its attic and the bronze group.
    p.append(part(s.box(-20.5, -2.3, -30.0, -28.4), 0, 20.0))
    p.append(part(s.box(-20.5, -2.3, -30.0, -24.0), 20.0, 23.5))
    p.append(part(s.box(-13.0, -9.5, -30.0, -27.0), 23.5, 28.5))
    # The middles of the two short fronts: the Georg-Treu-Platz entrance and the Tzschirnerplatz side, each under an attic.
    p.append(part(quad(lambda o: se(o) - 1.5, lambda o: se(o) + 7, -6.0, 5.0), 0, 24.0))
    p.append(part(quad(lambda o: nw(o) - 7, lambda o: nw(o) + 1.3, -6.0, 15.8), 0, 24.0))
    # Its mark: the terrace front, the red roof and the tall middle pavilion with its sculpture.
    mark = ['.....#.....',
            '....###....',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.###.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the Brühl Terrace: the camera looks south-west at the terrace front.
    return {'o': outline, 'p': p, 'v': 225, 'g': mark}
