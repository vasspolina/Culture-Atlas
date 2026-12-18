"""Le CENTQUATRE-Paris, 104 rue d'Aubervilliers / 5 rue Curial (the former Service municipal des Pompes Funebres; Edouard
Delebarre de Bay and Godon under Victor Baltard, 1873 to 1874; converted by Atelier Novembre, opened 2008).

OpenStreetMap maps the site as one building (relation 3705800, outlined by way 278632326, the arts centre) with its
four open courts and no height; the IGN BD TOPO gives the whole block one height, 13.5 m to the lowest roof. The outline
here follows the OSM outer and inner rings, which match the IGN orthophoto to about a metre. The block is some 222 m
long and 72 m wide (published: a parcel of 15,848 m2, "over 270 m" for the whole original plot). From the orthophoto
(data.geopf.fr, read at 10 px/m), read from west to east along the axis:
  - on rue d'Aubervilliers, the stone entrance range with its gateway, behind it short wings round two small courts;
  - the Halle Aubervilliers: a nave about 31 m wide under a zinc roof with a glazed ridge, between two side ranges
    with red tile roofs, each about 20 m deep and gabled along the axis;
  - the open court (Cour de l'Horloge) with a small pavilion at each end;
  - the Halle Curial, 107 m long: a nave about 21 m wide, glazed at the ridge, again between two gabled side ranges,
    with low strips along both long sides; on its west gable, facing the court, the clock and the bell lantern;
  - a second open court, then the range on rue Curial, hipped, with a square pavilion at its north end.
Photographs used: Wikimedia Commons, Cent Quatre category (both gables seen from the court, the bell lantern, the
Halle Curial in 1874 and today, the rue d'Aubervilliers gateway, rue Curial at night). Heights are estimates from those
photographs and the BD TOPO figure: side ranges 13.5 m to the eaves and 17.5 m to the ridge; naves 13.5 m to the
eaves, the Halle Aubervilliers 20.5 m and the Halle Curial 19 m to the ridge (the court gable measures about 1.4 times
its eaves height); the entrance range 15 m to the eaves and 19 m to the roof; the bell lantern to 22.5 m.
`along` runs east-south-east (bearing 105.6) from rue d'Aubervilliers (along = -160) to rue Curial (along = 62);
`out` runs square to it, south-south-west: the north side lies at out = -45, the south side at out = 27.
"""


def draw(h):
    s = h.site(105.6, 48.89005, 2.37068)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, top, roof=0, shape='', base=0):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # Rue d'Aubervilliers: the entrance range, and the wings round the two small courts behind it.
    box(-160, -148.5, -45, 27, 19, 4, 'hipped')
    box(-148.5, -138, -45, -25.5, 16, 2, 'hipped')
    box(-148.5, -138, -25.5, -17.5, 15, 3, 'hipped')
    box(-148.5, -138, 0.5, 7.2, 15, 3, 'hipped')
    box(-148.5, -138, 21, 27, 15, 3, 'hipped')
    # Halle Aubervilliers: two tiled side ranges and the wide nave between them.
    box(-138, -80, -45, -25.5, 17.5, 4, 'gabled')
    box(-138, -80, 6, 27, 17.5, 4, 'gabled')
    box(-138, -80, -25.5, 6, 20.5, 7, 'gabled')
    # The Cour de l'Horloge is open; a small pavilion closes each end of it.
    box(-80, -68, -45, -34, 13, 3, 'pyramidal')
    box(-80, -68, 17, 27, 13, 3, 'pyramidal')
    # Halle Curial: low strips on both long sides, the side ranges, the nave, and the bell lantern on its west gable.
    box(-68, 38.6, -45, -40, 7)
    box(-68, 38.6, -40, -20.5, 17.5, 4, 'gabled')
    box(-68, 38.6, 1, 20.5, 17.5, 4, 'gabled')
    box(-68, 38.6, 20.5, 27, 7)
    box(-68, 38.6, -20.5, 1, 19, 5.5, 'gabled')
    box(-68.6, -66.6, -10.8, -8.8, 22.5, 1.5, 'pyramidal', base=17.5)
    # Rue Curial: the second court is open; the street range, its north pavilion and the small blocks on the court.
    box(38.6, 50, -45, -33.5, 13, 2, 'hipped')
    box(50, 61.5, -35, 15, 16, 4, 'hipped')
    box(49.5, 62.4, -45, -35, 17.5, 4.5, 'pyramidal')
    box(47, 51, -22, -17.5, 15, 3, 'hipped')
    box(47, 51, -4.5, -1, 15, 3, 'hipped')
    box(38.6, 61, 15, 27, 9)
    box(41, 49, 13, 20, 15, 3.5, 'pyramidal')

    outline = [s.ring([(-160, 27.3), (60, 27.1), (62.4, -44.7), (-159.6, -44.2)]),
               s.box(38.6, 52, -33.5, 15),           # the court on rue Curial
               s.box(-82, -68, -34, 17),             # the Cour de l'Horloge
               s.box(-149.6, -138, -17.5, 0.5),      # the two small courts behind the entrance range
               s.box(-149.4, -137.9, 7.2, 21)]
    # Its mark: the Halle Curial's gable on the court, with the bell lantern, the clock and the great arched window.
    mark = ['.....#.....',
            '....###....',
            '....#.#....',
            '....###....',
            '...##.##...',
            '..##.#.##..',
            '.##.###.##.',
            '##.#...#.##',
            '#..#...#..#',
            '#..#...#..#',
            '###########']
    # Seen from the south-west: the entrance range on rue d'Aubervilliers and the long south flank with both halls.
    return {'o': outline, 'p': p, 'v': 70, 'g': mark}
