"""CCA Lagos (Centre for Contemporary Art), 9 McEwen Street, Sabo, Yaba, Lagos: a flat-roofed concrete block of
offices and studios that the centre rented from its opening in December 2007 (its ground floor was once Picture Works,
the photo studio of J. D. 'Okhai Ojeikere's family). The centre bought it in 2022 with money from the Sotheby's benefit
auction. Greycave and Studio Contra redesigned it, and it reopened in February 2025 after three years of work.

Sources: OpenStreetMap's node for CCA Lagos (3631633696, the record's pin) and the building outline it stands in (way
358202140, tagged as a Lagos creative space), a plain rectangle of 14.5 by 30.1 m with its short side on McEwen Street;
the Esri satellite view; Contemporary And (2022), which calls the building five storeys and describes a staircase up to
the galleries and library on the third floor; Wikidata (Q59536269) puts the centre at 6.503424, 3.3786, inside the
same outline. The only view of the front found is the architects' rendering of the redesign (published by Contemporary
And and CCA Lagos), not a photograph, so no facade detail is drawn from it.

The satellite view shows a flat grey roof over the back of the plot, about 19 m deep across the full 14.5 m width, with
a small roof house (stair or lift head) near its middle. The front 11 m of the mapped outline is darker and level with
the street: read here as the forecourt that the rendering shows in front of the glazed ground floor. It is not drawn.
Published: the outline (as mapped) and the five storeys. Estimated: every height. The block is taken as 16 m
(a ground floor of 4.4 m and four more at 2.9 m each) and the roof house as 3 m above it, about 3.6 m
square, measured from the satellite view.

`along` runs east-north-east along the McEwen Street front of the mapped outline (bearing 69.5), from its west corner;
`out` runs south-south-east toward the street, so the plot lies between out = -30.3 (the back) and 0 (the street); the
block stands from out = -30.3 to -11.
"""


def draw(h):
    # The front west corner of the mapped outline (way 358202140).
    s = h.site(69.5, 6.5033182, 3.378543)
    part = h.part
    p = []
    # The block: five storeys under a flat roof, the full width of the plot, stacked a storey at a time (a tall
    # ground floor, then four at 2.9 m floor to floor) so the floors read.
    levels = [0.0, 4.4, 7.3, 10.2, 13.1, 16.0]
    for lo, hi in zip(levels, levels[1:]):
        p.append(part(s.box(0.0, 14.5, -30.3, -11.0), lo, hi))
    # The roof house (stair and lift head) seen on the satellite view.
    p.append(part(s.box(4.1, 7.7, -21.2, -17.6), 16.0, 19.0))
    mark = ['....###....',
            '....###....',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Looking north-north-west from McEwen Street at the front.
    return {'o': [s.box(0.0, 14.5, -30.3, -11.0)], 'p': p, 'v': 340, 'g': mark}
