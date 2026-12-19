"""Glyndebourne, near Lewes: the opera house (Michael and Patty Hopkins, opened 28 May 1994) and the house beside it
(a Tudor manor refaced in a Jacobethan style by Ewan Christian, 1876).

The record's pin sits on the house, which OpenStreetMap names "Glyndebourne"; the festival plays in the opera house
just north-east of it, so both are drawn. Sources: the Hopkins project page (an oval plan with shallow pitched roofs and
a central fly tower; a circular brick drum with a shallow conical lead roof; three tiers of foyers and arcades round it;
1,200 seats; sunk about 10 m into the slope), the Wikipedia article (a stage house over 18 m high), Esri satellite
imagery, and Wikimedia Commons photographs: the house from the drive (Oast House Archive, geograph 1834990), the garden
front ("Glyndebourne - East Sussex.jpg", "Glyndebourne 1.jpg", "Glyndebourne 2.jpg"), the opera house from the garden
("Glyndebourne 4.jpg", "Glyndebourne Opera House (September 2017).jpg") and its arcades ("Glyndebourne opera house
2007.jpg"). Plan sizes are measured on the satellite image and agree with OpenStreetMap's outline, whose north-west
end is kept: the oval about 84 m by 60 m, the drum about 39 m across, the fly tower about 24 m by 18 m. Every height is
an estimate from the photographs: the outer foyer ring 10.5 m, the drum 14.5 m with its cone to 18 m, the fly tower
24 m with its open crown of lattice trusses to 27 m; the house 10.5 m to the eaves with roofs to 16 to 17.5 m.

Opera house: `along` runs south-east along the oval's long axis, from the backstage end to the auditorium; `out` runs
south-west, towards the house; the drum's middle is at along 0, out 2. House: `along` runs north-east along the
garden front, which faces south-east at out = 21; `out` runs south-east.
"""


def draw(h):
    part = h.part
    t = h.site(117, 50.878151, 0.064164)       # opera house
    s = h.site(46, 50.8778, 0.0635)            # house, at the pin
    p = []
    # The oval: foyers and back-of-house on three levels, to the eaves of the lead roof.
    oval = [(11.3, 21.6), (0.6, 27.9), (-9.4, 28.0), (-43.0, 20.4), (-52.1, 16.6), (-57.9, 9.4), (-61.7, 1.0),
            (-60.9, -9.1), (-58.4, -17.6), (-53.8, -23.4), (-46.4, -28.6), (-33.8, -29.7), (-15.0, -28.5),
            (4.7, -21.4), (11.7, -17.5), (19.0, -9.2), (21.5, -4.5), (23.0, 1.0), (22.9, 6.9), (18.6, 15.0)]
    p.append(part(t.ring(oval), 0, 10.5))
    # The shallow roof stepping up towards the drum and the fly tower.
    inner = [(-20 + (a + 20) * 0.8, -1 + (o + 1) * 0.8) for a, o in oval]
    p.append(part(t.ring(inner), 10.5, 12.5))
    # The auditorium drum, brick, under its shallow lead cone.
    p.append(part(t.circle(0, 2, 19.5), 0, 18.0, 3.5, 'cone'))
    # The fly tower, lead-clad, over the stage on the drum's north-west side.
    p.append(part(t.box(-35, -11, -10, 8), 0, 24.0))
    # Its crown: an open frame of lattice trusses, drawn as its edge beams and two cross beams.
    for a0, a1, o0, o1 in ((-35, -11, -10, -9.2), (-35, -11, 7.2, 8), (-35, -34.2, -10, 8), (-11.8, -11, -10, 8),
                           (-27.4, -26.6, -10, 8), (-19.4, -18.6, -10, 8)):
        p.append(part(t.box(a0, a1, o0, o1), 24.0, 27.0))
    # The white fabric canopy over the main foyer, outside the drum on the south.
    p.append(part(t.arc(0, 2, 21.5, 26.5, 20, 75, 12), 0, 6.0))

    # The house. Its ground floor plan as OpenStreetMap maps it: the main block, and the lower range running on
    # north-east towards the opera house.
    main = [(-17.3, -14.7), (7.5, -14.8), (9.9, 11.8), (10.0, 20.8), (-16.8, 20.6), (-21.3, -4.1), (-16.7, -5.0)]
    p.append(part(s.ring(main), 0, 10.5))
    p.append(part(s.box(10.0, 32.5, 11.6, 20.8), 0, 9.0))
    p.append(part(s.box(10.0, 32.5, 11.6, 20.8), 9.0, 13.0, 4.0, 'hipped'))
    # Its roofs: the garden range, two ranges behind it, and a cross gable on the garden front.
    p.append(part(s.box(-17, 9.5, 8.5, 20.7), 10.5, 16.5, 6.0, 'gabled'))
    p.append(part(s.box(-17, 8.5, -3.5, 8.5), 10.5, 15.5, 5.0, 'gabled'))
    p.append(part(s.box(-17, 7.5, -14.7, -3.5), 10.5, 15.5, 5.0, 'gabled'))
    p.append(part(s.box(-2.5, 5.0, 6.0, 20.7), 10.5, 17.5, 7.0, 'gabled'))

    outline = [t.ring(oval), s.ring(main), s.box(10.0, 32.5, 11.6, 20.8)]
    # Its mark: the fly tower with its truss crown above the drum's cone and the arcaded oval.
    mark = ['....#####..',
            '....#.#.#..',
            '....#####..',
            '..#.#####..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the gardens to the south-east, as in the photographs: the house's garden front, the opera house beyond.
    return {'o': outline, 'p': p, 'v': 320, 'g': mark}
