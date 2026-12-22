"""E-WERK Luckenwalde, Rudolf-Breitscheid-Strasse 73, Luckenwalde: the town's coal-fired power station of 1913,
closed around 1990, reopened in 2019 by Performance Electrics as an art centre that makes its own electricity.
No architect is named in the sources found.

The record stands for the whole works, and OpenStreetMap maps it as one building, way 148379909 "E-Werk Luckenwalde"
(no heights), which matches the roofs on the Esri World Imagery aerial. Its outline is used as it is. Three volumes
stand on it in a row running north-north-west from the street: at the street end the works' administration villa,
then a lower linking wing, then the big gabled power hall, its ridge running across the row, with a north wing behind.
The villa holds the main entrance (the stained-glass window of a fist holding lightning over the door, Wallpaper).

Photographs seen: Wikimedia Commons "Rudolf-Breitscheid-Strasse 73 Luckenwalde" (the villa from the street today),
a photograph of the facade about 1925 (Reiseland Brandenburg: villa in front, the tall hall with its clerestory and a
chimney behind it to the left), and "E-WERK und FLUXDOME" by Stefan Korte (the hall's west gable, with a small gabled
ridge turret and a separate brick coal tower beside it). The 1925 chimney does not show on the aerial and is not
drawn; nor is the coal tower, whose position is not established. Published: built 1913, four floors, over
10,000 m2 of floor in all, a turbine hall of 350 m2. Estimated from the photographs and the aerial: every height.
The villa: raised ground floor and two storeys to about 11 m eaves, a mansard to 16 m, the central pediment to 17 m.
The hall: eaves at 11 m, ridge at 21 m, turret to 26 m. Linking and side wings 8 to 10 m, north wing 13 m.

Frame: h.site(335.5) at the pin, which lies on the hall: `along` runs north-north-west along the row (the villa at
-40 m, the north wing ending at +28 m), `out` runs square to it toward east-north-east, in metres.
"""


def draw(h):
    s = h.site(335.5)
    part = h.part
    p = []
    # The mapped outline, way 148379909, in the frame.
    outline = s.ring([(-39.2, 3.4), (-39.2, -2.8), (-26.9, -2.8), (-26.9, 5.8), (-16.6, 5.8), (-16.5, -9.0),
                      (-11.2, -9.0), (-11.1, -14.5), (16.1, -14.4), (16.1, 4.4), (27.8, 4.4), (27.8, 15.3),
                      (7.9, 15.3), (7.9, 16.2), (-3.0, 16.2), (-3.0, 14.4), (-10.6, 14.4), (-10.6, 15.2),
                      (-14.3, 15.2), (-14.2, 14.2), (-26.8, 14.2), (-26.8, 15.2), (-39.2, 15.2), (-39.2, 9.0),
                      (-40.6, 9.0), (-40.6, 3.4)])

    # The villa at the street: mansard roof, a central risalit with its pediment toward the street.
    p.append(part(s.box(-39.2, -26.9, -2.8, 15.2), 0, 16, 5, 'mansard'))
    p.append(part(s.box(-40.6, -33.0, 3.4, 9.0), 0, 13))                       # entrance risalit
    p.append(part(s.box(-40.6, -36.0, 3.4, 9.0), 13, 17, 4, 'gabled'))           # its pediment gable
    p.append(part(s.box(-35.0, -33.5, 10.5, 11.5), 16, 18))                      # chimney stack

    # Linking wing behind the villa and the low annex in front of the hall.
    p.append(part(s.box(-26.9, -16.5, 5.8, 15.2), 0, 10, 3, 'hipped'))
    p.append(part(s.box(-16.6, -11.1, -9.0, 5.8), 0, 7, 2, 'hipped'))

    # The power hall: gable ends to west and east, the ridge across the row, a small gabled turret on it.
    p.append(part(s.box(-11.1, 16.1, -14.4, 14.4), 0, 21, 10, 'gabled'))
    p.append(part(s.box(-0.5, 5.5, -9.0, -4.5), 19, 26, 3, 'gabled'))
    # Lower side range on the street side of the hall.
    p.append(part(s.ring([(-14.3, 14.2), (7.9, 14.2), (7.9, 16.2), (-3.0, 16.2), (-3.0, 14.4), (-10.6, 14.4),
                          (-10.6, 15.2), (-14.3, 15.2)]), 0, 8))

    # North wing.
    p.append(part(s.box(16.1, 27.8, 4.4, 15.3), 0, 13, 4, 'hipped'))

    # Its mark: the villa's mansard with the pediment, the power hall's gable rising behind.
    mark = ['...........',
            '..#........',
            '.###...#...',
            '#####.###..',
            '#####.###..',
            '.#########.',
            '###########',
            '.#########.',
            '.##.###.##.',
            '.#########.',
            '.####.####.']
    # From Rudolf-Breitscheid-Strasse, looking north-north-west at the villa with the hall behind it.
    return {'o': [outline], 'p': p, 'v': 335.5, 'g': mark}
