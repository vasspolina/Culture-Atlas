"""Proyecto mARTadero, Cochabamba: the former municipal slaughterhouse (Ex Matadero Municipal) of 1924 in Villa Coronilla,
a walled block of about 70 by 45 m between Calle Ollantay (south) and the Plaza de los Arrieros on Avenida 27 de Agosto
(east), run as an arts centre since 2005.

The building: a walled compound of one- and two-storey plastered sheds with metal and tile roofs round a paved yard. In
the middle stand three parallel halls under hipped roofs, the old killing floors (Sala de chanchos to the north, Playa
Grande in the middle, Playa chica and the Trozadero to the south); the middle hall runs further east and west than the
other two, and its east end is the brick-and-stone entrance pavilion, two storeys under a low hipped roof with deep
eaves, flanked by the lower east ends of the two side halls, each with an arched door. That pavilion, seen from the
gate on the plaza, is the building's known face. Round the edge run single-storey rooms with flat roofs on the north
(Salas visceral, formARTe, Hub), two-storey flat-roofed rooms on the south (Salas de Corderos, Pi Producciones), the
open-air stage under a canopy and the artists' residence, and on the east, either side of the gate, white rendered
pavilions with tiled hipped roofs, the north-east one with a two-storey square tower.

Sources: OpenStreetMap, where the project itself mapped every room in 2014 (ways 218845183 to 218845254, with their names,
former slaughterhouse names, levels and roof shapes) and the walled site (way 730117017, 3,083 square metres, which
matches the project's own figure of about 2,900 to 3,000); an Esri satellite view, which agrees with that mapping and
shows the three hipped hall roofs and the projecting middle hall; Wikimedia Commons photographs of the entrance pavilion
from the yard (by day and night), of the yard seen through the gate from the plaza, and of the white east pavilions
and the north-east tower from the plaza. Plan positions are OpenStreetMap's, squared to the site. No heights are
published: all are estimated from the photographs (single-storey eaves about 4.5 to 5 m against doors of about 3 m,
the pavilion's eaves about 9 m, the tower's about 7.5 m).

`along` runs with the halls, from the west wall towards the gate on the plaza (bearing 98, a little south of east);
`out` runs square to it, positive to the south (Calle Ollantay). The origin is near the middle of the block.
"""

LAT0, LON0 = -17.4001, -66.1657


def draw(h):
    s = h.site(98, LAT0, LON0)
    P = h.part
    p = []

    def add(a0, a1, o0, o1, top, roof=0, shape='flat', base=0):
        p.append(P(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The middle hall (Playa Grande) and its brick entrance pavilion at the east end, facing the gate
    add(-21.3, 4.0, -5.8, 5.1, 8.5, 2.5, 'hipped')
    add(4.0, 9.9, -5.9, 5.0, 10.5, 1.5, 'hipped')
    # The side halls, lower, their east ends flanking the pavilion
    add(-18.3, 6.2, -11.6, -5.8, 7.0, 2.0, 'hipped')      # Sala de chanchos
    add(-17.9, -5.4, 5.1, 11.5, 7.0, 2.0, 'hipped')       # Playa chica
    add(-5.4, 6.2, 5.1, 11.5, 7.0, 2.0, 'hipped')         # Trozadero

    # North range: single-storey rooms with flat metal roofs
    add(-40.4, -27.0, -22.4, -14.1, 4.5)                  # Zona del chancho pelado
    add(-27.0, -15.8, -22.4, -16.0, 4.5)                  # Sala Hub
    add(-15.8, -4.8, -22.4, -16.0, 4.5)                   # Sala formARTe
    add(-4.8, 2.5, -22.4, -16.0, 4.5)                     # Sala visceral 3
    add(2.5, 9.4, -22.4, -16.0, 4.5)                      # Sala visceral 4
    add(9.4, 15.3, -22.5, -16.0, 4.5)                     # Colgadero de cueros
    add(15.3, 19.8, -22.5, -16.0, 6.0, 1.5, 'hipped')
    add(19.8, 22.0, -22.5, -16.0, 4.5)                    # Burdel
    # North-east corner: the white two-storey tower, then the white east range to the gate
    add(22.0, 28.8, -22.6, -14.3, 9.5, 2.0, 'hipped')     # LabDigital (Sala de patas)
    add(22.0, 28.9, -14.3, -4.9, 6.5, 2.0, 'hipped')      # Fundación Imagen (Cantina)
    # South-east of the gate: white pavilions with tiled hipped roofs
    add(23.0, 28.9, 4.0, 10.0, 6.5, 2.0, 'hipped')        # Administración
    add(23.0, 28.9, 10.0, 16.0, 6.5, 2.0, 'hipped')       # Veterinaria
    add(22.0, 28.9, 16.0, 22.7, 6.5, 2.0, 'hipped')

    # South range along Calle Ollantay: two-storey rooms, the stage canopy, the residence
    add(18.1, 22.0, 16.0, 22.7, 8.5, 2.0, 'hipped')       # Residencia de Artistas SUR
    add(9.0, 18.1, 16.0, 22.7, 6.6, 0, 'flat', 5.8)       # Escenario al Aire Libre: canopy over the stage
    add(0.5, 9.0, 16.0, 21.8, 7.0)                        # Pi Producciones
    add(-7.0, 0.5, 16.0, 21.8, 7.0)                       # Sala de Corderos 2
    add(-26.6, -7.0, 16.0, 21.9, 7.0)                     # Sala de Corderos

    # West range
    add(-40.4, -27.0, 13.3, 21.9, 7.0)                    # Sala Expresión Corporal
    add(-40.4, -25.2, 6.1, 13.3, 6.5, 2.0, 'hipped')      # Taller de Creatividad Infantil
    add(-40.5, -25.2, -14.1, -6.4, 6.5, 2.0, 'hipped')    # Sala de la carne robada

    # The walled site
    o = [s.box(-40.4, 29.0, -22.5, 22.8)]
    g = ['..#######..',
         '.#########.',
         '..##.#.##..',
         '###########',
         '#.#######.#',
         '#.###.###.#',
         '#.##...##.#',
         '#.##...##.#',
         '###########']
    return {'o': o, 'p': p, 'v': 278, 'g': g}
