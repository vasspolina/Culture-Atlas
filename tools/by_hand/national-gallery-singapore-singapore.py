"""National Gallery Singapore, 1 St Andrew's Road (the former Supreme Court, Frank Dorrington Ward, opened 1939, and
the former City Hall, A. Gordon and F. D. Meadows, 1926 to 1929; joined into one museum by studioMilou Singapore with
CPG Consultants, opened November 2015).

Two neoclassical national monuments side by side, facing the Padang across St Andrew's Road: City Hall to the
north-east, a block of about 130 by 63 m with its front of 18 three-storey Corinthian columns, and the Supreme Court
to the south-west, with a pedimented portico, red-tiled hipped roofs either side and a green copper dome on a
colonnaded drum. studioMilou's metal and glass canopy, held up on tree-like columns, covers the gap between them, the
Supreme Court's old court and the south-west end of City Hall at about roof level; City Hall's own court is a
roof garden sunk a little below its wing roofs. Sources: OpenStreetMap's outlines of both buildings (ways 46595597
and 170960936) and its parts for the Supreme Court (front block, portico, wings, dome base, drum, dome and lantern,
ways 334127038 to 334127048), which match Esri satellite imagery to within a few metres; the aerial view from UOB
Plaza and the night views of both fronts on Wikimedia Commons ("Singapore Old Supreme Court viewed from UOB
Plaza.jpg", "National Gallery Singapore Supreme Court Wing.jpg", "National Gallery Singapore City Hall Wing.jpg").
Published (Wikipedia): architects, dates, the 18 columns. No heights are published that I found: City Hall at 25 m
is OpenStreetMap's figure and fits its front (raised ground storey, columns, entablature and attic); the Supreme
Court's cornice at 21 m, its hipped roofs to 27 m, the canopy at 26 m, the roof-garden court at 21 m, and the drum
(to 30.5 m), dome (to 40 m) and lantern (to 43.5 m) are estimated from the photographs, scaled against the drum's
mapped width of about 19.5 m (OpenStreetMap puts the lantern's top at 42 m). Plan positions of the inner wings and
the canopy's edges are measured from the satellite image.

`along` runs north-north-east (bearing 29.4), with St Andrew's Road, from the pin, which stands at the south-west end
of City Hall, under the canopy; `out` runs east-south-east towards the Padang, so both fronts are at out = 33.3 and
the North Bridge Road side at out = -30. City Hall spans along -18.3 to 112.2, the Supreme Court -100 to -18.3.
"""

# OpenStreetMap's outlines: City Hall, then the former Supreme Court.
CITY_HALL = [[103.8517344, 1.2912654], [103.8521069, 1.2910546], [103.8522286, 1.2909857], [103.8521522, 1.2908507],
             [103.8521369, 1.2908593], [103.8517723, 1.2902153], [103.8517868, 1.2902071], [103.8516918, 1.2900394],
             [103.8516503, 1.2899661], [103.8514803, 1.2900623], [103.8512518, 1.2901916], [103.8511567, 1.2902454]]
SUPREME = [[103.8514582, 1.2900254], [103.8514803, 1.2900623], [103.8516503, 1.2899661], [103.8515842, 1.2898473],
           [103.8515426, 1.2897763], [103.8515641, 1.2897641], [103.8515545, 1.2897471], [103.8515691, 1.2897389],
           [103.8515638, 1.2897296], [103.8514518, 1.2895297], [103.8514474, 1.2895222], [103.851435, 1.2895292],
           [103.8514252, 1.2895119], [103.8514018, 1.289525], [103.851365, 1.2894562], [103.8512899, 1.2893252],
           [103.8511191, 1.2894209], [103.8511115, 1.2894083], [103.8509043, 1.2895778], [103.8508169, 1.2896492],
           [103.8511567, 1.2902454], [103.8512518, 1.2901916], [103.8512325, 1.2901544]]

CITY = 25.0        # City Hall's wing roofs
COURT = 21.0       # City Hall's roof-garden court
CORNICE = 21.0     # the Supreme Court's cornice and wing roofs
CANOPY = 26.0      # studioMilou's canopy
DOME = (-58.5, 22.3)


def draw(h):
    part = h.part
    s = h.site(29.4)
    p = []
    # City Hall: the court deck over the whole block, then the wings round it.
    p.append(part(CITY_HALL + [CITY_HALL[0]], 0, COURT))
    p.append(part(s.box(-18.3, 112.2, -29.8, -16.0), 0, CITY))      # North Bridge Road wing
    p.append(part(s.box(-18.3, 112.2, 18.0, 33.3), 0, CITY))        # the colonnade front on the Padang
    p.append(part(s.box(97.0, 112.2, -16.0, 18.0), 0, CITY))        # Coleman Street end
    # The canopy over City Hall's south-west end, the gap and the Supreme Court's court.
    p.append(part(s.box(-18.3, 0.0, -16.0, 18.0), 0, CANOPY))
    p.append(part(s.ring([(-88.9, -17.6), (-18.3, -17.6), (-18.3, 11.4), (-94.3, 11.4)]), 0, CANOPY))
    # The Supreme Court: the rear wing, raised to City Hall's roof line under the canopy's long strip; the High Street
    # wing; the front block with its two hipped roofs and the pedimented middle.
    p.append(part(s.ring([(-94.6, -30.3), (-18.2, -29.9), (-18.2, -17.6), (-96.7, -17.9)]), 0, CITY))
    p.append(part(s.ring([(-96.7, -17.9), (-88.9, -17.9), (-94.3, 11.5), (-101.9, 11.5)]), 0, CORNICE))
    p.append(part(s.box(-100.2, -71.5, 11.4, 33.3), 0, CORNICE + 6, 6, 'hipped'))
    p.append(part(s.box(-46.0, -18.3, 11.4, 33.3), 0, CORNICE + 6, 6, 'hipped'))
    p.append(part(s.box(-71.5, -46.0, 11.4, 37.8), 0, CORNICE + 5, 5, 'gabled'))
    # The drum, its attic, the dome and the lantern.
    a, o = DOME
    p.append(part(s.circle(a, o, 9.75), CORNICE, 30.5))
    p.append(part(s.circle(a, o, 9.1), 30.5, 32.0))
    p.append(part(s.circle(a, o, 8.6), 32.0, 40.0, 8.0, 'dome'))
    p.append(part(s.circle(a, o, 1.6, 16), 40.0, 43.5, 1.5, 'dome'))
    # Its mark: the Supreme Court's dome over the long colonnade.
    mark = ['..#........',
            '.###.......',
            '#####......',
            '#.#.#......',
            '#####......',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [CITY_HALL + [CITY_HALL[0]], SUPREME + [SUPREME[0]]], 'p': p, 'v': 300, 'g': mark}
