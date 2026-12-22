"""Oceania Centre for Arts, Culture and Pacific Studies, University of the South Pacific, Laucala campus, Suva.
Founded in 1997 by Epeli Hau'ofa as the Oceania Centre for Arts and Culture. Pacific Studies joined it in 2008. The
centre has its own small compound at the south-west of the campus, on Moana Drive. Its main building is
OpenStreetMap way 457089475, named "Oeania Centre" (sic) and tagged with the centre's USP web page. South of it are
studio huts that OpenStreetMap names "Oceania Center" and "Oceania Center 2" (ways 457090572 and 457090640).

The record's pin (-18.149, 178.447) is in the engineering and sports area about 420 m to the north-east. The main
building stands at about -18.1515, 178.4439.

Sources: OpenStreetMap ways and tags; the Esri World Imagery and Bing aerial views, which show the hall as a block of
about 30.5 by 21 m under two parallel roofs with ridges running north-south, with a lower annex to the east under a
long roof set on the diagonal; and Matthias Suessen's photograph on Wikimedia Commons (OceaniaCentre_MatthiasSuessen-
8204). That photograph shows the building with the centre's name painted on it: one storey, pale walls, a grey
corrugated roof with gable ends trimmed green, and a lean-to veranda on green posts across the front and round the
left end. Nothing is published in metres. The plan comes from the OpenStreetMap outline, checked against the aerial
views. The heights are estimates for a one-storey tropical building, scaled from the photograph: walls 3.6 m, ridges
7.0 m, veranda eaves 2.6 m, the annex 3.6 m with its diagonal roof at 5.5 m, the huts 5.0 m. Not drawn: the open-air
stage under an arched roof seen behind the shark sculpture in another of Suessen's photographs (not located in the
aerial views); "Oceania Center 3" (way 457090722) and way 457090844, which OpenStreetMap also names after the centre
but which stand under trees in the Esri view.

Frame: `along` runs east (bearing 90) with the hall's south front; `out` runs south. The origin is the hall's
south-west corner (OpenStreetMap node at -18.151581, 178.443734).
"""

ORIGIN = (-18.151581, 178.443734)
BEARING = 90

# OpenStreetMap way 457089475 in the frame (the hall and its east annex), with the veranda added on the south and west.
OUTLINE = [(-2.5, 2.5), (30.3, 2.5), (30.4, 7.2), (39.8, 7.1), (46.4, 4.9), (45.3, 2.2), (52.9, -0.7), (48.9, -5.0),
           (52.8, -7.1), (39.4, -24.1), (12.8, -23.8), (12.9, -21.0), (-2.5, -21.0)]
ANNEX = [(30.4, -0.4), (30.4, 7.2), (39.8, 7.1), (46.4, 4.9), (45.3, 2.2), (52.9, -0.7), (48.9, -5.0), (52.8, -7.1),
         (39.4, -24.1), (12.8, -23.8), (12.9, -21.0), (30.4, -21.0)]
HUT1 = [(-4.1, 36.9), (3.7, 52.2), (13.9, 47.0), (6.1, 31.7)]
HUT2 = [(20.1, 42.2), (30.5, 37.2), (38.3, 53.3), (27.9, 58.4)]


def draw(h):
    s = h.site(BEARING, *ORIGIN)
    part = h.part
    p = []

    # The hall: two parallel gabled roofs, ridges north-south, gable ends to the south front.
    p.append(part(s.box(0.0, 16.0, -21.0, 0.0), 0, 7.0, 3.4, 'gabled'))
    p.append(part(s.box(16.0, 30.4, -21.0, 0.0), 0, 7.0, 3.4, 'gabled'))
    # The veranda: lean-to roofs on green posts across the south front and round the west end.
    p.append([[s.box(-2.5, 30.4, 0.0, 2.5)], 2.6, 3.3, 0.7, 'skillion', 180, 0])
    p.append([[s.box(-2.5, 0.0, -21.0, 0.0)], 2.6, 3.3, 0.7, 'skillion', 270, 0])
    for a in (-2.3, 3.0, 8.5, 14.0, 19.5, 25.0, 30.2):
        p.append(part(s.box(a - 0.1, a + 0.1, 2.2, 2.4), 0, 2.6))
    for o in (-20.8, -14.0, -7.0):
        p.append(part(s.box(-2.4, -2.2, o - 0.1, o + 0.1), 0, 2.6))

    # The east annex: low rooms, and a long gabled range along its north-east side, set on the diagonal.
    p.append(part(s.ring(ANNEX), 0, 3.6))
    p.append(part(s.ring([(39.4, -24.1), (52.8, -7.1), (46.5, -2.1), (33.1, -19.1)]), 0, 5.5, 1.9, 'gabled'))

    # Two studio huts to the south, gabled along their length.
    p.append(part(s.ring(HUT1), 0, 5.0, 1.8, 'gabled'))
    p.append(part(s.ring(HUT2), 0, 5.0, 1.8, 'gabled'))

    # Its mark: the front as photographed, the gable over the long roof, the veranda on posts beneath.
    mark = ['.....#.....',
            '....###....',
            '.#.#####...',
            '###########',
            '###########',
            '#..#..#..#.',
            '#..#..#..#.',
            '###########']
    # Looking north-north-east at the south front, as the photograph does.
    return {'o': [s.ring(OUTLINE), s.ring(HUT1), s.ring(HUT2)], 'p': p, 'v': 20, 'g': mark}
