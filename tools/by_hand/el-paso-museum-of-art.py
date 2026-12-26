"""El Paso Museum of Art, 1 Arts Festival Plaza: a bus station (Garland & Hilles, 1969) turned into the museum (Booth
Keirsey Mijares, 1997), as the Society of Architectural Historians' Archipedia gives it.

Plan: OpenStreetMap's outline (way 262818915), which an aerial photograph (Esri World Imagery) agrees with once the
lean of the roofs is taken off; the roofs' divisions, the plant yard and the glass roof are measured on that aerial.
Archipedia gives the entrance space wrapped round the corner of Santa Fe Street as thirty feet tall (9.1 m). The wall
on Santa Fe Street, 10.7 m, is estimated from a level photograph (flickr 29001116092), scaled by its door and by a
passer-by in another (flickr 33644877088). The porch on the plaza, a deep beam on square piers in front of a blue
wall, is drawn from a photograph in Digie, the city's archive (media 15049); the number of its
piers is a guess. The heights of the roofs behind are guesses
within a metre or two, from their shadows. The steel sunshade on stone piers that stands free in the plaza is left out.

The frame is true north: points are (metres east, metres north) of the site's point.
"""


def draw(h):
    s = h.site(90, 31.7585, -106.4901)
    part = h.part

    def ring(*pts):
        return s.ring([(e, -n) for e, n in pts])

    corner = [(-37.6, -28.5), (-35.8, -30.9), (-33.3, -32.7), (-30.6, -34.0), (-27.9, -34.8), (-25.2, -35.2), (-22.4, -35.1), (-9.8, -33.1)]
    # The wing on Santa Fe Street, with the plant yard open in its roof.
    yard = ring((-54.0, 20.0), (-41.5, 29.0), (-28.5, 11.5), (-39.0, 3.5))
    p = [[[ring((-69.2, 14.7), (-23.7, 49.3), (-16.0, 38.8), (-37.0, 24.0), (-26.5, 10.0), (-32.0, 1.5), (-47.0, -10.0), (-51.9, -9.9)), yard],
          0, 10.7, 0, '', None, 0],
         part(yard, 0, 8.2)]
    for e, n in ((-45.5, 20.5), (-40.0, 14.0), (-36.0, 19.0)):
        p.append(part(ring((e - 2, n - 2), (e + 2, n - 2), (e + 2, n + 2), (e - 2, n + 2)), 8.2, 10.0))
    # The long hall behind it, a little higher, and the wide flat roof of the galleries.
    p += [part(ring((-37.0, 24.0), (3.9, 52.6), (14.0, 41.1), (-26.5, 10.0)), 0, 11.6),
          part(ring((-26.5, 10.0), (14.0, 41.1), (15.9, 34.2), (22.9, -13.4), (-11.6, -18.9), (-36.0, -23.0), (-22.0, -11.5), (-32.0, 1.5)), 0, 9.6)]
    # The glass roof over the hall inside the street wall, and that wall running on to the corner.
    p += [part(ring((-47.0, -10.0), (-32.0, 1.5), (-22.0, -11.5), (-37.5, -22.5)), 0, 8.8),
          part(ring((-51.9, -9.9), (-50.6, -8.9), (-36.4, -27.5), (-37.6, -28.5)), 0, 10.7)]
    # The entrance space round the corner: a curved wall of glass and blue panels, drawn in under a deep curved roof.
    inner = [(-35.4, -27.2), (-33.8, -29.0), (-31.8, -30.4), (-29.6, -31.4), (-27.3, -32.0), (-25.0, -32.3), (-22.6, -32.2), (-12.6, -30.6)]
    p += [part(ring((-37.5, -22.5), *inner, (-13.8, -19.5), (-22.0, -11.5)), 0, 7.6),
          part(ring((-38.5, -23.5), *corner, (-11.4, -22.0), (-36.0, -23.0)), 7.6, 9.1)]
    # The porch on the plaza: the roof slab, the deep beam at its edge, six square piers standing a little above it.
    p += [part(ring((22.9, -13.4), (23.7, -18.7), (-11.1, -24.0), (-11.6, -18.9)), 8.2, 9.2),
          part(ring((23.5, -17.6), (23.7, -18.7), (-11.1, -24.0), (-11.2, -22.9)), 6.6, 9.4)]
    for i in range(6):
        e = -10.2 + i * 6.6
        n = -23.4 + (e + 11.1) * 5.3 / 34.8
        p.append(part(ring((e - 0.8, n - 0.9), (e + 0.8, n - 0.7), (e + 0.7, n + 0.9), (e - 0.9, n + 0.7)), 0, 9.8))
    outline = ring((23.7, -18.7), (-11.1, -24.0), *reversed(corner), (-51.9, -9.9), (-69.2, 14.7), (-23.7, 49.3), (-15.4, 38.0),
                   (4.1, 52.4), (14.0, 41.1), (15.9, 34.2), (23.1, -14.6))
    # Its mark: the porch on the plaza, a heavy beam on square piers, the doors behind.
    mark = ['#..#...#..#',
            '###########',
            '###########',
            '#..#...#..#',
            '#..#.#.#..#',
            '#..#.#.#..#',
            '#..#.#.#..#',
            '###########']
    # From the south, over the plaza, the curved corner on the left.
    return {'o': [outline], 'p': p, 'v': 15, 'g': mark}
