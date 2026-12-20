"""Boros Collection (Sammlung Boros), in the Reichsbahnbunker Friedrichstrasse, Reinhardtstrasse 20, Berlin-Mitte
(air-raid shelter by Karl Bonatz, built 1942 to 1943; converted for the collection of Christian and Karen Boros, with a
glass penthouse on the roof by Realarchitektur, 2004 to 2008).

The bunker is a square block of reinforced concrete, symmetrical on all four sides, under a deep cornice of concrete
corbels; each side has a middle section standing about a metre forward of its corners, and in front of it a low
entrance porch with arched doorways (two entrances a side). On the roof stands the penthouse: a band of glass and
dark panels set back behind the cornice, with planted terraces around it, under a thin white roof slab that overhangs
it on every side.

Sources: OpenStreetMap (way 52085649, "Reichsbahnbunker Friedrichstrasse", height 18 m, and a roof part from 18 m for
the penthouse), German Wikipedia (18 m high, 1,000 m2, five storeys, symmetrical square plan, two entrances a side),
and two Wikimedia Commons photographs: "20220806 Bunker Berlin.jpg" and "Berlin, Mitte, Albrechtstrasse 24-25,
Bunker.jpg" (both from the street, showing two faces, the cornice, the porches and the penthouse slab).

Published: the height of 18 m. Plan positions are the mapped outline (good: square body about 31 m across, the middle
sections 1 m forward, porches 13 m wide and 3 m deep). Estimated from the photographs: the cornice band from 16 m,
the porches 5 m, the penthouse glass 3.6 m high, set back about 2 m behind the parapet, and its roof slab 0.8 m thick
on the mapped roof part.

`along` runs east-north-east (bearing 75), parallel to the north face on Reinhardtstrasse; `out` runs south-south-east.
The origin is the middle of the bunker; the pin stands on it.
"""

TOP = 18.0       # parapet (published)
CORNICE = 16.0   # foot of the corbelled cornice
PORCH = 5.0
GLASS = 21.6     # top of the penthouse glass
SLAB = 22.4      # top of the penthouse roof slab


def draw(h):
    s = h.site(75, 52.52355, 13.38401)
    part = h.part
    outline = s.ring([
        (-7.0, 18.8), (-7.0, 15.5), (-9.4, 15.5), (-9.4, 14.5), (-15.2, 14.5), (-15.2, 8.8), (-16.5, 8.8), (-16.5, 6.2),
        (-19.7, 6.2), (-19.7, -7.0), (-16.5, -7.0), (-16.5, -9.6), (-15.4, -9.6), (-15.4, -15.4), (-9.8, -15.4),
        (-9.8, -17.3), (-6.9, -17.3), (-6.9, -20.1), (6.6, -20.1), (6.6, -17.4), (8.8, -17.4), (8.8, -15.6),
        (14.4, -15.6), (14.4, -9.9), (15.2, -9.9), (15.2, -7.2), (18.6, -7.2), (18.6, 6.6), (15.4, 6.6), (15.4, 9.0),
        (14.5, 9.0), (14.5, 14.6), (8.9, 14.6), (8.9, 15.5), (6.3, 15.5), (6.3, 18.8)])

    def body(d):
        """The bunker's body with its middle sections forward, grown by d metres all round."""
        c, m, w = 15.0 + d, 16.2 + d, 9.4 + d
        return s.ring([(-w, m), (-w, c), (-c, c), (-c, w), (-m, w), (-m, -w), (-c, -w), (-c, -c), (-w, -c), (-w, -m),
                       (w, -m), (w, -c), (c, -c), (c, -w), (m, -w), (m, w), (c, w), (c, c), (w, c), (w, m)])

    p = [part(body(0), 0, CORNICE),
         part(body(0.5), CORNICE, CORNICE + 0.8),     # the corbels
         part(body(1.0), CORNICE + 0.8, TOP)]         # the cornice's top band
    # The four entrance porches.
    p.append(part(s.box(-7.0, 6.3, 16.0, 18.8), 0, PORCH))
    p.append(part(s.box(-6.9, 6.6, -20.1, -16.0), 0, PORCH))
    p.append(part(s.box(-19.7, -16.0, -7.0, 6.2), 0, PORCH))
    p.append(part(s.box(16.0, 18.6, -7.2, 6.6), 0, PORCH))
    # The penthouse: glass set back behind the parapet, and the white slab over it (the mapped roof part).
    p.append(part(s.box(-11.5, 11.0, -12.0, 10.8), TOP, GLASS))
    p.append(part(s.ring([(-14.0, -13.9), (12.8, -14.4), (13.3, 12.2), (-13.3, 12.9)]), GLASS, SLAB))
    p.append(part(s.circle(-5.0, -10.0, 0.4, 8), SLAB, SLAB + 2.0))   # flue
    return {
        'o': [outline],
        'p': p,
        'v': 210,
        'g': [
            "...........",
            "..#######..",
            "...#...#...",
            "###########",
            "#.#.#.#.#.#",
            "#####.#####",
            "#.#.#.#.#.#",
            "#####.#####",
            "#.#.#.#.#.#",
            "#####.#####",
            "###########",
        ],
    }
