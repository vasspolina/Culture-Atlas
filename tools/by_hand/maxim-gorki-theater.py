"""Maxim Gorki Theater, Am Festungsgraben 2, Berlin: the former building of the Sing-Akademie zu Berlin, behind the
chestnut grove (Kastanienwaeldchen) north of Unter den Linden. Built 1825 to 1827 by Carl Theodor Ottmer, reportedly
after plans by Karl Friedrich Schinkel; enlarged 1865 and about 1890 (Martin Gropius, Reiner Koerte); badly damaged in
1945 and rebuilt as a theatre (front restored true to the original by Johannes Rey and Fritz Bornemann; the side fronts
redesigned and the stair annexes of 1875 and 1888 not rebuilt); the Maxim Gorki Theater since 1952 (German Wikipedia).

The building is a plain rectangle with a temple front on its short south side: four colossal Corinthian pilasters,
three portals, a full entablature carried round the sides and a low pediment. Behind the hall rises the stage house,
a tall box under a low hipped roof with a lantern on top. Sources: OpenStreetMap (way 131835798, "Singakademie", and
its parts 131765145, 765062527, 765062528, 131765148), and Wikimedia Commons photographs: "Berlin, Mitte,
Maxim-Gorki-Theater 02.jpg" and "Maxim-Gorki-Theater-Berlin-2015.jpg" (the south and west fronts, with the stage house
behind), "Berlin-Gorki-Theater-04-2017-gje.jpg" (the south front head on) and "Berlin im Fruehjahr 2014 - panoramio
(31).jpg" (the south and east fronts, with the hipped roof and lantern of the stage house). No view of the north end
was found.

Plan: the mapped outline and parts are kept as they are (a clean rectangle): the hall 19.2 m wide and 27.3 m deep
(published: 28.5 by 18.0 m, German Wikipedia), the stage house 13 m deep behind it, a 4 m strip at the north end and a
low 2.3 m strip along the east side from 7.3 m behind the front. Heights: OpenStreetMap's 20 m for the hall and 25 m
for the stage house are too high for the photographs. Estimated from the photographs (the portals, about 3.8 m, and
the 19 m front for scale): the entablature top at 13 m and the pediment apex at 16 m; the stage house walls at 19.5 m,
its hipped roof to 22.5 m and the lantern to 24.5 m. The north strip at 14 m and the east strip at 3.2 m (OSM) are
not seen in any photograph and are kept as estimates.

`along` runs east (bearing 83) along the south front, from its south-west corner (along = 0) to the south-east corner
(along = 19.2); `out` runs south, so the front is at out = 0 and the building runs north to out = -44.3. The pin stands
inside the hall, about 20 m behind the front.
"""

BEARING = 83.0
SW = (52.518824, 13.394972)   # south-west corner of the front, from the mapped outline
W = 19.15                      # width of the hall and stage house


def draw(h):
    s = h.site(BEARING, *SW)
    P = h.part
    parts = [
        # the hall, ridge running back from the pediment
        P(s.box(0, W, 0, -27.35), 0, 16.0, 3.0, 'gabled'),
        # the stage house, its hipped roof and the lantern on top
        P(s.box(0, W, -27.35, -40.3), 0, 22.5, 3.0, 'hipped'),
        P(s.box(5.6, 13.6, -31.3, -36.3), 22.0, 24.5, 1.0, 'hipped'),
        # the strip at the north end
        P(s.box(0, W, -40.3, -44.3), 0, 14.0),
        # the low strip along the east side
        P(s.box(W, 21.35, -7.3, -44.35), 0, 3.2),
    ]
    outline = s.ring([(0, 0), (19.2, 0), (19.15, -7.3), (21.35, -7.3), (21.3, -44.35), (-0.05, -44.3)])
    mark = [
        '....##....',
        '..######..',
        '##########',
        '##########',
        '#..#..#..#',
        '#..#..#..#',
        '#..#..#..#',
        '#..#..#..#',
        '##########',
    ]
    return {'o': [outline], 'p': parts, 'v': (BEARING - 90) % 360, 'g': mark}
