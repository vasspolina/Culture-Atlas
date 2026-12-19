"""Rovaniemi Art Museum, Korundi House of Culture, Lapinkavijantie 4, Rovaniemi (the red-brick postal bus depot of
1933; the art museum moved into part of it in 1986, fitted out by Juhani Pallasmaa's office; converted into the
Korundi house of culture in 2009 to 2011, with a new concert hall clad in weathered steel in the inner court, opened
May 2011).

Sources: the Finnish Wikipedia article (1933, two storeys of red brick, 5,300 m2, the hall in the inner court); the
Commons views "0427_Korundi_urheilukadulta_1.jpg" (from the south-east across Valtatie 4: the two-storey wing with its
gable and a flat roof monitor, the long one-storey wing on the road, the steel box behind), "Korundi House of Culture
Rovaniemi 02.jpg" (from the car park on the north-east: the gable of the long wing with the museum's sign and a monitor
on its ridge, the hall and a brick drum beside it, the low wing's gable beyond) and "...01.jpg" (the hall's long steel
side); Esri satellite imagery (the gabled roofs, roof lights along the long wing, the hall's flat roof turned about 11
degrees off the depot's grid). OpenStreetMap's outline (way 154893241, "Kulttuuritalo Korundi") is right and is kept;
the hall is the block it cuts out between the wings.

Nothing but the two storeys is published. Estimated from the photographs, scaled by the gable widths in the outline:
the long wing's eaves 7 m, ridge 9.5 m, monitor 11 m; the cross wing's eaves 7.5 m, ridge 11 m, its monitor 11.8 m;
the low wing on the road 5 m at the eaves, 7.5 m at the ridge; the concert hall 15 m; the drum 14.5 m.

`along` runs north-east along Lapinkavijantie (bearing 40) from the west corner of the depot; `out` runs south-east,
towards Valtatie 4. The long wing lies on the street at out = 0 to 14, the two-storey cross wing at the south-west end
(along -8 to 13.5) runs through to the road, the one-storey wing lies on the road at out = 41 to 56, and the hall
stands between them. The pin stands on the cross wing.
"""


def draw(h):
    s = h.site(40, 66.5008277, 25.7176199)
    part = h.part
    outline = s.ring([
        (58.7, 54.8), (6.4, 56.0), (-8.0, 53.4), (-3.1, 20.6), (0.0, 0.0), (103.2, 0.1), (106.3, 13.3), (15.8, 15.8),
        (15.7, 17.0), (50.3, 23.9), (47.1, 41.3), (11.9, 34.7), (10.8, 41.1), (48.5, 42.8), (58.1, 42.2)])
    p = []
    # The long wing on Lapinkavijantie: two storeys, a gabled roof, a flat monitor along the ridge of its north-east
    # half, where the museum is, ending at the gable with the sign.
    p.append(part(s.ring([(11.0, 0.0), (103.2, 0.1), (106.3, 13.3), (11.0, 15.9)]), 0, 9.5, 2.5, 'gabled'))
    p.append(part(s.box(48.0, 104.5, 4.4, 9.4), 8.0, 11.0))
    # The cross wing at the south-west end, through from the street to the road: gabled, its gable and bay to the
    # south-east, hipped at the street end; a monitor on the ridge towards the road.
    p.append(part(s.ring([(-1.5, 10.0), (12.0, 10.0), (5.6, 55.8), (-8.0, 53.4)]), 0, 11.0, 3.5, 'gabled'))
    p.append(part(s.ring([(0.0, 0.0), (13.5, 0.0), (12.0, 22.0), (-3.3, 22.0)]), 0, 11.0, 3.5, 'hipped'))
    p.append(part(s.ring([(1.6, 20.0), (7.4, 20.0), (4.8, 44.0), (-1.0, 44.0)]), 9.0, 11.8))
    p.append(part(s.box(-3.5, 1.0, 54.0, 56.8), 0, 7.5, 1.0, 'hipped'))
    # The one-storey wing along Valtatie 4, gabled along its length.
    p.append(part(s.ring([(7.0, 41.0), (48.5, 42.8), (58.1, 42.2), (58.7, 54.8), (5.8, 55.9)]), 0, 7.5, 2.5, 'gabled'))
    # The low link between the cross wing and the hall.
    p.append(part(s.ring([(11.4, 14.0), (15.8, 15.8), (15.7, 17.0), (11.9, 34.7), (10.8, 41.1), (7.0, 41.0)]), 0, 5.0))
    # The concert hall (2011): a flat box of weathered steel in the court, turned off the depot's grid.
    p.append(part(s.ring([(15.7, 17.0), (50.3, 23.9), (47.1, 41.3), (11.9, 34.7)]), 0, 15.0))
    # The brick drum at the hall's north corner.
    p.append(part(s.circle(48.0, 21.5, 2.5, 20), 0, 14.5))
    mark = [
        '......###..',
        '###...###..',
        '###..#####.',
        '###.#######',
        '###########',
        '###########',
        '###########',
        '###########',
    ]
    return {'o': [outline], 'p': p, 'v': 325, 'g': mark}
