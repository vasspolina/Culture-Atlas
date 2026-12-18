"""Staatsgalerie Stuttgart (Alte Staatsgalerie: Gottlob Georg Barth, 1838 to 1843, rear wings Albert von Bok, 1881 to
1888; Neue Staatsgalerie: James Stirling, Michael Wilford and Associates, 1977 to 1984; Erweiterungsbau: Katharina and
Wilfrid Steib, 2000 to 2002).

The museum is three buildings in a row on Konrad-Adenauer-Strasse: the classicist Alte Staatsgalerie, a court of honour
open to the street, with Bok's wings and two inner courts behind; Stirling's Neue Staatsgalerie to the south-south-west,
galleries in a U around the open drum of the rotunda, standing on a terrace over the car park, with the green curved
glass wall of the foyer and the Kammertheater at its far end; and the Steib building, a long block of five storeys
behind the Alte Staatsgalerie on Urbanstrasse, joined to it by two glass bridges. OpenStreetMap maps all of this well
in plan (the two buildings as multipolygons, eighteen building parts) but gives heights only in levels and one 20 m on
the old building; the outlines and part rings below are taken from it (fetched December 2026) and given heights here.
Sources: OpenStreetMap; German Wikipedia (Staatsgalerie Stuttgart, Neue Staatsgalerie: the 70 m, five-storey
Erweiterungsbau); photographs on Wikimedia Commons (the foyer's glass wall from the terrace with the old building
behind, 2014; the old building's court of honour and portico, 2013; the rotunda's court). Published: the Steib block's
length and storeys; the rotunda's diameter, about 30 m, is as mapped. Estimated from the photographs and the mapped
levels: the terrace 4.5 m over the street, the galleries and the rotunda's rim 16.5 m, the foyer's glass wall 12.5 m,
the old building's walls 17 m under low hipped roofs to the mapped 20 m and its portico 21 m, the Steib block 19 m,
the Kammertheater 14 m, the Direktionsgebaeude on Urbanstrasse 20 m. The ground rises towards Urbanstrasse; the model
stands everything on the street's level.
`along` runs north-north-east along Konrad-Adenauer-Strasse, from the Kammertheater (along -137) to the north end of the
old building (along 84); `out` runs east-south-east, away from the street: the old building's front is at out -61, the
Neue Staatsgalerie's terrace edge at out -47, the Steib block's back at out 46. The rotunda's centre is at
(-46.5, -1.4).
"""
import math

# Mapped rings, as (along, out) in metres.
ALTE_OUTER = [(76.2, 30.9), (84.2, 30.9), (84.2, 18.8), (83.3, 18.8), (83.2, -8.5), (84.0, -8.5), (84.0, -21.3),
              (83.2, -21.2), (83.3, -47.8), (83.9, -47.8), (84.0, -60.7), (70.9, -60.7), (70.8, -47.8), (71.5, -47.8),
              (71.5, -25.6), (56.5, -25.6), (56.5, -27.4), (39.9, -27.4), (39.9, -25.4), (24.8, -25.4), (24.8, -47.6),
              (25.4, -47.6), (25.4, -60.8), (12.4, -60.8), (12.4, -47.6), (13.0, -47.6), (13.0, -20.9), (12.4, -20.9),
              (12.4, -8.2), (13.2, -8.2), (13.2, 19.2), (12.6, 19.2), (12.6, 31.1), (20.1, 31.1), (20.7, 32.5),
              (20.7, 36.4), (12.6, 36.3), (12.7, 46.0), (83.9, 45.9), (83.8, 36.0), (75.5, 36.2), (75.5, 32.0)]
ALTE_COURTS = [(72.8, 30.9), (73.4, 32.0), (73.4, 36.2), (22.7, 36.4), (22.7, 32.5), (23.4, 31.1), (30.9, 31.1),
               (30.8, 19.2), (30.1, 19.2), (30.0, -11.3), (37.6, -11.3), (37.6, -8.9), (41.6, -8.9), (41.6, 8.5),
               (41.0, 8.5), (41.0, 19.1), (55.4, 19.1), (55.4, 8.3), (54.9, 8.3), (54.9, -9.5), (54.6, -9.5),
               (54.6, -11.4), (66.5, -11.4), (66.5, -9.1), (65.5, -9.1), (65.6, 18.5), (64.9, 18.5), (65.0, 31.0)]
NEUE_OUTER = [(-0.5, -26.6), (-0.7, -30.1), (2.0, -30.0), (1.8, -45.1), (1.1, -46.4), (-0.1, -47.3), (-12.1, -47.1),
              (-11.9, -43.1), (-58.8, -43.0), (-58.6, -46.8), (-117.2, -47.2), (-117.1, -7.5), (-136.9, -7.4),
              (-136.8, 10.9), (-131.5, 10.9), (-131.5, 5.2), (-113.5, 5.1), (-113.3, 8.0), (-112.4, 9.8),
              (-110.8, 11.0), (-109.0, 11.4), (-107.9, 12.2), (-107.2, 14.0), (-106.5, 15.5), (-105.1, 17.0),
              (-102.9, 17.7), (-100.4, 17.7), (-100.4, 16.3), (-96.2, 16.2), (-96.0, 27.5), (-75.8, 27.2),
              (-68.4, 42.8), (-39.9, 42.6), (-40.1, 31.0), (1.7, 31.0), (1.7, -9.2), (12.4, -10.7), (12.4, -18.3),
              (1.7, -20.3)]
FOYER = [(-26.5, -37.5), (-28.8, -37.7), (-30.9, -37.5), (-32.7, -36.8), (-33.9, -36.1), (-35.2, -35.2),
         (-36.8, -33.5), (-37.7, -32.8), (-39.8, -31.6), (-41.5, -30.9), (-42.4, -30.7), (-45.2, -30.6),
         (-45.3, -19.8), (-41.0, -19.8), (-40.7, -17.9), (-40.2, -17.0), (-39.4, -16.2), (-37.8, -15.4),
         (-36.2, -15.3), (-34.5, -15.9), (-33.0, -17.0), (-32.4, -18.0), (-32.3, -19.8), (-26.4, -19.8)]
NORTH_WING = [(1.7, -26.6), (-14.1, -26.5), (-14.3, 15.5), (-37.6, 15.5), (-39.9, 16.8), (-42.7, 17.9),
              (-45.0, 18.2), (-45.1, 31.1), (1.7, 31.0)]
SOUTH_WING = [(-95.8, -26.2), (-80.3, -26.2), (-80.2, 16.3), (-49.3, 16.5), (-49.2, 30.8), (-69.4, 30.9),
              (-69.4, 27.2), (-75.8, 27.2), (-96.0, 27.5), (-96.1, 4.9)]
DIREKTION = [(-75.8, 27.2), (-68.4, 42.8), (-39.9, 42.6), (-40.0, 35.3), (-49.2, 35.2), (-49.2, 30.8), (-69.4, 30.9),
             (-69.4, 27.2)]
KAMMERTHEATER = [(-100.3, -47.3), (-117.2, -47.2), (-117.1, -7.5), (-136.9, -7.4), (-136.8, 10.9), (-131.5, 10.9),
                 (-131.5, 2.9), (-100.1, 2.8)]
THEATRE_CORNER = [(-96.1, 4.9), (-96.2, 16.2), (-100.4, 16.3), (-100.4, 17.7), (-102.9, 17.7), (-105.1, 17.0),
                  (-106.5, 15.5), (-107.5, 12.9), (-108.3, 11.8), (-110.0, 11.3), (-112.0, 10.3), (-113.3, 8.0),
                  (-113.5, 5.1)]
CANOPY_NORTH = [(-11.0, -26.5), (-12.8, -29.6), (-23.9, -34.8), (-26.6, -35.9), (-26.5, -26.4)]
CANOPY_SOUTH = [(-80.6, -28.6), (-80.6, -26.2), (-100.2, -26.1), (-100.3, -28.6), (-96.2, -28.6), (-96.2, -29.8),
                (-93.1, -31.0), (-90.1, -31.3), (-87.5, -30.9), (-85.1, -29.7), (-85.1, -28.7)]
DRUM = (-46.5, -1.4, 15.0)   # the rotunda: centre along, centre out, radius


def draw(h):
    s = h.site(24.5, 48.78021, 9.18711)
    part = h.part
    p = []
    ca, co, r = DRUM
    drum = s.circle(ca, co, r)

    # Neue Staatsgalerie: the terrace over the car park, the whole building's ground, open over the rotunda.
    p.append([[s.ring(NEUE_OUTER), drum], 0, 4.5, 0, '', None, 0])
    # The galleries, a U round the drum: the two mapped wings and the rooms that close round the drum.
    for ring in (NORTH_WING, SOUTH_WING):
        p.append(part(s.ring(ring), 0, 16.5))
    p.append(part(s.box(-80.2, ca - r, -26.2, 16.4), 0, 16.5))
    p.append(part(s.box(ca + r, -14.2, -19.8, 15.6), 0, 16.5))
    p.append(part(s.box(-26.4, -14.2, -26.5, -19.8), 0, 16.5))
    p.append(part(s.box(ca - r, ca + r, co + r, 18.6), 0, 16.5))
    # The drum's wall: the four corners between the circle and its square, up to the galleries' roofs.
    for k, (sa, so) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
        arc = [(ca + r * math.cos(math.radians(90 * k + 7.5 * i)), co + r * math.sin(math.radians(90 * k + 7.5 * i)))
               for i in range(13)]
        p.append(part(s.ring(arc + [(ca + sa * r, co + so * r)]), 0, 16.5))
    # In front of the drum's south half, the lower entrance front with the public way into the rotunda.
    p.append(part(s.box(ca - r, -45.2, -26.5, co - r), 0, 9.5))
    # The foyer behind its curved green glass wall, on the terrace.
    p.append(part(s.ring(FOYER), 0, 12.5))
    # The steel canopies on the terrace, at the entrance and at the Kammertheater.
    p.append(part(s.ring(CANOPY_NORTH), 8.0, 8.6))
    p.append(part(s.ring(CANOPY_SOUTH), 7.5, 8.1))
    # The Kammertheater and the corner beside it, and the Direktionsgebaeude on Urbanstrasse.
    p.append(part(s.ring(KAMMERTHEATER), 0, 14.0))
    p.append(part(s.ring(THEATRE_CORNER), 0, 14.0))
    p.append(part(s.ring(DIREKTION), 0, 20.0))
    # The link to the old building.
    p.append(part(s.box(1.7, 12.4, -20.0, -9.5), 4.5, 12.0))

    # Alte Staatsgalerie: Barth's three wings round the court of honour, and Bok's wings behind, under low hipped roofs.
    for a0, a1, o0, o1 in ((12.4, 25.4, -60.8, -8.2), (70.8, 84.0, -60.7, -8.5), (24.8, 71.5, -27.4, -8.5),
                           (12.6, 30.9, -11.3, 31.1), (41.0, 55.4, -9.5, 19.1), (64.9, 84.2, -11.4, 30.9)):
        p.append(part(s.box(a0, a1, o0, o1), 0, 20.0, 3.0, 'hipped'))
    # The portico pavilion facing the street across the court, with its balustraded attic.
    p.append(part(s.box(39.9, 56.5, -27.4, -14.0), 0, 21.0))
    # The Steib building behind, and its two glass bridges.
    p.append(part(s.box(12.6, 83.9, 36.1, 46.0), 0, 19.0))
    for a0, a1 in ((20.7, 22.7), (73.4, 75.5)):
        p.append(part(s.box(a0, a1, 31.0, 36.2), 5.0, 12.0))

    # Its mark: the rotunda in its U of galleries, on the terrace.
    mark = ['###########',
            '####...####',
            '###.....###',
            '##.......##',
            '##.......##',
            '##.......##',
            '###.....###',
            '####...####',
            '###########',
            '...........',
            '###########']
    outline = [s.ring(ALTE_OUTER), s.ring(ALTE_COURTS), s.ring(NEUE_OUTER), drum]
    # From Konrad-Adenauer-Strasse, looking east-south-east at the terrace, the drum and the old building's court.
    return {'o': outline, 'p': p, 'v': 114.5, 'g': mark}
