"""Villa Tugendhat, Cernopolni 45, Brno-Cerna Pole (Ludwig Mies van der Rohe with Lilly Reich, built 1929 to 1930 for
Grete and Fritz Tugendhat; restored 2010 to 2012; UNESCO World Heritage 2001).

A flat-roofed white villa on a slope falling south-west from Cernopolni street toward the garden and the view of
Spilberk castle. From the street it shows one low storey: the garage and chauffeur's flat at the north-west end, a
covered forecourt with the half-round milk-glass wall of the entrance and a passage through to the upper terrace, and
the bedroom wing to the south-east with a taller box on its roof by the street. From the garden it shows three
storeys: a plinth with the service basement, the main living floor glazed across its whole south-west face (with the
winter garden at the south-east end), a deep white slab band, and above it the bedroom floor set back behind the upper
terrace. The middle of the upper floor (the children's rooms) stands forward near the slab's edge; to the south-east
it steps back behind a wide terrace. North-west of the living room a garden terrace at living-floor level, partly
under the slab, has stairs down to the lawn.

Sources: OpenStreetMap way 50555386 "Vila Tugendhat" (from the Czech cadastre, RUIAN 19119623; flat roof, two levels,
no heights), whose outline is the walls of the whole house and agrees with the CUZK orthophoto to 1 to 2 m; the
orthophoto (WMS ags.cuzk.cz), rectified to this frame, for which parts of the roof are the upper floor and which the
terrace. Photographs seen: Wikimedia Commons "Vila Tugendhat exterior Dvorak2" (the garden front), "Vila Tugendhat
exterior Dvorak3" (the covered forecourt and passage), "Brno, Cerna Pole, Cernopolni, vila Tugendhat (01)" and "(03)"
(the street side), and the four photographs of the museum model "Villa Tugendhat Brno Brunn Bauhaus classic modern
model ... MD284" (south, south-east, street and west views). The villa's own site and Wikipedia give the three
storeys, the south-west orientation, the uses of each floor and columns about 5 m apart, but no dimensions.
Estimated: every height, from the photographs scaled by the storeys and the garage door. The model stands on one
ground level, the garden terrace in front of the plinth: plinth 2.2 m, living floor to 5.4 m, slab band to 5.9 m with
a 0.6 m parapet on the terrace, bedroom floor roof 9.4 m, garage block 9.6 m, the roof box 10.8 m. The street is at
the upper floor's level (about 5.9 m here), so from the street side the model stands a storey and a half too tall.
The cadastral outline leaves out the canopy's overhang over the forecourt (about 2.4 m, seen on the orthophoto).

Frame: h.site(137) at the record's pin, which lies on the living floor: `along` runs south-east along the garden front
(bearing 137), from the garage end toward the winter garden; `out` runs south-west (bearing 227), from the street
toward the garden. The garden face of the living floor is at out = 9.9.
"""

BEARING = 137

# The cadastral outline (OpenStreetMap way 50555386), [lon, lat].
OUTLINE = [[16.6160207, 49.2073583], [16.6160824, 49.2073136], [16.6160366, 49.2072862], [16.6160126, 49.2072718],
           [16.6160406, 49.207252], [16.6161821, 49.207152], [16.6162051, 49.2071648], [16.6163124, 49.2070883],
           [16.6161407, 49.2069843], [16.6159182, 49.207141], [16.6159709, 49.2071722], [16.6158551, 49.2072572],
           [16.6160207, 49.2073583]]

PLINTH, LIVING, SLAB, PARAPET, UPPER, GARAGE, BOX = 2.2, 5.4, 5.9, 6.5, 9.4, 9.6, 10.8


def draw(h):
    import math
    s = h.site(BEARING)
    part = h.part
    p = []

    # Main block: plinth and living floor (garden face at out 9.9; the glass and plinth stand 0.3 m back under the
    # slab), the slab band over it.
    p.append(part(s.box(-4.9, 18.7, -5.1, 9.6), 0, PLINTH))
    p.append(part(s.box(-4.9, 18.7, -5.1, 9.6), PLINTH, LIVING))
    p.append(part(s.box(-4.9, 19.0, -5.1, 9.9), LIVING, SLAB))
    # North-west service wing (kitchen and staff rooms over the basement), and the ground under the garage.
    p.append(part(s.box(-17.5, -4.9, -5.1, 4.4), 0, SLAB))
    p.append(part(s.box(-17.5, -10.8, -12.2, -5.1), 0, SLAB))
    # The garden terrace at living-floor level north-west of the living room, on its retaining walls; the slab runs
    # on over its south-east half, open underneath.
    p.append(part(s.box(-17.5, -4.9, 4.4, 9.9), 0, PLINTH))
    p.append(part(s.box(-10.8, -4.9, 4.4, 9.9), LIVING, SLAB))
    # Three flights of the garden stair, down from the terrace toward the lawn.
    for i, (a0, a1) in enumerate(((-17.5, -15.5), (-15.5, -13.5), (-13.5, -11.5))):
        p.append(part(s.box(a0, a1, 9.9, 12.5), 0, PLINTH * (3 - i) / 4))

    # Parapet of the upper terrace along the garden front, the south-east end and the north-west end.
    p.append(part(s.box(-10.8, 19.0, 9.5, 9.9), SLAB, PARAPET))
    p.append(part(s.box(18.6, 19.0, 3.0, 9.5), SLAB, PARAPET))
    p.append(part(s.box(-10.8, -10.4, 4.4, 9.5), SLAB, PARAPET))

    # Upper floor. The garage and the chauffeur's flat behind it, at the north-west end on the street.
    p.append(part(s.box(-17.5, -10.8, -12.2, 4.4), SLAB, GARAGE))
    # The entrance hall, the children's rooms standing forward toward the garden, and the parents' wing stepped back
    # behind the wide south-east terrace.
    p.append(part(s.box(-7.5, -4.9, -5.1, 4.4), SLAB, UPPER))
    p.append(part(s.box(-4.9, 7.5, -5.1, 7.5), SLAB, UPPER))
    p.append(part(s.box(7.5, 19.0, -7.3, 3.0), SLAB, UPPER))
    # The taller box on the roof where the parents' wing meets the forecourt.
    p.append(part(s.box(7.3, 9.8, -7.3, -4.3), UPPER, BOX))
    # The canopy over the forecourt and the passage through to the upper terrace, open underneath.
    p.append(part(s.box(-10.8, 7.5, -7.5, -5.1), UPPER - 0.5, UPPER))
    p.append(part(s.box(-10.8, -7.5, -5.1, 4.4), UPPER - 0.5, UPPER))
    # The half-round milk-glass wall of the entrance, under the canopy.
    r, c = 2.2, (-4.2, -5.1)
    half = [(c[0] + r * math.cos(math.radians(t)), c[1] + r * math.sin(math.radians(t))) for t in range(180, 361, 15)]
    p.append(part(s.ring(half), SLAB, UPPER - 0.5))
    # Two steel columns of the canopy (cross-section shown as 0.3 m).
    for a in (-1.0, 4.0):
        p.append(part(s.box(a - 0.15, a + 0.15, -7.3, -7.0), SLAB, UPPER - 0.5))

    g = [
        '.######....',
        '.#.#.#.#...',
        '###########',
        '#...#...#.#',
        '#...#...#.#',
        '###########',
        '...########',
    ]
    return {'o': [OUTLINE], 'p': p, 'v': 35, 'g': g}
