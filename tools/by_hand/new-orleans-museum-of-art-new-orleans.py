"""New Orleans Museum of Art, City Park (Isaac Delgado Museum of Art: Samuel A. Marx for Lebenbaum and Marx, 1911;
additions by August Perez and Associates with Arthur Feitel, 1971, and Eskew Filson with Billes/Manning, 1993).

Measured: every roof height and wall line comes from the USGS laser survey of Greater New Orleans (2021, tile
w0780n3320), in metres above the road round the museum. The walls agree with OpenStreetMap's outline (way 325825515)
within about 1.5 m.
- The 1911 Delgado building stands in the middle of the front, 36 m wide: cornice at 13 m, a ring of pitched roofs to
  15.5 m, a small lantern on each corner, and the skylights of the Great Hall inside the ring. In front the recessed
  portico of six Ionic columns between two pavilions, on steps with an urn on either side.
- Plain concrete wings on both sides, lower than the old cornice: 10.8 m on the left, 9.8 m on the right, each with an
  11.8 m block at its end. Behind the left one a paved courtyard (the cafe), behind the right one a sloping glass roof.
- Behind, the big gallery block, 18.9 m, in stepped blocks of 13.7 m that follow the curve of Collins Diboll Circle, with
  the curved windows and the lower sign wall (7.5 m) in the middle of the rear.
Photographs (Wikimedia Commons: front, front corner, east side, courtyard, rear from the bridge) agree part by part.
Estimated: the depth of the portico (5.5 m) and the height of its columns (7.7 m, by proportion in the front view); the
lanterns are plain blocks without their statues. The sculpture garden is not drawn.
`along` runs north-east along the front; `out` runs south-east, out of the front towards Lelong Avenue. The portico's
steps begin at out = 27, the sign wall at the rear stands at out = -43.
"""

# The 13.7 m blocks at the rear, left and right of the middle.
REAR_L = [(-38.3, -1.7), (-38.3, -5.8), (-37.3, -5.8), (-37.3, -9.2), (-35.3, -9.2), (-35.3, -15.3), (-31.3, -15.3), (-31.3, -21.8),
          (-25.3, -21.8), (-25.3, -28.4), (-19.3, -28.4), (-19.3, -30.2), (-17.0, -32.2), (-14.0, -34.2), (-10.0, -36.0), (-4.5, -37.5),
          (-3.7, -37.3)]
REAR_R = [(16.0, -37.3), (17.5, -37.3), (21.0, -36.5), (25.0, -34.6), (28.5, -32.6), (31.0, -30.6), (31.0, -28.3), (37.3, -28.3),
          (37.3, -22.0), (42.9, -22.0), (42.9, -16.0), (46.9, -16.0), (46.9, -10.0), (49.8, -10.0), (49.8, -1.7)]
SIGN = [(-5.0, -36.2), (-5.0, -40.8), (-3.5, -42.0), (2.0, -43.0), (11.0, -43.0), (16.0, -42.0), (17.4, -40.8), (17.4, -36.2)]
END_L = [(-33.0, -1.7), (-33.0, 5.0), (-31.8, 5.0), (-31.8, 20.7), (-34.0, 21.9), (-37.5, 21.9), (-38.7, 19.0), (-40.0, 15.5), (-40.7, 10.0), (-40.0, 5.0),
         (-37.5, 5.0), (-37.5, -1.7)]
END_R = [(43.8, -1.7), (48.9, -1.7), (48.9, 5.4), (52.7, 5.4), (52.4, 12.0), (51.4, 17.5), (49.5, 21.5), (43.8, 21.0)]


def draw(h):
    s = h.site(38, 29.986434, -90.093434)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', falls=None):
        q = part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[5] = falls
        p.append(q)

    # The 1911 building: its body up to the cornice, the portico cut out of the front.
    p.append(part(s.ring([(-12.3, -1.7), (23.5, -1.7), (23.5, 27.2), (14.5, 27.2), (14.5, 21.0), (-3.0, 21.0), (-3.0, 27.2), (-12.3, 27.2)]), 0, 13.0))
    box(-3.0, 14.5, 21.0, 26.5, 0, 2.0)
    box(-3.0, 14.5, 21.0, 26.5, 9.7, 13.0)
    for i in range(6):
        p.append(part(s.circle(-2.2 + i * 3.18, 25.7, 0.6, 12), 2.0, 9.7))
    # The steps, and the two urns on their piers.
    box(-3.0, 14.5, 26.5, 27.8, 0, 2.0)
    box(-9.5, 21.0, 27.2, 28.8, 0, 1.6)
    box(-10.5, 22.0, 28.8, 30.8, 0, 1.25)
    for a in (-7.8, 19.0):
        box(a - 1.0, a + 1.0, 27.4, 29.4, 0, 3.2)
        p.append(part(s.circle(a, 28.4, 0.8, 12), 3.2, 5.1))
    # The ring of pitched roofs, the corner roofs with their lanterns, the Great Hall's skylights.
    box(-12.3, -2.3, 4, 21, 13.0, 15.6, 2.6, 'gabled')
    box(13.5, 23.5, 4, 21, 13.0, 15.6, 2.6, 'gabled')
    box(-4, 15.2, 19.7, 26.8, 13.0, 15.5, 2.5, 'gabled')
    box(-4, 15.2, -1.7, 5.2, 13.0, 15.3, 2.3, 'gabled')
    for a0, a1, c in ((-12.3, -3.0, -7.4), (14.3, 23.5, 18.9)):
        box(a0, a1, 18.0, 27.2, 13.0, 16.3, 3.3, 'pyramidal')
        box(c - 1.4, c + 1.4, 21.2, 23.9, 15.0, 17.0)
        box(a0, a1, -1.7, 6.2, 13.0, 16.1, 3.1, 'pyramidal')
        box(c - 1.4, c + 1.4, 1.0, 3.6, 15.0, 16.9)
    box(0, 11.2, 5.8, 20.3, 13.0, 14.5)
    for o in (5.8, 10.0, 14.0, 18.0):
        box(0.3, 11.0, o, o + 2.3, 14.5, 15.8)

    # The left wing, the courtyard behind it, the block at its end.
    box(-31.8, -12.3, 5.0, 19.2, 0, 10.8)
    box(-33.0, -12.3, -1.7, 5.0, 0, 2.5)
    p.append(part(s.ring(END_L), 0, 11.8))
    # The right wing with three boxes on its roof, the glass roof behind it, the block at its end.
    box(23.5, 43.8, 6.8, 19.2, 0, 9.8)
    box(29.2, 32.7, 9.9, 11.9, 9.8, 12.1)
    box(29.2, 32.7, 14.2, 15.4, 9.8, 12.1)
    box(35.0, 38.7, 8.4, 10.5, 9.8, 12.1)
    box(23.5, 43.8, -1.7, 6.8, 0, 12.1, 1.7, 'skillion', 128)
    p.append(part(s.ring(END_R), 0, 11.8))

    # The gallery block behind, its steps down to the circle and the middle of the rear.
    p.append(part(s.ring(REAR_L + [(-3.7, -28.5), (-16.3, -28.5), (-16.3, -8.7), (-19.3, -8.7), (-19.3, -1.7)]), 0, 13.7))
    p.append(part(s.ring(REAR_R + [(31.3, -1.7), (31.3, -13.0), (28.3, -13.0), (28.3, -28.5), (16.0, -28.5)]), 0, 13.7))
    box(-16.3, 28.3, -28.5, -7.4, 0, 18.9)
    p.append(part(s.ring([(-19.3, -8.7), (-16.3, -8.7), (-16.3, -7.4), (28.3, -7.4), (28.3, -13.0), (31.3, -13.0), (31.3, -1.7), (-19.3, -1.7)]), 0, 17.6))
    box(1.9, 9.6, -3.2, 0.9, 13.0, 18.1)
    box(-16.3, -3.7, -30.8, -28.5, 13.7, 17.0)
    box(16.0, 28.3, -30.8, -28.5, 13.7, 17.0)
    box(29.9, 37.3, -28.3, -13.5, 13.7, 18.9)
    box(-3.7, 16.0, -36.2, -28.5, 0, 12.3)
    p.append(part(s.ring(SIGN), 0, 7.5))

    outline = [s.ring(REAR_L[:-1] + [(-5.0, -37.5)] + SIGN[1:-1] + [(17.4, -37.3)] + REAR_R[2:] + [(48.9, -1.7)] + END_R[2:] + [
        (43.8, 19.2), (23.5, 19.2), (23.5, 27.2), (22.0, 27.2), (22.0, 30.8), (-10.5, 30.8), (-10.5, 27.2), (-12.3, 27.2), (-12.3, 19.2),
        (-31.8, 19.2)] + END_L[3:])]
    # Its mark: the attic, six columns between two pavilions, the steps.
    mark = ['...#####...',
            '###########',
            '#.........#',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '..#######..']
    # Seen from Lelong Avenue, looking north-west at the portico.
    return {'o': outline, 'p': p, 'v': 308, 'g': mark}
