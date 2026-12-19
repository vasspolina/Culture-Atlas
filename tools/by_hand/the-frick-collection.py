"""The Frick Collection, 1 East 70th Street (Henry Clay Frick House, Thomas Hastings of Carrere and Hastings, 1912-14;
museum additions and the Frick Art Reference Library at 10 East 71st Street, John Russell Pope, 1931-35; reception hall
and 70th Street Garden, 1977; renovation and addition, Selldorf Architects with Beyer Blinder Belle, reopened 2025).

One joined block filling the lot between Fifth Avenue, 70th Street and 71st Street, less the Fifth Avenue lawn and the
70th Street Garden, which are not drawn. Sources: OpenStreetMap's footprints of the house (way 266894185, 16.0 m) and of
the library (way 266894187, 40.9 m); Esri aerial imagery (before the renovation) for the roofs; the panorama from Fifth
Avenue on Wikimedia Commons ("Henry C Frick House panoramic.jpg"), the view from Fifth and 70th ("Frick Museum 70
jeh.JPG"), and Nicholas Venezia's 2025 photographs of the reception hall and of the new addition seen across the 70th
Street Garden (Wallpaper*); the Frick's March 2024 fact sheet and the Wikipedia article on the house.

Published: the lot, about 200 ft on Fifth Avenue and 275 ft on the side streets; the house set back 75 ft behind the
Fifth Avenue lawn, its north gallery wing (one and a half storeys) reaching the avenue; three storeys in the middle with
a set-back attic, a two-storey south wing; the 1977 reception hall 34 by 91 ft, raised by about 7 ft in the renovation
with a bronze-glazed upper level; the garden about 60 by 80 ft; the library a limestone block that reads as six storeys
with set-back top floors (nine storeys in the Frick's count); Selldorf's addition, two limestone blocks of four storeys
joined by a glass link behind the garden, one of them with four more set-back storeys, on the yard behind the library.
Estimated: every height but the library's 40.9 m and the house's 16 m from OpenStreetMap (attic cornice about 16.5 m
over the street, gallery wing 9.5 m, south wing 11.5 m, reception hall 7.5 m and 9.6 m, addition 18, 22 and 31 m, read
off the photographs by counting storeys), the depth of the addition, and the library's set-backs.

`along` runs up Fifth Avenue from 70th Street towards 71st (bearing 29); `out` runs east from the avenue towards
Madison. The pin, in the Garden Court, is the origin; the Fifth Avenue building line is at out = -40, 70th Street at
along = -32, 71st Street at along = 25.4, the lot's east line at out = 43.5.
"""


def draw(h):
    s = h.site(29)
    part = h.part
    box = s.box
    p = []
    # The north gallery wing on 71st Street, reaching Fifth Avenue: a long skylit gallery, its pavilion on the avenue.
    p.append(part(box(10.7, 25.4, -40.0, -29.0), 0, 10.5))
    p.append(part(box(10.7, 25.4, -29.0, 18.0), 0, 9.5))
    p.append(part(box(13.0, 23.0, -27.0, 16.0), 9.5, 12.0, 2.5, 'hipped'))
    # Its east end, the East Gallery, running on to the library.
    p.append(part(box(11.0, 25.4, 18.0, 28.5), 0, 10.0))
    # The house: three storeys behind the lawn, a set-back attic under a low copper roof, and its return along 70th Street.
    p.append(part(box(-20.0, 11.0, -17.0, -3.0), 0, 13.5))
    p.append(part(box(-20.0, -8.0, -3.0, 13.0), 0, 13.5))
    p.append(part(box(-18.8, 10.0, -15.8, -4.2), 13.5, 18.5, 2.0, 'hipped'))
    p.append(part(box(-18.8, -9.2, -4.2, 11.8), 13.5, 18.0, 1.5, 'hipped'))
    # The two-storey south wing on 70th Street, and Pope's low entrance block beside it.
    p.append(part(box(-31.3, -20.0, -20.5, 3.0), 0, 13.0, 1.5, 'hipped'))
    p.append(part(box(-31.3, -20.0, 3.0, 12.0), 0, 9.0))
    # The Garden Court under its glass roof, in the middle of the block.
    p.append(part(box(-8.0, 11.0, -3.0, 10.0), 0, 12.5, 3.5, 'hipped'))
    # The 1977 reception hall, raised in the renovation: an upper level of bronze glass and a short attic in the middle.
    p.append(part(box(-31.0, -8.0, 12.0, 23.5), 0, 7.5))
    p.append(part(box(-30.4, -8.6, 12.6, 22.9), 7.5, 9.6))
    p.append(part(box(-24.0, -16.0, 14.0, 21.5), 9.6, 10.8))
    # Selldorf's addition behind the garden: a one-storey base along its north side, the western block over the old
    # music room, the glass link, and the eastern block against the library, which rises in two set-backs.
    p.append(part(box(-9.5, -6.0, 22.0, 43.5), 0, 6.0))
    p.append(part(box(-8.0, 11.0, 10.0, 26.5), 0, 18.0))
    p.append(part(box(-3.0, 6.0, 13.0, 22.0), 18.0, 19.5))
    p.append(part(box(-6.0, -1.4, 26.5, 30.5), 0, 17.0))
    p.append(part(box(-6.0, -1.4, 30.5, 43.5), 0, 18.0))
    p.append(part(box(-5.0, -1.4, 30.5, 43.5), 18.0, 22.0))
    p.append(part(box(-4.6, -1.4, 36.0, 43.5), 22.0, 31.0))
    # The Frick Art Reference Library on 71st Street: six storeys to the entablature, then set-back floors.
    p.append(part(box(-1.4, 25.4, 28.5, 43.5), 0, 29.0))
    p.append(part(box(-1.4, 22.4, 30.0, 42.0), 29.0, 37.0))
    p.append(part(box(4.0, 16.0, 32.0, 40.0), 37.0, 40.9))
    # The ground it covers: OpenStreetMap's two footprints, with the addition filling the yard behind the library.
    o = s.ring([(-31.3, -20.6), (-22.5, -20.5), (-22.5, -16.9), (10.7, -16.9), (10.7, -39.8), (25.4, -39.8),
                (25.4, 43.5), (-9.5, 43.5), (-9.5, 23.5), (-29.7, 23.5), (-32.2, 19.8), (-32.2, 14.5), (-31.4, 13.0)])
    # Its mark: the Fifth Avenue front, the palazzo with its attic and portico, the library standing up behind.
    mark = ['...##......',
            '..####.....',
            '..####.....',
            '..####.....',
            '..#######..',
            '.#########.',
            '.#.#.#.#.#.',
            '###########',
            '##.#.#.#.##',
            '###########']
    # Seen from Fifth Avenue, as in the photographs: the camera looks east across the avenue at the house.
    return {'o': [o], 'p': p, 'v': 112, 'g': mark}
