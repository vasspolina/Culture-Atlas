"""Kasubi Tombs, Kampala: Muzibu Azaala Mpanga, the great thatched house over the tombs of four kings of Buganda,
first built in 1882, burnt down in March 2010 and rebuilt in the old way (reed rings, wooden posts, thatch to the
ground); the restoration was declared finished in December 2025 and the site reopened in 2026.

The plan is OpenStreetMap's circle (the way tagged as the tombs), which fits the Esri aerial picture: about 31 m
across, the published outside diameter. The height is measured on photographs of the rebuilt house (CNN, Daily
Express Uganda, The East African) against that diameter: the cone of thatch stands about half as high as it is
wide, 15 m. The published 7.5 m is the height inside, under the reed ceiling, and the mapped height repeats it.
Only the great house is drawn, not the gatehouse or the small houses round the courtyard.
`along` runs east (bearing 90), `out` runs south; the doorway faces west-north-west, to the courtyard.
"""


def draw(h):
    s = h.site(90, 0.32917, 32.55333)
    ring = s.circle(-3.3, 4.3, 15.35, 36)
    p = [h.part(ring, 0, 15.0, 14.2, 'cone')]
    # The cone of thatch coming down to the ground, the low doorway in the middle.
    mark = ['.....#.....',
            '.....#.....',
            '....###....',
            '....###....',
            '...#####...',
            '...#####...',
            '..#######..',
            '..#######..',
            '.#########.',
            '.###...###.',
            '####...####']
    return {'o': [ring], 'p': p, 'v': 105, 'g': mark}
