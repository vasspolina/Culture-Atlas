"""Schinkel Pavillon, Oberwallstrasse, Berlin-Mitte (Richard Paulick, 1969; built as the restaurant Schinkelklause).

An octagonal pavilion with glass on every side and a flat tent roof, in the garden of the Kronprinzenpalais. It stands
on a rusticated plinth; to its west an entrance block carries the cast-iron portal from Schinkel's demolished
Bauakademie and joins a bridge over Oberwallstrasse to the opera's Funktionsgebaeude; to its east and north a low wing
runs on as the garden wall. Sources: OpenStreetMap way 43231186 ("Schinkelpavillon", start date 1969) and its octagon
part (way 1098806110, three levels and a 3 m pyramidal roof), the bridge (way 1335912468, from level 2), the German
Wikipedia article ("Schinkel Pavillon (Berlin-Mitte)") for the plan and the dates, and two Wikimedia Commons
photographs: "Berlin - Schinkel Pavillon.jpg" (from the courtyard to the south-east) and "Schinkel-Pavillon
Berlin-Mitte.jpg" (the south side, entrance block and octagon). The outline is the mapped one, which matches the
photographs; the octagon's place and its width (13.2 m across the flats) come from it. No heights are published; all
are estimates from the photographs, scaled by that width: plinth 3.6 m, glass walls to 12 m, cornice 13.2 m, tent
roof 14.8 m, finial about 16.5 m; the entrance block 10.5 m, the garden wing 5 m, the bridge 6.5 to 10 m.

Positions are written in metres east (e) and north (n) of the pin, which sits on the pavilion; the octagon's flats
face about 7 degrees off the compass, as the street does.
"""
import math


def draw(h):
    s = h.site(90)                       # along = east, out = south
    part = h.part

    def ring(pts):
        return s.ring([(e, -n) for e, n in pts])

    def octagon(r_flat, ce=3.6, cn=-5.45, tilt=7.0):
        rv = r_flat / math.cos(math.radians(22.5))
        return ring([(ce + rv * math.cos(math.radians(22.5 + 45 * i + tilt)),
                      cn + rv * math.sin(math.radians(22.5 + 45 * i + tilt))) for i in range(8)])

    p = []
    # The octagon: plinth, the two glazed storeys between corner pilasters, the cornice, the flat tent roof, the finial.
    p.append(part(octagon(6.6), 0, 3.6))
    p.append(part(octagon(6.4), 3.6, 12.0))
    p.append(part(octagon(7.0), 12.0, 13.2))
    p.append(part(octagon(6.8), 13.2, 14.8, 1.6, 'pyramidal'))
    p.append(part(s.circle(3.6, 5.45, 0.35, 8), 14.8, 16.5, 1.7, 'cone'))
    # The entrance block to the west, with the Bauakademie portal on its south face.
    p.append(part(ring([(-13.7, -3.2), (-12.8, -11.1), (-2.7, -9.8), (-3.5, -2.3), (-3.7, 5.0), (-4.6, 11.9),
                        (-9.3, 11.3), (-9.1, 9.7), (-11.8, 9.4), (-11.6, 8.1), (-15.0, 7.7)]), 0, 10.5))
    # The low wing behind the octagon to the north and along the garden wall to the east.
    p.append(part(ring([(10.6, -7.5), (17.1, -6.3), (32.1, -4.4), (31.4, 1.3), (14.1, -0.9), (13.4, 5.1), (12.6, 5.0),
                        (12.3, 6.9), (7.0, 6.3), (7.1, 5.9), (4.6, 5.6), (4.5, 6.0), (-3.7, 5.0), (-3.5, -2.3),
                        (0.0, 0.6), (5.7, 1.3), (9.7, -1.9)]), 0, 5.0))
    # The bridge over Oberwallstrasse to the opera's Funktionsgebaeude.
    p.append(part(ring([(-25.9, -4.7), (-13.7, -3.2), (-12.8, -11.1), (-24.8, -12.7)]), 6.5, 10.0))

    # The ground the building covers: OpenStreetMap's outline of way 43231186.
    o = [[13.396607, 52.516321], [13.396621, 52.516251], [13.396771, 52.516262], [13.396772, 52.516255],
         [13.396836, 52.516237], [13.396916, 52.516243], [13.396965, 52.516286], [13.397284, 52.51631],
         [13.397274, 52.516361], [13.397019, 52.516342], [13.397008, 52.516396], [13.396995, 52.516395],
         [13.396992, 52.516412], [13.396914, 52.516406], [13.396914, 52.516403], [13.396878, 52.5164],
         [13.396877, 52.516404], [13.396755, 52.516395], [13.396743, 52.516457], [13.396673, 52.516452],
         [13.396676, 52.516437], [13.396636, 52.516434], [13.396638, 52.516423], [13.396588, 52.516419],
         [13.396607, 52.516321]]
    # Its mark: the octagon from the south, finial, low tent roof, cornice, the glass between pilasters, the plinth.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '..#######..',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '.#########.',
            '.#########.']
    # Seen from the courtyard to the south, as in the photographs: the camera looks north-north-west.
    return {'o': [o], 'p': p, 'v': 340, 'g': mark}
