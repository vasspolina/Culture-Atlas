"""MAC VAL, Musee d'Art contemporain du Val-de-Marne, place de la Liberation, Vitry-sur-Seine (Jacques Ripault with
Denise Duhart; competition 1992, opened November 2005).

A long, low building in white concrete, metal and glass on the north side of the avenue Henri Barbusse, by the
roundabout of the place de la Liberation (Dubuffet's "Chaufferie avec cheminee" stands on it), with the public garden
behind it to the north. From the forecourt by the roundabout it is known by a concrete box cantilevered over the glazed
entrance hall, with a narrow white tower beside it and the low west wing beyond.

Sources: OpenStreetMap's outline of the museum (way 791930774, tagged MAC VAL) and its small parts (the box's
overhang, mapped as a roof south of the hall, and the roof edges of the west wing), which sit on square lines in this
frame; an Esri aerial view, which shows the roofs: the box's dark roof with one roof light, the hall's green roof, the
permanent collection's north block under eleven bands of sheds, a dark glazed strip running north-south beside it, a
pale roof east of that, the temporary exhibition hall under a grid of roof lights, and a service yard east of the
building, which the outline rightly leaves out. Photographs: Wikimedia Commons "Vitry - Musee d'art contemporain 00.jpg"
(the box from the forecourt) and "... 01.jpg" (the glazed hall from the forecourt, the temporary hall's white wall to
the right), and a small elevated view from over the roundabout ("Mobeye-EteDesVilles--Seine-823.jpg").

Published: 13,000 m2 in all, 4,000 m2 of galleries, ceilings from 3.5 to 15 m. Plan positions come from the mapped
outline and parts. Every height is estimated from the photographs: the hall 6 m to its fascia; the box from 6 to 16 m;
the tower 17 m; the west wing 9 m; the north block 11 m with sheds to 13 m; the glazed strip 13.5 m; the pale roof
14 m; the temporary hall 11.5 m with its roof lights to 12.5 m; the south-east block 12 m.

`along` runs east by north (bearing 80) along the avenue Henri Barbusse and the hall; `out` runs south by east, towards
the avenue, so the garden is at negative out. The hall's south face is at out = 15.2; the box overhangs it to 21.1;
the west wing ends at along = -111.5, the south-east block at 55.3. The origin is the pin, on the hall's green roof.
"""


def draw(h):
    s = h.site(80, 48.79316, 2.38786)
    part = h.part
    p = []
    # The ground the building covers, as OpenStreetMap outlines it (in along / out).
    outline = s.ring([
        (-79.6, 15.3), (14.5, 15.0), (14.5, 19.9), (-26.7, 19.9), (-26.7, 45.1), (-23.6, 44.2), (-23.7, 47.6),
        (-27.8, 48.3), (17.8, 51.5), (17.2, 47.0), (32.0, 46.8), (32.0, 52.5), (55.3, 54.1), (53.9, 40.5),
        (46.7, 40.6), (46.7, 33.2), (52.9, 33.2), (51.2, 19.9), (31.9, 19.9), (31.9, 5.1), (32.9, -27.0),
        (32.1, -28.9), (40.0, -28.9), (40.0, -46.1), (36.8, -43.7), (-2.7, -43.7), (-13.4, -40.4), (-13.4, -7.4),
        (-31.4, -7.3), (-31.4, 0.5), (-44.9, 0.5), (-44.8, -2.5), (-54.0, -2.5), (-53.9, 0.3), (-82.9, 0.6),
        (-83.1, -23.5), (-109.4, -23.2), (-109.5, -19.0), (-111.5, -18.9), (-98.2, 13.4), (-79.6, 13.7)])
    # The entrance hall: glazed on the forecourt, under a green roof, from the tower to the north block.
    p.append(part(s.ring([(-83.0, 0.6), (-54.0, 0.3), (-54.0, -2.5), (-44.9, -2.5), (-44.9, 0.5), (-31.4, 0.5),
                          (-31.4, -7.3), (-13.4, -7.4), (-13.4, 0.0), (17.0, 0.0), (17.0, 15.0), (-79.6, 15.3),
                          (-83.0, 15.3)]), 0, 6.0))
    # The box, cantilevered over the hall towards the forecourt, with its one roof light.
    p.append(part(s.box(-79.5, -55.4, -2.0, 21.1), 6.0, 16.0))
    p.append(part(s.box(-63.5, -61.0, 2.0, 8.0), 16.0, 16.8))
    # The narrow white tower beside it, between the box and the west wing.
    p.append(part(s.box(-83.0, -79.5, 0.6, 15.3), 0, 17.0))
    # The west wing, two low storeys, a long roof light, and the roof edges that overhang on the north and south.
    p.append(part(s.ring([(-83.0, -23.5), (-109.4, -23.2), (-109.5, -19.0), (-111.5, -18.9), (-98.2, 13.4),
                          (-83.0, 13.6)]), 0, 9.0))
    p.append(part(s.box(-95.0, -92.0, -12.0, 8.0), 9.0, 10.0))
    p.append(part(s.ring([(-111.5, -18.9), (-114.0, -25.1), (-82.9, -25.1), (-83.1, -23.2), (-109.4, -23.2),
                          (-109.5, -19.0)]), 8.0, 9.0))
    p.append(part(s.ring([(-98.2, 13.4), (-97.5, 15.3), (-83.0, 15.3), (-83.0, 13.6)]), 8.0, 9.0))
    # The north block of the permanent collection, under eleven bands of sheds facing the garden.
    p.append(part(s.ring([(-13.4, -7.4), (-13.4, -40.4), (-2.7, -43.7), (17.0, -43.7), (17.0, 0.0),
                          (-13.4, 0.0)]), 0, 11.0))
    for i in range(11):
        o0 = -42.5 + i * 3.85
        p.append(part(s.box(-12.4, 16.5, o0, o0 + 3.85), 11.0, 13.0, 2.0, 'gabled'))
    # The dark glazed strip that runs north-south beside the sheds and on past the temporary hall.
    p.append(part(s.box(17.0, 23.0, -43.7, 47.0), 0, 13.5))
    # The pale roof east of it, the highest, with its short northern end.
    p.append(part(s.ring([(23.0, -43.7), (36.8, -43.7), (40.0, -46.1), (40.0, -28.9), (32.1, -28.9), (32.9, -27.0),
                          (31.9, 5.1), (31.9, 47.0), (23.0, 47.0)]), 0, 14.0))
    # The temporary exhibition hall on the avenue, across a narrow lane from the entrance hall, under a grid of roof
    # lights; two bridges cross the lane.
    p.append(part(s.ring([(-26.7, 19.9), (14.5, 19.9), (14.5, 15.0), (17.0, 15.0), (17.0, 51.4), (-27.8, 48.3), (-26.7, 45.1)]),
                  0, 11.5))
    p.append(part(s.box(-25.0, 16.0, 21.5, 40.0), 11.5, 12.5, 1.0, 'hipped'))
    p.append(part(s.box(-9.5, -7.2, 15.0, 19.9), 0, 6.0))
    p.append(part(s.box(2.5, 4.7, 15.0, 19.9), 0, 6.0))
    # The south-east block on the corner of the rue Henri de Vilmorin, and the low annex in its notch.
    p.append(part(s.ring([(31.9, 19.9), (51.2, 19.9), (52.9, 33.2), (46.7, 33.2), (46.7, 40.6), (53.9, 40.5),
                          (55.3, 54.1), (32.0, 52.5), (32.0, 46.8), (31.9, 47.0)]), 0, 12.0))
    p.append(part(s.ring([(52.9, 33.2), (46.7, 33.2), (46.7, 40.6), (53.9, 40.5)]), 0, 4.0))
    # Its mark: the tower beside the box, cantilevered over the glazed hall.
    mark = ['##.........',
            '##.########',
            '##.########',
            '##.########',
            '##.########',
            '##......#..',
            '###########',
            '#..#..#..#.',
            '#..#..#..#.',
            '###########']
    # Seen from the forecourt by the roundabout, as in the photographs: the camera looks north-north-east.
    return {'o': [outline], 'p': p, 'v': 20, 'g': mark}
