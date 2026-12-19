"""Kimbell Art Museum, 3333 Camp Bowie Boulevard, Fort Worth (Louis I. Kahn, 1966-1972; Piano Pavilion, Renzo Piano
Building Workshop with Kendall/Heaton, 2007-2013). Both buildings are drawn here as one site.

Sources: the building's Wikipedia article (sixteen cycloid vaults, each 100 ft long, 20 ft wide and 20 ft high inside;
three wings, six vaults north and south, four in the middle; the west vault of the north and south wings left open as
a portico; three glass-walled light courts), the RPBW project page and Designboom's project data for the pavilion
(about 65 yards west of Kahn's building; pavilion 300 ft long, 82 ft wide, 22 ft 6 in high; 104 ft laminated fir
beams under a glass roof; the second structure half underground beneath a green roof), OpenStreetMap's outlines of
both buildings (relation 7301044 with its three courts, way 497510777), and Esri aerial imagery at about 0.25 m.

Kahn's building: the outline, the three wings (north 18 to 48 m, middle -16 to 18 m, south -49 to -16 m from the pin)
and the six vault strips (8.9 m each, from -35.5 to 17.9 m east) are OpenStreetMap's and the aerial's; the courts are
OpenStreetMap's. The vault length (30.6 m) and inside height are published; the outside crown (6.9 m), the springing
(4.0 m) and the 6.6 m shell width with 2.3 m flat channels between are estimates from photographs. The galleries are
on the upper floor, level with the west lawn, and the lower floor opens on the east to the car park; the map has no
slope, so the model stands on the lawn level. The pavilion: the roof outline is OpenStreetMap's and the aerial's
(three bays, the middle one stepped back on the east); the walled body (91 m by 25 m) and the 6.9 m height are
published; the 1.2 m deep roof of beams and glass is estimated from the beam depth (4 ft). The green-roofed west
building is the lawn rectangle on the aerial (about 26 by 82 m); its 4 m height above the lawn is an estimate.

`along` runs north (bearing 0.8, the line of Kahn's vaults); `out` runs east. Both are metres from the record's pin,
which stands in the middle wing of Kahn's building.
"""


def draw(h):
    s = h.site(0.8)
    part = h.part
    p = []

    # Kahn: three wings along the north-south line, six vault strips across, each strip 8.9 m.
    wings = {'north': (18.0, 48.2), 'middle': (-16.2, 17.6), 'south': (-49.0, -16.2)}
    x0, step = -35.5, 8.9
    # The light courts that cut through a vault: (wing, strip, south end, north end).
    courts = [('north', 3, 26.8, 37.5), ('south', 2, -36.4, -30.1), ('south', 4, -33.1, -27.3)]
    spring, crown, half = 4.0, 6.9, 3.3
    for wing, (w0, w1) in wings.items():
        first = 2 if wing == 'middle' else 0           # the middle wing has four vaults, behind the entrance court
        mid = (w0 + w1) / 2
        v0, v1 = mid - 15.3, mid + 15.3                # each vault 100 ft long
        for i in range(first, 6):
            c = x0 + step * (i + 0.5)
            spans = [(w0, w1)]
            vaults = [(v0, v1)]
            for cw, ci, c0, c1 in courts:
                if cw == wing and ci == i:
                    spans = [(w0, c0), (c1, w1)]
                    vaults = [(v0, c0), (c1, v1)]
            portico = wing != 'middle' and i == 0
            if portico:
                # The portico: the shell on its four corner columns, open beneath.
                for a in (v0, v1 - 0.8):
                    for o in (c - half, c + half - 0.8):
                        p.append(part(s.box(a, a + 0.8, o, o + 0.8), 0, spring - 0.5))
                p.append(part(s.box(v0, v1, c - half, c + half), spring - 0.5, crown, crown - spring, 'round'))
                continue
            # The gallery walls and the flat channel roofs, the strip's full width.
            for a0, a1 in spans:
                p.append(part(s.box(a0, a1, c - step / 2, c + step / 2), 0, spring))
            # The cycloid shell along the strip, lead-roofed.
            for a0, a1 in vaults:
                p.append(part(s.box(a0, a1, c - half, c + half), spring, crown, crown - spring, 'round'))

    # Piano Pavilion, across the lawn to the west: concrete walls under a flat roof of fir beams and glass.
    wall, top = 5.7, 6.9
    p.append(part(s.box(-45.0, -16.0, -114.0, -89.0), 0, wall))     # south gallery
    p.append(part(s.box(-16.0, 16.0, -115.0, -93.0), 0, wall))      # the glazed entrance, stepped back
    p.append(part(s.box(16.0, 47.0, -107.0, -88.0), 0, wall))       # north gallery
    p.append(part(s.box(17.5, 36.5, -112.0, -107.0), 0, wall))
    # The roof, overhanging the walls on every side.
    p.append(part(s.box(-49.5, -16.2, -118.8, -84.0), wall, top))
    p.append(part(s.box(-16.2, 17.6, -119.2, -86.5), wall, top))
    p.append(part(s.box(17.6, 51.0, -105.3, -80.3), wall, top))
    p.append(part(s.box(17.6, 37.0, -112.3, -105.3), wall, top))
    # The west building under its green roof, half in the ground, and the glass passage that joins it.
    p.append(part(s.box(-39.5, 42.0, -147.5, -122.0), 0, 4.0))
    p.append(part(s.box(-6.0, 6.0, -122.0, -115.0), 0, 3.6))

    # The ground both buildings cover: Kahn's outline and the pavilion's, as OpenStreetMap maps them, and the west
    # building's green roof from the aerial; metres east and north of the pin.
    kahn = [(-34.1, 48.3), (-34.6, 18.0), (-17.3, 17.6), (-17.5, 9.2), (-17.7, 4.3), (-17.8, -3.0), (-18.1, -16.4),
            (-35.5, -16.0), (-36.3, -48.7), (-18.0, -48.9), (17.6, -49.5), (17.7, -12.4), (17.9, 3.2), (18.5, 48.0),
            (-9.0, 48.1)]
    piano = [(-83.9, 15.6), (-84.6, -49.2), (-118.0, -48.8), (-117.6, -16.5), (-119.0, -16.5), (-118.6, 17.7),
             (-112.3, 17.7), (-112.0, 37.1), (-105.3, 37.0), (-105.2, 51.1), (-79.9, 50.8), (-80.3, 15.6)]
    west = [(-147.5, -39.5), (-122.0, -39.5), (-122.0, 42.0), (-147.5, 42.0)]
    o = []
    for ring in (kahn, piano, west):
        r = [[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in ring]
        o.append(r + [r[0]])
    # Its mark on the map: Kahn's vaults seen end on, three cycloid shells over the gallery walls.
    mark = ['.#...#...#.',
            '###.###.###',
            '###########',
            '###########',
            '###########']
    # Seen from the northwest, as in the photographs from the lawn: the porticoes and the row of vault ends on the north
    # front, with the pavilion across the lawn to the right.
    return {'o': o, 'p': p, 'v': 150, 'g': mark}
