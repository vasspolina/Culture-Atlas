"""Instituto Tomie Ohtake, Rua Coropé 88 (and Avenida Brigadeiro Faria Lima 201), Pinheiros, São Paulo: the cultural
centre at the base of the Ohtake Cultural complex. Ruy Ohtake, begun 2000; the institute opened in November 2001 and the
complex was finished in 2004.

The institute has no building of its own. Its galleries, studios and seminar room lie in the base of one complex
with an office tower above them, a theatre, a convention centre and a large entrance hall that joins them. The
complex is drawn whole, as the gallery under Mondrian I is in contemporary-art-gallery-cag.py. It has four parts: the
office tower, Torre Faria Lima 201, two offset slabs striped in pink and dark glass with a cantilevered red wedge
at the top of its north-west end; the podium round the tower's north-west half, clad in blue panels with waved red,
pink and blue bands; the windowless stone-clad block along Avenida Pedroso de Morais; and the waved concrete canopy
over the entrance on Rua Coropé. Edifício Pedroso de Moraes, the older office block west of the tower, and the church
south of the canopy are left out. Sources call the first a separate building next door, and the church is a
different space. No other hand drawing covers the complex.

Sources: Portuguese Wikipedia (architect, opening, 7,500 m²); SkyscraperPage building 58943 (32 floors, roof 367 ft,
completed 2004, parts and areas); OpenStreetMap ways 202976538, 450165466, 450171906 and 450158215, outlines and
heights from the São Paulo city survey (source=pmsp). Photographs from Wikimedia Commons: "Tomie Ohtake Institute
building.jpg" (the stone block and the tower from Pedroso de Morais), "O Ohtake cultural - panoramio.jpg" (the
tower, the wedge and the stone block from below), "Instituto Tomie Ohtake 2010.jpg" (the waved bands), "Instituto Tomie
Ohtake, Ruy Ohtake (5877894133).jpg" (the blue podium below the tower), "Instituto Tomie Ohtake - FCL 01.jpg" (the
entrance canopy), and "Instituto Tomie Ohtake anos 2000.png" and "Instituto Tomie Ohtake.jpg" (aerial views of the
tower, two striped slabs on either side of a glass middle).
Published or surveyed heights: the tower 110.2 m (survey; SkyscraperPage gives 367 ft, 111.9 m), the podium 27.7 m and
the stone block 26.4 m (survey). Estimated from the photographs: the canopy 8 m (the survey's 3 m is its lowest
point), and the wedge, about 10 m deep and 10 m out from the tower's north-west end, between 94 and 106 m.

The outlines are the mapped rings, kept as they are. The frame for the wedge is h.site(315) at -23.5610, -46.6944:
`along` runs north-west up the tower's length, `out` runs north-east towards Pedroso de Morais. The tower covers along
-22 to 36 and out -18 to 6. The pin stands on the canopy and the entrance hall, at the tower's south-east foot.
"""

# the office tower, Torre Faria Lima 201: OpenStreetMap way 202976538
TOWER = [
    [-46.6944496, -23.5609181], [-46.6942465, -23.5610667], [-46.6942441, -23.5610693], [-46.6942397, -23.5610748],
    [-46.6942368, -23.5610804], [-46.6942362, -23.5610839], [-46.6942349, -23.5610897], [-46.6942342, -23.5610964],
    [-46.6942345, -23.5611032], [-46.6942356, -23.5611099], [-46.6942375, -23.5611164], [-46.6942404, -23.5611227],
    [-46.694244, -23.5611286], [-46.6942463, -23.5611352], [-46.6942512, -23.5611381], [-46.6942523, -23.5611393],
    [-46.6942557, -23.5611434], [-46.6942607, -23.5611484], [-46.6942662, -23.5611529], [-46.6942722, -23.5611569],
    [-46.6942785, -23.5611604], [-46.6942851, -23.5611633], [-46.6942881, -23.5611642], [-46.6942952, -23.5611656],
    [-46.6943025, -23.5611663], [-46.6943099, -23.5611662], [-46.6943171, -23.5611654], [-46.6943672, -23.5612253],
    [-46.6945325, -23.5611072], [-46.6945138, -23.5610844], [-46.6945002, -23.5610679], [-46.694518, -23.56106],
    [-46.6945244, -23.5610567], [-46.6945306, -23.5610531], [-46.6945364, -23.561049], [-46.694542, -23.5610446],
    [-46.6945472, -23.5610398], [-46.6945521, -23.5610348], [-46.6945566, -23.5610294], [-46.6945607, -23.5610238],
    [-46.6945643, -23.5610179], [-46.6945676, -23.5610118], [-46.6945704, -23.5610054], [-46.6945727, -23.5609991],
    [-46.6945745, -23.5609926], [-46.6945758, -23.5609859], [-46.6945765, -23.5609811], [-46.694701, -23.5608898],
    [-46.6947058, -23.5608848], [-46.6947097, -23.560879], [-46.6947124, -23.5608727], [-46.6947139, -23.5608661],
    [-46.6947141, -23.5608593], [-46.694713, -23.5608527], [-46.6947093, -23.5608417], [-46.6947065, -23.5608355],
    [-46.6947032, -23.5608294], [-46.6946993, -23.5608237], [-46.6946949, -23.5608183], [-46.69469, -23.5608132],
    [-46.6946847, -23.5608085], [-46.694679, -23.5608043], [-46.6946729, -23.5608005], [-46.6946665, -23.5607972],
    [-46.6946598, -23.5607944], [-46.6946529, -23.5607921], [-46.6946477, -23.5607908], [-46.6946398, -23.5607898],
    [-46.6946324, -23.5607902], [-46.6946253, -23.5607919], [-46.6946187, -23.5607947], [-46.6946127, -23.5607987],
    [-46.6944496, -23.5609181],
]

# the podium with the waved bands, round the tower's north-west half: OpenStreetMap way 450165466
WAVE = [
    [-46.6947441, -23.5606548], [-46.6944138, -23.5608923], [-46.6942587, -23.5610144], [-46.6942488, -23.5610288],
    [-46.6942442, -23.5610483], [-46.6942435, -23.5610607], [-46.6942397, -23.5610748], [-46.6942441, -23.5610693],
    [-46.6942465, -23.5610667], [-46.6944496, -23.5609181], [-46.6946127, -23.5607987], [-46.6946187, -23.5607947],
    [-46.6946253, -23.5607919], [-46.6946324, -23.5607902], [-46.6946398, -23.5607898], [-46.6946477, -23.5607908],
    [-46.6946529, -23.5607921], [-46.6946598, -23.5607944], [-46.6946665, -23.5607972], [-46.6946729, -23.5608005],
    [-46.694679, -23.5608043], [-46.6946847, -23.5608085], [-46.69469, -23.5608132], [-46.6946949, -23.5608183],
    [-46.6946993, -23.5608237], [-46.6947032, -23.5608294], [-46.6947065, -23.5608355], [-46.6947093, -23.5608417],
    [-46.694713, -23.5608527], [-46.6947141, -23.5608593], [-46.6947139, -23.5608661], [-46.6947124, -23.5608727],
    [-46.6947097, -23.560879], [-46.6947058, -23.5608848], [-46.694701, -23.5608898], [-46.6945765, -23.5609811],
    [-46.6945758, -23.5609859], [-46.6945745, -23.5609926], [-46.6945727, -23.5609991], [-46.6945704, -23.5610054],
    [-46.6945676, -23.5610118], [-46.6945643, -23.5610179], [-46.6945607, -23.5610238], [-46.6945566, -23.5610294],
    [-46.6945521, -23.5610348], [-46.6945472, -23.5610398], [-46.694542, -23.5610446], [-46.6945364, -23.561049],
    [-46.6945306, -23.5610531], [-46.6945244, -23.5610567], [-46.694518, -23.56106], [-46.6945002, -23.5610679],
    [-46.6945138, -23.5610844], [-46.6945966, -23.5610242], [-46.6948482, -23.5608412], [-46.6948801, -23.5608179],
    [-46.6948618, -23.5607927], [-46.6947556, -23.5606466], [-46.6947441, -23.5606548],
]

# the stone-clad block on Avenida Pedroso de Morais: OpenStreetMap way 450171906
BOX = [
    [-46.6946148, -23.560449], [-46.6947147, -23.560607], [-46.6945794, -23.5607043], [-46.694572, -23.5607363],
    [-46.6945526, -23.5607645], [-46.6945332, -23.5607799], [-46.6945023, -23.5607953], [-46.6945151, -23.5608121],
    [-46.6943347, -23.5609391], [-46.694283, -23.5608985], [-46.6942361, -23.5608641], [-46.6942077, -23.5608874],
    [-46.6940119, -23.5610219], [-46.6939394, -23.5609383], [-46.6942451, -23.5607169], [-46.6946148, -23.560449],
]

# the waved concrete canopy over the entrance on Rua Coropé: OpenStreetMap way 450158215
CANOPY = [
    [-46.694028, -23.5611392], [-46.6943302, -23.5612517], [-46.6943672, -23.5612253], [-46.6943171, -23.5611654],
    [-46.6943099, -23.5611662], [-46.6943025, -23.5611663], [-46.6942952, -23.5611656], [-46.6942881, -23.5611642],
    [-46.6942851, -23.5611633], [-46.6942785, -23.5611604], [-46.6942722, -23.5611569], [-46.6942662, -23.5611529],
    [-46.6942607, -23.5611484], [-46.6942557, -23.5611434], [-46.6942523, -23.5611393], [-46.6942315, -23.5611329],
    [-46.6940919, -23.561097], [-46.694028, -23.5611392],
]


def draw(h):
    s = h.site(315, -23.5610, -46.6944)
    part = h.part
    p = []
    p.append(part(TOWER, 0, 110.2))
    p.append(part(WAVE, 0, 27.7))
    p.append(part(BOX, 0, 26.4))
    p.append(part(CANOPY, 0, 8))
    # The red wedge at the top of the north-west end, widening upward.
    p.append(part(s.ring([(33, -12), (39, -12), (39, 0), (33, 0)]), 94, 100))
    p.append(part(s.ring([(33, -13), (45, -13), (45, 1), (33, 1)]), 100, 106))
    return {
        'o': [TOWER, WAVE, BOX, CANOPY],
        'p': p,
        'v': 225,
        'g': [
            '...###.....',
            '...######..',
            '...####....',
            '...####....',
            '...####....',
            '...####....',
            '...####....',
            '.#########.',
            '.#########.',
            '.#########.',
            '###########',
        ],
    }
