"""Museo Baroffio e del Santuario, Piazzetta del Monastero, Sacro Monte di Varese: a one-room-wide hall under a flat stone terrace, entered from a half-round
forecourt by a front whose middle stands forward under a low gable. Built 1932-36 by Ulderico Tononi with Lodovico Pogliaghi (lombardiabeniculturali.it, VA050-00061).

Plan measured: the building volume of Lombardy's town survey (www.cartografia.servizirl.it, 9.7 by 15 m), moved 0.7 m to lie on OpenStreetMap's outline of the museum.
Height: 5.5 from the forecourt, read from four straight-on photographs of the front set to its surveyed width (5.3 to 5.7). The same survey gives 13.9 m from the
ground below the hill side, where a lower storey stands; drawn here from the forecourt, so that storey does not show.
Round skylight: place from the aerial, 2.5 m wide; its height (0.5) is estimated.
Photographs seen: the front (laprovinciadivarese.it, tripadvisor.it, alamy.com, museobaroffio.it).
Left out: the forecourt with its stair and columns, the exhibition room under it, and the rooms of the parish house the museum also uses.

Frame: h.site(218, 45.860359, 8.79244): `along` runs south-west along the front, `out` north-west; the front faces `out`.
"""


def draw(h):
    s = h.site(218, 45.860359, 8.79244)
    middle = h.part(s.box(-2.7, .8, 1.7, 2.3), 0, 5.9, .8, 'gabled')
    middle[6] = 1                                                        # gable to the front
    return {
        'o': [s.ring([(-5.8, -13.3), (3.9, -13.3), (3.9, 1.7), (.8, 1.7), (.8, 2.3), (-2.7, 2.3), (-2.7, 1.7), (-5.8, 1.7)])],
        'p': [
            h.part(s.box(-5.8, 3.9, -13.3, 1.7), 0, 5.5),                # the hall, its roof a terrace
            middle,
            h.part(s.circle(-1, -4, 1.25, 20), 5.5, 6, .3, 'dome'),      # skylight over the first room
        ],
        'v': 128,
        'g': ['.....#.....',
              '....###....',
              '###########',
              '###########',
              '##.#####.##',
              '###########',
              '####...####',
              '####...####',
              '####...####'],
    }
