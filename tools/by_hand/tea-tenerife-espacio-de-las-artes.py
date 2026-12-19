"""TEA Tenerife Espacio de las Artes, Avenida de San Sebastián 10, Santa Cruz de Tenerife (Herzog & de Meuron with
Virgilio Gutiérrez Herreros; project 1999 onwards, opened October 2008).

One long block of grey concrete between the Barranco de Santos (north) and the Avenida de San Sebastián (south). A
public path cuts through it on the diagonal, from the roundabout at the top of the Puente Serrador (west) down to the
street along the barranco (north-east). It opens to the sky in a long wedge between the library and the low block
with the TEA lettering, then runs on under a lower roof as a semi-covered triangular plaza and comes out under a
cantilevered canopy beside the library's east end. North of the path is the library (Biblioteca Municipal Central),
its long wall to the barranco pierced by small irregular windows. South and east of it is the museum, with skylit
galleries and a long planted courtyard between the museum and the office wing on the avenue.

Sources: OpenStreetMap way 71315389 "Tenerife Espacio de las Artes" (traced from GRAFCAN's 2009 orthophoto), which
leaves out the open wedge of the path and the planted courtyard, and matches the Esri World Imagery aerial to a few
metres; the parts are laid out on it, and the aerial shows the roof folds, the skylights and where the roofs step.
Photographs seen: Wikimedia Commons "TEA 01" (the barranco front from across the riverbed), "Tenerife Espacio de las
Artes, Fassade" (the same wall from the Puente Serrador), "TEA vista del Barranco" (the canopy where the path comes
out), "TEA.Tenerife" and "TEA 06" (the west entrance and the TEA wall), "TEA 02", "TEA 05", "TEA 12", "TEA 13" (the
path and the plaza), "TEA 04" (the museum's north wall over the ramp), "TEA 08", "TEA 09" (the planted courtyard) and
"TEA 14" (the avenue wall). Published (Herzog & de Meuron): 160 m long, 65 m wide, 18 m high, four levels, footprint
7,753 m². Estimated: every height of a part. The ground falls about 4 to 5 m from the avenue to the barranco street;
each part is drawn at the height it shows from the ground beside its main face: the library 14.5 m over the barranco
street, the museum 16 m with roof boxes to about 18 m, the avenue wing 10.5 m and the TEA block 8.5 m. The plaza roof is
drawn as two slabs stepping down towards the open wedge, with the path left open beneath.

Frame: h.site(103) at the record's pin, which lies on the museum: `along` runs east-south-east with the barranco and the
avenue, `out` runs square to it towards the avenue (south-south-west), in metres. The building runs from along -107.5
(west end of the library) to 53.8 (east end), and from out -24.3 (barranco front) to 33.4 (avenue front).
"""

# OpenStreetMap way 71315389, [lon, lat], with its notches for the open wedge (7-10) and the courtyard (14-18).
OUTLINE = [(-16.2515742, 28.4643194), (-16.2516129, 28.4641424), (-16.2515559, 28.4641287), (-16.2514925, 28.46411),
           (-16.251502, 28.4640686), (-16.2514709, 28.4640675), (-16.2514678, 28.4640746), (-16.2509906, 28.4640653),
           (-16.2510001, 28.4640164), (-16.2510255, 28.4638851), (-16.2514843, 28.4640191), (-16.2515089, 28.4639045),
           (-16.2515301, 28.4637934), (-16.250101, 28.4634888), (-16.2500767, 28.4635968), (-16.2505553, 28.4636768),
           (-16.2505533, 28.4636872), (-16.2505441, 28.4637358), (-16.2500727, 28.4636201), (-16.2500555, 28.4636927),
           (-16.2500138, 28.4638801), (-16.2506159, 28.4639863), (-16.2507302, 28.4640062), (-16.2506999, 28.4641423)]


def draw(h):
    s = h.site(103)
    part = h.part
    p = []
    # The library: the long wall on the barranco, from the west end to the canopy where the path comes out.
    library = [(-107.5, -24.2), (-106.7, -4.2), (-100.9, -4.0), (-94.4, -3.3), (-94.3, 1.4), (-91.2, 0.0),
               (-45.4, -9.5), (-19.1, -8.9), (-19.7, -24.3)]
    p.append(part(s.ring(library), 0, 14.5))
    # The low block with the TEA lettering, south of the open wedge, at the west entrance.
    tea_block = [(-91.4, 6.3), (-44.3, 10.8), (-44.1, 22.0), (-44.0, 32.4), (-90.1, 31.8), (-90.8, 19.3)]
    p.append(part(s.ring(tea_block), 0, 8.5))
    # The museum: from the plaza's diagonal edge to the east end, north of the planted courtyard.
    museum = [(-7.7, -9.2), (52.3, -11.0), (53.0, 10.3), (53.2, 18.5), (5.4, 16.4), (5.7, 21.8), (-44.1, 22.0),
              (-44.3, 10.8)]
    p.append(part(s.ring(museum), 0, 16.0))
    # The office wing on the avenue, south of the courtyard, and running on west under one roof to the TEA block.
    p.append(part(s.ring([(-44.1, 22.0), (5.7, 21.8), (5.8, 23.0), (53.4, 21.2), (53.8, 33.4), (-44.0, 32.4)]), 0, 10.5))
    # The plaza: the path runs open beneath, between the library's glass south face and the museum's glass west face.
    # Its roof steps down from the museum towards the open wedge, and runs out over the path's exit as the canopy.
    p.append(part(s.ring([(-45.4, -9.5), (-27.0, -9.35), (-27.0, 1.3), (-44.3, 10.8)]), 8.0, 9.5))
    p.append(part(s.ring([(-27.0, -9.35), (-7.7, -9.2), (-27.0, 1.3)]), 10.5, 12.0))
    p.append(part(s.ring([(-19.1, -8.9), (-7.7, -9.2), (-7.9, -13.5), (-19.3, -13.5)]), 8.0, 9.5))
    # The boxes along the roof edges that the barranco front shows against the sky.
    for a in (-102, -89, -76, -63, -50, -37, -27):
        p.append(part(s.box(a, a + 4.5, -23.0, -19.5), 14.5, 16.2))
    for a in (-3, 9, 21, 33, 45):
        p.append(part(s.box(a, a + 4.5, -9.5, -6.0), 16.0, 17.8))
    o = [list(q) for q in OUTLINE]
    # Its mark: the barranco front, the long wall with its scatter of small windows, the museum standing up behind.
    mark = ['####.......',
            '###########',
            '#.##.#.##.#',
            '##.###.#.##',
            '#.#.##.###.',
            '###.#.##.##',
            '###########']
    # Seen from across the barranco: the camera looks south-south-west at the library's long wall.
    return {'o': [o + [o[0]]], 'p': p, 'v': 193, 'g': mark}
