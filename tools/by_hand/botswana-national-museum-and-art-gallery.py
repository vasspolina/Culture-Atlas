"""Botswana National Museum and Art Gallery, Independence Avenue, Gaborone (opened 1968; permanent galleries and
reception refurbished from 2020 to designs by HL&L Architects, with a second phase that added a gallery floor).

The museum is a low complex of single-storey ranges round a courtyard with reconstructed huts. Its entrance is a
small octagonal pavilion under a pyramid roof with a louvred lantern and an overhanging cap. A flat canopy on thin
posts runs in front of it, facing the forecourt and car park on the west. North-west of the entrance stands a larger
irregular octagon, also with a lantern. To the south the west range has been rebuilt as a two-storey gallery. It is
wider than the old range and is wrapped on the forecourt side in a perforated metal screen. The screen curves over at
the top, and the end wall shows the roof falling from there to a lower eave on the courtyard side. Behind these lie a
middle block, a long north range, an east range under a row of small gabled roofs, and a cross range and offices on
the south.

Sources: three photographs on Wikimedia Commons ("Gaborone National Museum 20200211.jpg", the entrance before the
refurbishment; "Botswana National Museum.jpg", the entrance and the north-west octagon after it; "Architecture at the
Botswana National Museum.jpg", the screened gallery's north end and west face from the forecourt). Also the Google
satellite view, which shows the rebuilt west range, and the older Esri view, which shows the old one, narrower and
under a row of roofs. OpenStreetMap's outline (way 93259552) is right for the north range, the north-west octagon and
the east range. It still has the old, narrower west range, takes in the planted strip north of the middle block, and
leaves out the entrance canopy. So the outline here is redrawn from the Google view.

Published: nothing beyond the extra gallery floor. Estimated: every plan dimension, measured on the Google satellite
view (about 0.27 m a pixel), and every height, from the photographs scaled by people and doors. The screened gallery
is about 24.5 by 68 m, 10.6 m high at the screen, its roof falling to about 7 m on the courtyard side. The entrance
octagon is about 21 m across, its eaves about 4.5 m high, the roof 7 m and the lantern cap 8.9 m. The north-west
octagon is about 27 m across, 5.5 m at the eaves and 9.2 m at its lantern. The single-storey ranges are 4 to 5.6 m.

The record's pin (-24.657, 25.919) lies on the street west of the museum, about 40 m from the gallery's west face.
The complex centres at about -24.65681, 25.91967.

Frame: `along` runs north, `out` runs east, both from -24.656722, 25.91967, about the middle of the complex's
north half. The gallery's screen stands at out = -26.2, the entrance octagon's middle at along 26, out -16.
"""

ORIGIN = (-24.656722, 25.91967)


def draw(h):
    s = h.site(0, *ORIGIN)
    part = h.part
    p = []

    def ring(pts):
        """A ring from points given as (east, north) in metres."""
        return s.ring([(n, e) for e, n in pts])

    def box(e0, e1, n0, n1):
        return s.box(n0, n1, e0, e1)

    # The entrance octagon: flat sides square to the compass, its walls, its pyramid roof, the louvred lantern and the
    # overhanging cap.
    ce, cn, ap = -16.0, 26.0, 10.5
    d = ap * 0.4142
    octagon = [(ce + ap, cn - d), (ce + ap, cn + d), (ce + d, cn + ap), (ce - d, cn + ap),
               (ce - ap, cn + d), (ce - ap, cn - d), (ce - d, cn - ap), (ce + d, cn - ap)]
    p.append(part(ring(octagon), 0, 7.0, 2.5, 'pyramidal'))
    p.append(part(box(ce - 3, ce + 3, cn - 3, cn + 3), 6.0, 8.2))
    p.append(part(box(ce - 4.2, ce + 4.2, cn - 4.2, cn + 4.2), 8.2, 8.9, 0.7, 'pyramidal'))
    # The canopy along the forecourt, from the north-west octagon to the gallery's north end.
    p.append(part(box(-31.0, -26.5, 11.0, 30.0), 2.7, 3.1))

    # The north-west octagon: an irregular ring of walls, a low pyramid roof and a long lantern on the diagonal.
    nw = [(-42.0, 52.0), (-37.0, 55.1), (-26.8, 54.2), (-20.7, 48.0), (-18.0, 41.3), (-20.0, 35.8), (-27.5, 29.1),
          (-36.3, 27.4), (-41.1, 31.1), (-45.4, 46.0)]
    p.append(part(ring(nw), 0, 7.8, 2.3, 'pyramidal'))
    mid = s.at(39.6, -32.0)
    lantern = h.site(135, mid[1], mid[0])
    p.append(part(lantern.box(-6.5, 6.5, -2.3, 2.3), 6.8, 9.2))

    # The screened gallery (the rebuilt west range): strips across it, highest at the screen on the forecourt side,
    # falling to the courtyard eave.
    for e0, e1, top in ((-26.2, -24.6, 10.6), (-24.6, -21.0, 10.3), (-21.0, -16.0, 9.6), (-16.0, -11.0, 8.7),
                        (-11.0, -7.8, 7.8), (-7.8, -1.7, 7.0)):
        p.append(part(box(e0, e1, -56.4, 11.4), 0, top))

    # The middle block, the north range and the low link to the east range.
    p.append(part(box(-5.5, 30.8, 16.8, 36.5), 0, 5.2))
    p.append(part(box(-17.3, 48.0, 43.5, 57.3), 0, 5.6, 1.2, 'gabled'))
    p.append(part(box(30.8, 39.0, 16.8, 43.5), 0, 4.0))

    # The east range: one storey under six small gabled roofs, their ridges running east and west.
    p.append(part(box(33.5, 52.0, -20.3, 23.8), 0, 3.8))
    n0, n1 = -20.3, 23.8
    for i in range(6):
        a = n0 + (n1 - n0) * i / 6
        b = n0 + (n1 - n0) * (i + 1) / 6
        p.append(part(box(33.5, 52.0, a, b), 3.8, 5.6, 1.8, 'gabled'))

    # The south: the cross range behind the gallery, the low block below it and the offices on the courtyard's
    # south-east corner.
    p.append(part(box(-35.7, 15.9, -72.0, -56.4), 0, 5.0))
    p.append(part(box(-1.7, 30.2, -78.0, -66.0), 0, 4.2))
    p.append(part(box(15.9, 30.8, -66.6, -50.3), 0, 4.5))

    outline = [(-42.0, 52.0), (-37.0, 55.1), (-26.8, 54.2), (-20.7, 48.0), (-17.3, 46.0), (-17.3, 57.3), (48.0, 57.3),
               (48.0, 43.5), (39.0, 43.5), (39.0, 23.8), (52.0, 23.8), (52.0, -20.3), (33.5, -20.3), (33.5, 16.8),
               (-5.5, 16.8), (-1.7, 11.4), (-1.7, -50.3), (30.8, -50.3), (30.8, -66.0), (30.2, -66.0),
               (30.2, -78.0), (-1.7, -78.0), (-1.7, -72.0), (-35.7, -72.0), (-35.7, -56.4), (-26.2, -56.4),
               (-26.2, 11.0), (-31.0, 11.0), (-31.0, 27.6), (-36.3, 27.4), (-41.1, 31.1), (-45.4, 46.0)]

    # Its mark: the entrance octagon with its lantern and cap, the canopy posts below, and the screened gallery
    # rising to the right with its curved top.
    mark = ['.......###.',
            '...###.####',
            '....#..####',
            '..#########',
            '.##########',
            '###########',
            '#.#.#..####',
            '#.#.#..####',
            '###########']
    # From the forecourt, looking east-south-east at the entrance and the gallery's screen.
    return {'o': [ring(outline)], 'p': p, 'v': 100, 'g': mark}
