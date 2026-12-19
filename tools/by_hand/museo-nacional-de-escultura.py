"""Museo Nacional de Escultura, main seat: the Colegio de San Gregorio, Calle de las Cadenas de San Gregorio 1,
Valladolid (founded by Bishop Alonso de Burgos, built 1488 to about 1496; the patio attributed to Juan Guas, the
portal to the workshop of Gil de Siloe; restored and fitted out as the museum's main building, finished 2007-2009).

The college is a square block of two tall storeys around the Patio Grande, under hipped tile roofs, with a smaller
range at its south-west end round the little Patio de los Estudios, entered through the Isabelline portal: a carved
screen about 10 m wide between two buttresses with pinnacles, which rises above the plain stone wall and its cresting.
The portal faces south-east onto the Calle de las Cadenas de San Gregorio and the Plaza de Federico Wattenberg, with
the Palacio de Villena across the street. The college's chapel (Simon de Colonia, 1484-1490), between the college and
the church of San Pablo, is mapped as a building of its own and is not drawn here; neither is San Pablo.

Sources: OpenStreetMap relation 18337624 "Museo de Escultura Colegio de San Gregorio" (outline with the two patios as
inner rings, one height of 16 m), which matches the Esri World Imagery aerial to about 1 m; the aerial shows the hipped
roofs round the Patio Grande, the tiled range round the Patio de los Estudios and a lower grey-roofed piece at the
west end. Photographs seen (Wikimedia Commons): "Museo Nacional de Escultura 01, Valladolid" (the front, square on),
"Valladolid - San Gregorio 20200222a" (the portal, square on), "Valladolid - Colegio de San Gregorio 03",
"Valladolid Colegio de San Gregorio 797" (the patio's upper gallery and roofs), the 19th-century lithograph, and
"Valladolid - Colegio de San Gregorio 02". Wikipedia (es, en) for the plan and the dates; no published heights found.
Plan positions are from the mapped outline. Estimated from the square-on photographs, scaled by the portal's width
between its buttresses (10.1 m in the outline): the wall to the top of its cresting 12 m, the portal's carved screen
16.3 m (OpenStreetMap's 16 m), its pinnacles 18.5 m, the door about 4.6 m. Estimated: the roofs rise 3 m above the
walls to 15 m (no roof shows above the cresting in the square-on photographs; the patio photograph shows a low
pitch); the west piece 9 m.

Frame: h.site(50.6) at the pin: `along` runs north-east along the front, `out` runs south-east, towards the street,
in metres. The front wall is at out = 6.8, the portal's buttresses stand forward to out = 8.2, the north-west wall
is at out = -40.2. The Patio Grande is along -20.4 to -2.5, out -26.6 to -7.7. The pin stands on the south-east wing.
"""

WALL = 12.0      # to the top of the cresting
ROOF = 3.0       # low hipped tile roofs above the walls, hidden behind the cresting from the street
SCREEN = 16.3    # the portal's carved screen
PIN = 18.5       # the buttresses' pinnacles


def draw(h):
    s = h.site(50.6)
    part = h.part
    outline = s.ring([
        (-35.8, -12.0), (-54.3, -12.0), (-54.4, -0.7), (-48.7, -0.8), (-48.9, 6.6), (-48.0, 7.0), (-47.9, 8.1),
        (-46.6, 8.2), (-46.7, 7.0), (-45.5, 5.9), (-40.1, 5.9), (-38.9, 7.0), (-39.0, 8.2), (-37.8, 8.2),
        (-37.7, 6.8), (10.4, 6.9), (10.5, -40.2), (-36.8, -40.2), (-36.8, -31.7), (-34.8, -29.9), (-35.8, -28.7)])
    patio = s.ring([(-20.4, -26.6), (-2.5, -26.6), (-2.5, -7.7), (-20.4, -7.7)])
    estudios = s.ring([(-43.4, -6.3), (-39.6, -6.3), (-39.6, -1.3), (-43.4, -1.3)])
    top = WALL + ROOF
    p = []
    # The four ranges round the Patio Grande, each under its own hipped roof; they overlap at the corners.
    p.append(part(s.box(-36.8, 10.4, -7.7, 6.85), 0, top, ROOF, 'hipped'))     # south-east, along the street
    p.append(part(s.box(-36.8, 10.5, -40.2, -26.6), 0, top, ROOF, 'hipped'))   # north-west
    p.append(part(s.box(-2.5, 10.45, -40.2, 6.85), 0, top, ROOF, 'hipped'))    # north-east
    p.append(part(s.box(-36.8, -20.4, -40.2, 6.85), 0, top, ROOF, 'hipped'))   # south-west
    # The range round the Patio de los Estudios, behind the portal.
    p.append(part(s.box(-48.7, -35.8, -1.3, 5.9), 0, WALL + 2.5, 2.5, 'hipped'))     # front, behind the portal
    p.append(part(s.box(-48.7, -35.8, -12.0, -6.3), 0, WALL + 2.5, 2.5, 'hipped'))   # back
    p.append(part(s.box(-48.7, -43.4, -6.3, -1.3), 0, WALL))                          # the patio's two sides
    p.append(part(s.box(-39.6, -35.8, -6.3, -1.3), 0, WALL))
    # The lower grey-roofed piece at the west end, set back from the front.
    p.append(part(s.box(-54.35, -48.7, -12.0, -0.75), 0, 9.0))
    # The portal: the carved screen, standing forward of the wall, and its two buttresses with pinnacles.
    p.append(part(s.box(-46.6, -39.0, 5.9, 7.0), 0, SCREEN))
    for a0, a1 in ((-47.95, -46.6), (-39.0, -37.75)):
        p.append(part(s.box(a0, a1, 5.9, 8.2), 0, SCREEN + 0.7))
        p.append(part(s.box(a0 + 0.2, a1 - 0.2, 6.3, 7.9), SCREEN + 0.7, PIN, PIN - SCREEN - 0.7, 'pyramidal'))
    return {
        'o': [outline, patio, estudios],
        'p': p,
        'v': 320.6,     # looking north-west, at the portal
        'g': [
            '..#.....#..',
            '..#.#.#.#..',
            '..#######..',
            '..#######..',
            '#.#######.#',
            '###########',
            '####...####',
            '###.....###',
            '###.....###',
            '###.....###',
            '###.....###',
        ],
    }
