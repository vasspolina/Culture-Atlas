"""Modern Art Museum of Fort Worth, 3200 Darnell Street, Fort Worth (Tadao Ando, opened 14 December 2002).

Five long flat-roofed pavilions, each a concrete box inside a glass skin under a thin concrete roof slab, laid side by
side in an L: the three northern ones, about 63 m long, run east into a reflecting pond, their roofs reaching out over
the water on Y-shaped columns; the two southern ones run about 124 m to the east, past a half-round pavilion and two
white tent canopies on the pond's south shore. The entrance is on the south, from the car park.

Sources: the Wikipedia article (Ando; opened 2002; 53,000 sq ft of galleries; pavilions set in a reflecting pond),
Domus 2003 and the museum's pages (five Y-shaped columns 40 ft / 12 m high carry the roof slabs; 40 ft glass walls),
OpenStreetMap way 141506526 (named, but a rough nine-corner block: not used for the outline), and Esri aerial imagery
at 0.25 m, from which every plan position is taken: the five roof slabs (17.5 to 18.1 m wide, 1.9 m light slots
between), the half-round pavilion, the canopies and the entrance canopy.

Published: the 12 m (40 ft) columns and glass walls. Estimated: the roof slab 0.8 m thick on top of them (top 13.0 m);
the glass skin set 1 m in from the slab edges along the sides and 6 m back from the pond ends, where the Y columns
stand; the half-round pavilion 6 m, the tents 4.5 m, the entrance canopy 4.5 m. The low walled lawn and plant yard
west of the pavilions are left out.

`along` runs north, `out` runs east, both metres from the record's pin, which stands on the second pavilion from the
north.
"""

PX = 0.2511                 # metres per aerial pixel
PIN = (619.16, 596.28)      # the pin in aerial pixels


def draw(h):
    s = h.site(0)
    part = h.part
    p = []

    def m(x, y):
        """Aerial pixel to (along = north, out = east) in metres."""
        return (-(y - PIN[1]) * PX, (x - PIN[0]) * PX)

    def box(x0, x1, y0, y1):
        a0, o0 = m(x0, y1)
        a1, o1 = m(x1, y0)
        return s.box(a0, a1, o0, o1), (a0, a1, o0, o1)

    # The five roof slabs, north to south, in aerial pixels (west, east, north, south).
    slabs = [(476.5, 729.0, 488.5, 558.5), (476.0, 728.0, 566.0, 636.5), (475.0, 727.0, 645.0, 715.0),
             (473.5, 966.0, 723.0, 795.0), (472.0, 966.0, 801.0, 872.5)]
    glass, top = 12.2, 13.0
    bodies = []
    for i, (x0, x1, y0, y1) in enumerate(slabs):
        ring, (a0, a1, o0, o1) = box(x0, x1, y0, y1)
        p.append(part(ring, glass, top))                                   # the roof slab
        # The glass skin with its concrete box, in from the slab's edges; the pond ends stand back under the slab.
        b = (a0 + 1.0, a1 - 1.0, o0 + 1.0, o1 - 6.0)
        p.append(part(s.box(*b), 0, glass))
        bodies.append(b)
        # The Y column under the overhang at the east end: a stem and two arms opening to the slab.
        am, oc = (a0 + a1) / 2, o1 - 2.5
        p.append(part(s.box(am - 0.6, am + 0.6, oc - 0.6, oc + 0.6), 0, 6.5))
        p.append(part(s.box(am - 2.4, am - 0.4, oc - 0.5, oc + 0.5), 6.5, glass))
        p.append(part(s.box(am + 0.4, am + 2.4, oc - 0.5, oc + 0.5), 6.5, glass))
        p.append(part(s.box(am - 1.0, am + 1.0, oc - 0.6, oc + 0.6), 6.5, 8.5))

    # The half-round pavilion on the pond's south shore, its curve to the northwest, flat side east.
    ca, co = m(874.0, 700.0)
    half = s.arc(ca, co, 0.01, 10.5, 180, 360, 18)
    p.append(part(half, 0, 6.0))
    # The two white tent canopies beside it.
    for x0 in (850.0, 878.0):
        ring, _ = box(x0, x0 + 24.0, 664.0, 690.0)
        p.append(part(ring, 0, 4.5, 1.5, 'pyramidal'))
    # The entrance canopy on the south front.
    ring, _ = box(692.0, 751.0, 872.5, 915.0)
    p.append(part(ring, 3.8, 4.5))

    # The ground covered: the five glass bodies and the half-round pavilion.
    o = [s.box(*b) for b in bodies] + [half]
    # Its mark: a pavilion end over the pond, the roof slab on a Y column.
    mark = ['###########',
            '.##.....##.',
            '..##...##..',
            '...##.##...',
            '....###....',
            '.....#.....',
            '.....#.....',
            '.....#.....',
            '#.#.#.#.#.#']
    # Seen from across the pond to the northeast, as in the photographs: the three pavilion ends over the water.
    return {'o': o, 'p': p, 'v': 235, 'g': mark}
