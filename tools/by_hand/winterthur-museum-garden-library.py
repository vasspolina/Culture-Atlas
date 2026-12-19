"""Winterthur Museum, Garden & Library, Winterthur, Delaware (house of 1839 to 1842 for the Bidermanns, re-roofed in
the French manner in 1884; enlarged for H. F. du Pont by Albert Ely Ives, 1929 to 1931; office wing 1957; Crowninshield
Research Building, James Ford Clapp Jr. of Shepley Bulfinch Richardson and Abbott, 1969; the Galleries, 1992).

OpenStreetMap outlines the whole connected complex as one way, "Winterthur Museum" (Q2585168), with no heights. The
outline is right: laid over Esri and Google aerial imagery it follows the roofs within a few metres, and in the frame
used here every edge of it runs square, so it is kept as it stands (copied below in metres). Heights are estimates,
from storey counts in photographs (the long west front of the Ives range, the conservatory end, the entrance court:
bigoldhouses.blogspot.com, March 2014, and Wikimedia Commons "Winterthur Museum Building Wide Angle") and from the
aerial views, which show the roofs: hipped red tile with dormers on the house, a big dark slate hip in the middle, a
flat white roof ringed by red tile slopes on the Galleries, a cross of red hips round lead flats on the research
building. Published figures are floor areas only (Wikipedia: house 8,973 m2, Galleries 3,250 m2, research building
6,360 m2) and that the Ives wing stands eight storeys at its downhill end; the map stands everything on flat ground,
so heights here are taken from the uphill, west side.

Which volume is which is read from the photographs and the plan: the conservatory and the 1884 roof at the north end
(off Port Royal Road), the long Ives range running south from it with the Port Royal entrance in its west front, the
tall office block projecting west at the south end of that front, the Galleries to the east, the research building
the cross to the south; the glazed entrance pavilion between them with its rounded east end on the court. The tower
by the research building is placed where the aerials show a small pyramidal roof.

`along` runs north by 8.5 degrees east, with the Ives range; `out` runs east-south-east, toward the Galleries. The
pin stands on the slate-roofed middle block (along 0, out 0).
"""
import math

# The mapped outline (way 478682748) in metres in the frame below, corner by corner.
OUTLINE = [(71.4, 20.6), (71.3, 12.5), (77.5, 12.5), (77.5, -3.5), (71.1, -3.5), (71.1, -14.3), (60.4, -14.3),
           (60.4, -4.9), (51.5, -4.9), (51.5, -2.4), (15.6, -2.4), (6.7, -11.3), (16.8, -21.5), (6.3, -31.9),
           (2.3, -27.8), (-15.1, -27.8), (-15.1, -20.2), (-32.0, -20.1), (-32.1, -26.3), (-42.0, -26.3),
           (-42.1, -33.3), (-48.5, -33.2), (-48.5, -38.9), (-57.7, -38.8), (-57.6, -17.8), (-72.6, -17.7),
           (-72.6, -16.4), (-77.4, -16.3), (-77.4, -6.3), (-73.1, -6.3), (-73.0, -0.3), (-57.5, -0.4),
           (-57.3, 15.1), (-55.9, 15.1), (-55.9, 18.7), (-47.6, 18.6), (-47.6, 13.7), (-40.4, 13.7), (-40.5, 0.8),
           (-31.6, 0.7), (-29.0, 3.7), (-26.7, 5.0), (-22.8, 5.3), (-19.5, 4.7), (-17.7, 2.3), (-17.7, 27.6),
           (-15.2, 27.6), (-15.2, 49.0), (-17.2, 49.0), (-17.1, 101.0), (11.1, 100.9), (11.1, 47.9), (-4.1, 47.9),
           (-4.1, 28.2), (11.9, 28.2), (11.9, 12.8), (57.4, 12.8), (57.4, 20.6)]


def draw(h):
    s = h.site(8.5)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # North end: the old house under its 1884 French hip with dormers, its lower west wing, and the conservatory.
    box(57.4, 71.3, -4.9, 20.6, 0, 21.0, 8.0, 'hipped')
    box(60.4, 71.1, -14.3, -4.9, 0, 16.0, 5.0, 'hipped')
    box(71.1, 77.5, -3.5, 12.5, 0, 6.5)
    # Ives's range of 1929-31: four storeys and a dormered attic on the west front, a hipped roof round a lead flat.
    box(15.6, 57.4, -2.4, 12.8, 0, 22.0, 6.0, 'hipped')
    box(51.5, 57.4, -4.9, -2.4, 0, 16.0)
    # The office block projecting west at the south end of that front, five storeys under a low hip; its cut corner.
    box(-15.1, 6.5, -27.8, -2.4, 0, 22.0, 3.0, 'hipped')
    p.append(part(s.ring([(15.6, -2.4), (6.7, -11.3), (16.8, -21.5), (6.3, -31.9), (2.3, -27.8), (2.3, -2.4)]),
                  0, 20.0, 2.0, 'hipped'))
    # The middle block under the big slate hip, and the lower red-roofed range along its south side.
    box(-13.0, 11.9, -2.4, 28.2, 0, 25.0, 8.0, 'hipped')
    box(-17.7, -13.0, 2.3, 27.6, 0, 13.0, 3.0, 'hipped')
    # The low link east to the Galleries.
    box(-15.2, -4.1, 28.2, 47.9, 0, 9.0, 3.0, 'gabled')
    # The Galleries (1992): two storeys, red tile slopes round a flat white roof, a raised lantern in the middle.
    box(-17.1, 11.1, 47.9, 101.0, 0, 14.0, 4.0, 'mansard')
    box(-6.0, 4.0, 60.0, 88.0, 14.0, 16.5)
    # The glazed entrance pavilion between house and research building, two glass hips, a cupola, the round east end.
    box(-32.0, -15.1, -27.8, -12.0, 0, 12.0, 4.0, 'hipped')
    box(-32.0, -15.1, -12.0, 0.7, 0, 12.0, 4.0, 'hipped')
    p.append(part(s.circle(-24.5, -15.0, 2.5, 16), 12.0, 15.5, 2.0, 'dome'))
    p.append(part(s.ring([(-24.6 + 7.0 * math.cos(math.pi * i / 12), 0.7 + 4.6 * math.sin(math.pi * i / 12))
                          for i in range(13)]), 0, 8.0))
    # The Crowninshield Research Building (1969): a cross of hipped ranges, the tower at its north-east corner.
    box(-57.6, -40.5, -33.2, 13.7, 0, 15.0, 5.0, 'hipped')
    box(-57.7, -48.5, -38.9, -33.2, 0, 13.0, 4.0, 'hipped')
    box(-55.9, -47.6, 13.7, 18.7, 0, 13.0, 4.0, 'hipped')
    box(-42.0, -32.0, -26.3, -20.1, 0, 12.0, 4.0, 'hipped')
    box(-77.4, -32.0, -17.8, -0.3, 0, 15.0, 5.0, 'hipped')
    box(-38.5, -32.0, -6.0, 0.5, 0, 20.0, 4.0, 'pyramidal')
    # Its mark: the long west front, chimneys over a dormered hip, four storeys, the Port Royal door.
    mark = ['.#...#...#.',
            '.#########.',
            '##.#.#.#.##',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '###########']
    # Seen from the drive on the west, looking east-south-east at the Ives front.
    return {'o': [s.ring(OUTLINE)], 'p': p, 'v': 98, 'g': mark}
