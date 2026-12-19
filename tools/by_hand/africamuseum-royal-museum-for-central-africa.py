"""AfricaMuseum, Tervuren (Charles Girault, 1904 to 1910; welcome pavilion Stephane Beel Architects, opened 2018).

The palace is one tall storey on a basement, set round a central court, with a domed great rotunda bulging from the
middle of its south-east front onto the French gardens and the long pond. It is published as 125 m long and 75 m wide
(Wikipedia); the outline OpenStreetMap maps for it (relation 177004, the outer way and the court as its hole) measures
131 by 77 m with its projecting bays and agrees with Esri aerial imagery, so it is kept here, in local metres. The welcome
pavilion is the mapped way 674491328, 55 by 20 m, about 100 m west-south-west of the palace. The underground gallery
between them is not drawn.

Heights are estimated from photographs (Wikimedia Commons "Koninklijk Museum voor Midden-Afrika in Tervuren 01.jpg"
from the garden, "KMMA.JPG" of the rotunda front, "Entrance building Royal Central African Museum.jpg"; Luca Beel's
photographs of the pavilion and the court on ArchDaily) and the Esri aerial: the balustrade at about 15.5 m; the
corner pavilions with their attics and low hipped roofs; low metal roofs over the galleries, a mansard over each end
wing and the long glazed roof lights of the two end halls; the rotunda's curved front with its attic; the slate dome
with its dormers, about 20 m across (a 20 m shell span is published), to its lantern balustrade at about 30 m. The
pavilion is two glass storeys, the upper box overhanging a recessed ground floor, about 9.5 m in all.

`along` runs east-north-east along the long garden front (bearing 59.2) from the centre of the palace; `out` runs
south-south-east, out of the garden front towards the pond: the front stands at out = 35, the road front at out = -36.
"""

OUTER = [(13.3, 35.3), (12.5, 36.0), (11.7, 35.8), (9.4, 38.1), (5.8, 40.3), (4.7, 40.5), (1.4, 41.3), (-0.5, 41.3),
         (-1.4, 41.3), (-5.4, 40.4), (-9.2, 38.3), (-10.2, 37.2), (-11.9, 35.5), (-22.2, 35.3), (-47.6, 35.0),
         (-47.6, 35.8), (-48.7, 35.7), (-48.7, 37.0), (-60.5, 37.0), (-60.4, 35.8), (-61.5, 35.7), (-61.5, 34.1),
         (-63.1, 32.7), (-64.1, 32.7), (-64.1, 31.4), (-65.4, 31.4), (-65.6, 19.6), (-64.1, 19.6), (-64.0, 18.2),
         (-62.8, 18.3), (-61.6, 17.2), (-61.7, 16.0), (-60.8, 15.9), (-60.8, 15.2), (-60.6, 8.5), (-61.0, 8.5),
         (-61.8, 8.4), (-62.6, 8.0), (-63.0, 7.3), (-62.6, -11.5), (-62.2, -12.5), (-61.4, -12.9), (-60.4, -12.8),
         (-60.2, -12.7), (-59.7, -33.9), (-59.3, -33.9), (-59.3, -36.2), (-48.8, -36.0), (-48.9, -35.5),
         (-11.5, -34.9), (-11.5, -36.1), (-11.0, -36.0), (-10.1, -36.6), (-7.5, -39.1), (-5.9, -39.1), (-5.9, -39.5),
         (-3.3, -39.7), (-3.3, -38.9), (-2.4, -38.9), (-2.4, -38.4), (3.4, -38.4), (3.4, -38.9), (4.2, -38.9),
         (4.2, -39.6), (7.2, -39.7), (7.2, -39.0), (8.5, -38.7), (8.6, -38.2), (8.8, -38.2), (12.7, -35.1),
         (49.8, -35.0), (49.9, -35.6), (60.2, -35.4), (60.1, -33.2), (60.5, -33.2), (60.4, -11.5), (61.1, -12.1),
         (62.0, -12.2), (63.0, -11.8), (63.5, -10.9), (63.4, 7.6), (62.9, 8.7), (62.1, 9.2), (61.0, 9.3), (60.3, 8.9),
         (60.3, 16.7), (61.8, 15.2), (61.7, 17.8), (62.9, 18.9), (64.1, 18.9), (64.1, 20.1), (65.5, 20.1),
         (65.4, 32.1), (64.0, 32.1), (64.0, 33.4), (62.9, 33.2), (61.6, 34.6), (61.6, 36.3), (60.4, 36.3),
         (60.4, 37.7), (48.5, 37.7), (48.5, 36.5), (47.4, 35.7), (21.2, 35.3)]
# The court, with the back of the rotunda curving into it from the garden side.
COURT = [(-26.2, -14.5), (-26.5, 10.6), (-26.1, 15.9), (-11.8, 15.8), (-11.0, 14.9), (-9.6, 13.6), (-8.2, 12.6),
         (-6.7, 11.7), (-5.1, 11.1), (-3.2, 10.5), (-1.3, 10.3), (1.0, 10.2), (3.3, 10.6), (5.3, 11.1), (7.4, 12.1),
         (9.3, 13.3), (10.8, 14.6), (12.1, 16.0), (26.3, 16.2), (26.6, 10.9), (27.0, -14.2), (26.3, -14.8),
         (-25.6, -15.0)]
PAVILION = [(-167.6, 33.5), (-177.7, 33.4), (-177.1, -21.8), (-157.9, -21.6), (-158.5, 33.6)]


def draw(h):
    s = h.site(59.2, 50.830865, 4.518522)
    part = h.part
    outer, court, pav = s.ring(OUTER), s.ring(COURT), s.ring(PAVILION)
    cornice = 15.5
    # The palace to its balustrade, round the court.
    p = [[[outer, court], 0, cornice, 0, '', None, 0]]
    # Low metal roofs over the galleries on the road side and the garden side.
    p.append(part(s.box(-47, 47, -35, -15), cornice, 19.0, 3.5, 'hipped'))
    p.append(part(s.box(-47, 47, 16.5, 35), cornice, 19.0, 3.5, 'hipped'))
    for sg in (1, -1):
        def box(a0, a1, o0, o1):
            return s.box(min(sg * a0, sg * a1), max(sg * a0, sg * a1), o0, o1)
        # The end wing: a mansard with dormers on its outer range, a lower roof on its court range, and the long glazed
        # roof light of the hall between them.
        p.append(part(box(47, 60, -24, 24), cornice, 20.0, 4.5, 'mansard'))
        p.append(part(box(26.5, 34, -15, 16.5), cornice, 18.5, 3.0, 'hipped'))
        p.append(part(box(34, 47, -28, 26), cornice, 18.0, 2.5, 'gabled'))
        # The four corner pavilions, their attics above the balustrade, under low hipped roofs.
        p.append(part(box(48.5, 60.4, 24, 37.5), 0, 21.5, 4.0, 'hipped'))
        p.append(part(box(48.8, 60.0, -35.8, -24), 0, 21.0, 3.5, 'hipped'))
    # The middle of the road front, raised with an attic.
    p.append(part(s.box(-11.5, 12.7, -39.5, -30), cornice, 17.5))
    # The great rotunda: its curved front and attic, the drum, the slate dome and the lantern.
    p.append(part(s.circle(0.5, 25.75, 15.5), 0, 17.5))
    p.append(part(s.circle(0.5, 25.75, 11.0), 17.5, 20.5))
    p.append(part(s.circle(0.5, 25.75, 10.0), 20.5, 28.0, 7.5, 'dome'))
    p.append(part(s.circle(0.5, 25.75, 3.2, 16), 27.0, 30.0))
    # The welcome pavilion: a recessed glass ground floor under an overhanging glass upper box.
    p.append(part(s.box(-176.0, -159.5, -19.8, 31.5), 0, 4.6))
    p.append(part(pav, 4.6, 9.5))
    # Its mark: the long garden front with the dome over its middle.
    mark = ['....###....',
            '...#####...',
            '..#######..',
            '#.#######.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the gardens and the pond, looking north-north-west at the garden front and the dome.
    return {'o': [outer, court, pav], 'p': p, 'v': 329, 'g': mark}
