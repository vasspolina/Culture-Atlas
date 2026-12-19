"""National Museum of Modern and Contemporary Art, Seoul (MMCA Seoul), 30 Samcheong-ro (Hyunjun Mihn with MPART
Architects and Siaplan, opened 13 November 2013), on the ground of the former Defense Security Command opposite the
east wall of Gyeongbokgung.

Sources: the architects' site plan (ArchDaily, "MMCA_SITE_PLAN_scale_1500"), laid over aerial imagery (Bing and Esri
World Imagery) and OpenStreetMap's footprints (the relation "국립현대미술관" north of the forecourt; ways 517933796 to
517933799 south of it); the photographs "MMCA Seoul.jpg" (2020, from the forecourt on Samcheong-ro, looking 76 degrees:
the tan terracotta front with its gateway) and "MMCA Seoul 2016.jpg" (from the Jongchinbu court, looking north-west:
the glass Info Box and the north wing), and "Seoul centre 042.JPG" (2012: the red-brick Defense Security Command
building along Samcheong-ro). Published: three storeys above ground and three below for the new buildings (a height
limit beside the palace); the old building is three storeys. Estimated from the photographs and from shadow lengths
in the imagery: the old building 14 m, the north-west wing with the gateway 12 m, the other gallery blocks 9 to 11 m,
the glass Info Box 11 m.

What stands where, by the site plan: along Samcheong-ro to the south the old Defense Security Command building (D);
behind it the administration block, the lobby, the square glass Info Box and the exhibition hall with the gridded
glass roof; across the forecourt (Main Madang) to the north the library, education and workshop wing round a sunken
court, with the gateway at its south-west corner; the two Joseon halls of Jongchinbu to the east are separate
buildings and not drawn here.

`along` runs east, square to Samcheong-ro's building line (bearing 102.2), `out` runs south (bearing 192.2), in metres
from the pin. Positions are taken from OpenStreetMap's footprints where they are right, and otherwise from the imagery,
moved by the 4 m that the imagery sits off the mapped footprints.
"""


def draw(h):
    s = h.site(102.2)
    part = h.part
    p = []
    # South: the old Defense Security Command building (1933, red brick, three storeys) along Samcheong-ro.
    p.append(part(s.ring([(-62.9, -13.0), (-43.6, -13.5), (-43.4, 19.8), (-43.4, 67.5), (-58.6, 68.3), (-59.6, 43.5),
                          (-61.0, 41.9), (-61.6, 21.7), (-61.8, 17.2), (-60.2, 17.1), (-61.6, -13.9)]), 0, 14.0))
    # The administration block behind it, with its light wells.
    p.append(part(s.box(-43.4, -4.0, 19.7, 67.0), 0, 11.0))
    # The exhibition hall under the gridded glass roof.
    p.append(part(s.box(-2.6, 27.5, 26.3, 69.8), 0, 9.0))
    # The lobby, on the forecourt.
    p.append(part(s.box(-43.6, -2.0, -9.5, 19.7), 0, 9.0))
    # The Info Box: a square glass hall on the forecourt.
    p.append(part(s.box(-2.0, 32.0, -10.5, 24.5), 0, 11.0))
    # North: the wing round the sunken court. The north-west block.
    p.append(part(s.box(-62.0, -37.5, -100.0, -80.0), 0, 10.0))
    # The library bar along the north side, and its higher east end.
    p.append(part(s.box(-37.5, 4.0, -92.0, -80.0), 0, 10.0))
    p.append(part(s.box(4.0, 20.0, -101.0, -78.0), 0, 10.0))
    # The west block on the forecourt, whose tall front faces Samcheong-ro, and the gateway at its south end.
    p.append(part(s.box(-52.0, -25.0, -80.0, -46.0), 0, 12.0))
    p.append(part(s.box(-52.0, -44.0, -46.0, -40.0), 0, 12.0))
    p.append(part(s.box(-44.0, -31.0, -46.0, -40.0), 7.0, 12.0))
    p.append(part(s.box(-31.0, -25.0, -46.0, -40.0), 0, 12.0))
    # The east block of the court, the low arm to the east and the narrow block at the north-east corner.
    p.append(part(s.box(-3.5, 30.0, -78.0, -49.0), 0, 10.0))
    p.append(part(s.box(20.0, 55.0, -80.0, -73.5), 0, 6.0))
    p.append(part(s.box(48.3, 55.5, -103.0, -80.0), 0, 8.0))
    # The low glazed strip along the court's south side, on the forecourt.
    p.append(part(s.box(-25.0, 30.0, -49.0, -44.0), 0, 4.5))
    # The ground the buildings cover: the southern group and the northern wing.
    south = s.ring([(-62.9, -13.0), (-2.0, -10.5), (32.0, -10.5), (32.0, 24.5), (27.5, 26.3), (27.5, 69.8),
                    (-58.6, 68.3), (-61.8, 17.2)])
    north = s.ring([(-62.0, -100.0), (-37.5, -100.0), (-37.5, -92.0), (4.0, -92.0), (4.0, -101.0), (20.0, -101.0),
                    (20.0, -80.0), (48.3, -80.0), (48.3, -103.0), (55.5, -103.0), (55.5, -73.5), (30.0, -73.5),
                    (30.0, -44.0), (-25.0, -44.0), (-25.0, -40.0), (-52.0, -40.0), (-52.0, -80.0), (-62.0, -80.0)])
    # Its mark: the tan front seen from the forecourt, the lower block to the left and the gateway at the right end.
    mark = ['....#######',
            '....#######',
            '###########',
            '###########',
            '#######...#',
            '#######...#',
            '#######...#']
    # Seen from the forecourt on Samcheong-ro, as in the 2020 photograph: the camera looks east-north-east.
    return {'o': [south, north], 'p': p, 'v': 76, 'g': mark}
