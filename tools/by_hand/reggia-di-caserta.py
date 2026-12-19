"""Reggia di Caserta (Luigi Vanvitelli, from 1752; finished by Carlo Vanvitelli and others to 1845).

OpenStreetMap outlines the palace well (multipolygon 1555812, "Reggia di Caserta": the outer ring, way 24208194, and the
four courts) but stands it as one flat block of 42 m. Here the outer ring and the courts are kept, taken into this frame,
and the wings and roofs come from Esri aerial imagery (tiled pitched roofs on every wing, hipped at the four corners and
along the courts' cut corners, a small lantern where the two inner arms cross) and from a drone view of the garden front
on Wikimedia Commons ("Reggia di Caserta.cs.jpg": a long even front under an attic balustrade, a pediment over the
middle, the corner and middle bays standing slightly forward, the low roof and the lantern just showing above).
Published (Italian Wikipedia): 247 x 190 m, five storeys over a basement, 41 to 42 m high; four courts of 74 x 52 m with
their corners cut at 45 degrees; a lantern at the crossing in place of the dome Vanvitelli drew, and the four corner
towers never built. Estimated: the walls to the top of the attic balustrade at 37 m, the ridges at 42 m (the published
height), the wings 26 to 30 m deep as the outline gives them, the pediments to 43 m and the lantern to 49 m.

`along` runs east along the main front on Piazza Carlo di Borbone (bearing 93.2); `out` runs square to it, south
towards the square, so the main front is at out = 92 and the garden front at out = -93 to -97; the west front is at
along = -122, the east at 123. The pin is at the crossing of the two inner arms, under the lantern.
"""


def draw(h):
    s = h.site(93.2)
    part = h.part
    p = []
    eave, ridge = 37.0, 42.0

    def box(a0, a1, o0, o1, top=ridge, roof=ridge - eave, shape='gabled', base=0):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The four corner blocks, under hipped roofs (the towers Vanvitelli drew for them were never built).
    box(-121.5, -88.6, -95.0, -65.6, shape='hipped')
    box(91.0, 122.2, -96.8, -65.6, shape='hipped')
    box(-122.0, -88.6, 66.0, 91.9, shape='hipped')
    box(91.0, 123.4, 66.0, 91.8, shape='hipped')
    # The outer wings between them: the garden front, the main front, and the recessed west and east fronts.
    box(-88.6, 91.0, -93.0, -65.6)
    box(-88.6, 91.0, 66.0, 91.9)
    box(-115.0, -88.6, -65.6, 66.0)
    box(91.0, 116.0, -65.6, 66.0)
    # The two inner arms that make the four courts, each in two halves either side of the crossing.
    box(-88.6, -12.5, -13.7, 14.0)
    box(14.8, 91.0, -13.7, 14.0)
    box(-12.5, 14.8, -65.6, -13.7)
    box(-12.5, 14.8, 14.0, 66.0)
    # The crossing under its hipped roof, and the lantern that stands in place of the dome.
    box(-12.5, 14.8, -13.7, 14.0, shape='hipped')
    lantern = s.ring([(1.2 + 4.5 * c, 0.2 + 4.5 * d) for c, d in
                      ((1, 0.41), (0.41, 1), (-0.41, 1), (-1, 0.41), (-1, -0.41), (-0.41, -1), (0.41, -1), (1, -0.41))])
    p.append(part(lantern, ridge - 1.0, 49.0, 3.0, 'dome'))
    # The middle bays of both fronts: the forward bay on the garden side, and a cross gable under each pediment.
    box(-9.5, 14.2, -96.6, -93.0, top=eave, roof=0, shape='')
    box(-10.5, 13.5, -96.6, -65.6, top=43.0, roof=6.0)
    box(-10.5, 13.5, 66.0, 91.9, top=43.0, roof=6.0)
    # The courts' corners, cut at 45 degrees: the building fills the triangles the boxes above leave open.
    c = 5.2
    for a0, a1, o0, o1 in ((-88.6, -12.5, -65.6, -13.7), (14.8, 91.0, -65.6, -13.7),
                           (-88.6, -12.5, 14.0, 66.0), (14.8, 91.0, 14.0, 66.0)):
        for a, o, da, do in ((a0, o0, 1, 1), (a1, o0, -1, 1), (a1, o1, -1, -1), (a0, o1, 1, -1)):
            p.append(part(s.ring([(a, o), (a + c * da, o), (a, o + c * do)]), 0, eave))

    # The ground it covers: OpenStreetMap's outer ring (way 24208194), in this frame.
    outer = [(-122.0, 66.9), (-114.4, 66.8), (-115.4, -66.9), (-121.0, -66.9), (-121.2, -92.4), (-114.6, -92.5),
             (-114.6, -95.0), (-91.7, -95.2), (-91.7, -92.0), (-9.5, -92.7), (-9.5, -96.5), (2.5, -96.6),
             (14.2, -96.7), (14.2, -93.1), (93.3, -93.7), (93.2, -96.7), (115.6, -96.9), (115.7, -92.8),
             (122.0, -92.8), (122.2, -67.9), (115.0, -67.8), (116.1, 65.6), (123.5, 65.7), (123.4, 91.8),
             (21.8, 91.7), (1.8, 91.9), (-11.4, 91.9), (-57.8, 91.9), (-93.5, 91.8), (-114.2, 91.8),
             (-119.2, 91.9), (-121.8, 91.9)]
    # Its mark: the main front, long and even, the pediment over the middle and the lantern above it.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '###########']
    # From Piazza Carlo di Borbone, looking north at the main front.
    return {'o': [s.ring(outer)], 'p': p, 'v': 3, 'g': mark}
