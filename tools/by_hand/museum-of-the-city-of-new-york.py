"""Museum of the City of New York, 1220 Fifth Avenue (Joseph H. Freedlander, 1929-32; rear pavilion Polshek Partnership, 2008).

A neo-Georgian U of red brick and marble that fills the Fifth Avenue frontage from 103rd to 104th Street. Sources:
OpenStreetMap's outline (way 271220752, 60.5 m along the avenue, 47 m deep, height 29.1 m), which matches the aerial
view (Esri World Imagery) corner for corner; Wikimedia Commons photographs from Fifth Avenue ("Museum of the City of
New York 1220 Fifth Avenue from west.jpg", "... from north.jpg", "Museum of the City of New York, May 2008.jpg", the
terrace and Fifth Avenue views of October 2025); e-architect and Architectural Record on the 2008 addition (a glass
pavilion of 3,000 sq ft in the rear yard, two terraces of 6,000 sq ft beside it, three levels with one below grade).
What the pictures show: a four-storey central block with a steep hipped slate roof and a chimney at each end, a shallow
marble portico of four columns and a pediment, two wings that run out to the avenue with pedimented gable ends, an
arcade along the inner face of each wing, and a raised forecourt behind a balustraded marble plinth.
Published: the outline, the 29.1 m height (taken as the central ridge), the pavilion's and terraces' areas.
Estimated from the photographs: plinth 2.5 m; the eaves of block and wings at 21.5 m (the wing cornices meet the
block's main cornice); wing ridges 26.5 m; portico columns from 7.5 m, entablature to 16.5 m, pediment to 21 m;
chimneys to 31 m; the pavilion 9.5 m and its roof plant to 11 m; the terraces at 3 m. The pavilion's place (along
21.5-47.5, out 33-44) and the block's depth (to out 29.6) are read from the aerial view.
`along` runs up Fifth Avenue from the corner of 103rd Street (bearing 28.6); `out` runs east, away from the avenue.
The avenue frontage is at out = 0, 103rd Street at along = 0, 104th Street at along = 60.5.
"""


def draw(h):
    s = h.site(28.6, 40.7923655, -73.9523222)
    part = h.part
    p = []
    # The wings, out to the avenue, gabled with the pediment on the Fifth Avenue end.
    for a0, a1 in ((0.0, 13.9), (46.7, 60.5)):
        p.append(part(s.box(a0, a1, 0, 27.3), 0, 26.5, 5.0, 'gabled'))
    # The arcades along the wings' inner faces, one storey over the forecourt.
    p.append(part(s.box(13.9, 16.4, 2.0, 15.6), 0, 7.5))
    p.append(part(s.box(44.2, 46.7, 2.0, 15.6), 0, 7.5))
    # The forecourt: a raised terrace behind the marble plinth, steps from the avenue.
    p.append(part(s.box(13.9, 46.7, 0, 15.6), 0, 2.5))
    # The central block, four storeys under a steep hipped slate roof, and its two chimneys.
    p.append(part(s.box(13.9, 46.7, 15.6, 29.6), 0, 28.5, 7.0, 'hipped'))
    p.append(part(s.box(14.0, 16.5, 21.6, 23.2), 21.5, 31.0))
    p.append(part(s.box(44.1, 46.6, 21.6, 23.2), 21.5, 31.0))
    # The portico: the marble ground storey, the four columns' zone and entablature, the pediment facing the avenue.
    p.append(part(s.box(23.9, 36.5, 13.0, 15.6), 0, 7.5))
    p.append(part(s.box(24.4, 36.0, 13.3, 15.6), 7.5, 16.5))
    q = part(s.box(23.9, 36.5, 13.0, 15.6), 16.5, 21.0, 4.5, 'gabled')
    q[6] = 1   # ridge square to the facade, the pediment's face to the avenue
    p.append(q)
    # Behind: the 2008 addition in the rear yard: a terrace level, the glass pavilion with plant on its roof,
    # and the link to the old block.
    p.append(part(s.box(0, 60.5, 27.3, 47.0), 0, 3.0))
    p.append(part(s.box(13.9, 46.7, 29.6, 33.2), 0, 9.5))
    p.append(part(s.box(46.7, 60.5, 27.3, 31.0), 0, 9.5))
    p.append(part(s.box(21.5, 47.5, 33.2, 44.0), 0, 9.5))
    p.append(part(s.box(26.0, 44.0, 35.0, 43.0), 9.5, 11.0))
    # The ground it covers, as OpenStreetMap outlines it (the forecourt left open).
    o = [(-73.9517692, 40.7927556), (-73.9517672, 40.7927584), (-73.9516926, 40.7927272), (-73.9516995, 40.7927177),
         (-73.9514937, 40.7926326), (-73.9518383, 40.7921694), (-73.9520427, 40.7922453), (-73.9520408, 40.7922479),
         (-73.9523222, 40.7923655), (-73.9522432, 40.7924747), (-73.9520816, 40.7924071), (-73.9520241, 40.7924866),
         (-73.9520513, 40.7924979), (-73.9520117, 40.7925552), (-73.9519793, 40.7925974), (-73.9519521, 40.792586),
         (-73.9518938, 40.7926666), (-73.9520554, 40.7927342), (-73.9519771, 40.7928425), (-73.9519687, 40.7928389)]
    o = [[round(x, 7), round(y, 7)] for x, y in o]
    # Its mark: the front from the avenue, the chimneys on the hipped roof, the portico's pediment and columns
    # between the two wings, on the plinth.
    mark = ['..#.....#..',
            '..#######..',
            '.#.#####.#.',
            '###..#..###',
            '###.###.###',
            '###.#.#.###',
            '###.#.#.###',
            '###.###.###',
            '###########']
    # Seen from Fifth Avenue, as in the photographs: the camera looks east-south-east into the forecourt.
    return {'o': [o + [o[0]]], 'p': p, 'v': 119, 'g': mark}
