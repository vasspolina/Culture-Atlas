"""Appartement-atelier Le Corbusier: the Immeuble Molitor, 24 rue Nungesser-et-Coli, Paris 16e (Le Corbusier and Pierre
Jeanneret, 1931-1934). Le Corbusier's duplex and studio are the set-back seventh and eighth floors; the whole block is
drawn.

Sources: OpenStreetMap's footprint (way 67503044, "Immeuble Molitor"), which is the published plot, a through-lot of
26 by 13 m running east-west from rue de la Tourelle (Boulogne) to rue Nungesser-et-Coli (Paris), with a light court
2 m deep on the south party wall. The DoCoMoMo register sheet and the Fondation Le Corbusier's page give the floors:
ground floor, six floors of flats, then floors 7 and 8 set back; a balcony across the front at the second floor, a
rectangular bow window over floors 3 to 5 whose top is the fifth floor's balcony, a railed balcony along the whole
front at the sixth; the studio on the seventh floor under a vault 6 m wide, 12 m long and 3.5 m high, and a second
vault over the guest room on the eighth floor, by the roof garden. Photographs: the Fondation's front view of the
Nungesser-et-Coli facade (F. Betsch, 2022), an oblique view up the street (A. Mercusot, 2018), and the Commons view
"Rue Nungesser Coli - Paris XVI (FR75) - 2021-08-11 - 1.jpg".
Estimated: every height. The ground floor is taken at 3.6 m (the entrance hall is 3.5 m high) and each floor above at
2.9 m from the front photograph, so the sixth floor's roof is at 20.8 m, the seventh's at 23.6 m, the studio vault's
crown at 24.8 m and the guest room's vault at 27.3 m. The bow window's 1.0 m and the balconies' 0.9 m projection, and
where the guest room stands on the roof (behind the studio, on the north side, where the front photograph shows a box),
are read from the photographs.

`along` runs north-north-east up the street fronts from the south party wall (0) to the north one (12.5); `out` runs
from the rue de la Tourelle front (0) east to the rue Nungesser-et-Coli front (25.2 at the south wall, 26.1 at the
north: the lot is not quite square to the street).
"""


def draw(h):
    s = h.site(14, 48.843364, 2.2510901)
    part = h.part
    p = []
    # The footprint as mapped (and as the plot is published): the whole block up to the sixth floor's roof.
    outline = s.ring([(0, 0), (0, 9.2), (2.1, 9.3), (2.1, 17.2), (0, 17.2), (0, 25.2), (12.5, 26.1),
                      (12.5, 9.8), (12.6, -0.1)])
    p.append(part(outline, 0, 20.8))

    def east(a):
        """The Nungesser-et-Coli front at `along` a."""
        return 25.2 + 0.072 * a

    def front(a0, a1, depth, base, top):
        return part(s.ring([(a0, east(a0)), (a1, east(a1)), (a1, east(a1) + depth), (a0, east(a0) + depth)]), base, top)

    # On the Nungesser-et-Coli front: the second-floor balcony, the bow window over floors 3 to 5, the sixth-floor
    # balcony along the whole front.
    p.append(front(0.8, 11.7, 0.9, 6.5, 7.6))
    p.append(front(1.2, 11.3, 1.0, 9.4, 17.9))
    p.append(front(0.0, 12.5, 0.9, 18.0, 19.1))
    # The seventh floor, set back from both fronts: the flat and, on the east, the glazed studio.
    p.append(part(s.ring([(0.3, 1.5), (0.3, 9.2), (2.3, 9.2), (2.3, 17.2), (0.3, 17.2), (0.3, east(0.3) - 1.2),
                          (12.2, east(12.2) - 1.2), (12.2, 1.5)]), 20.8, 23.6))
    # The studio's vault, 6 m across and 12 m long, its axis along the front: the first of the two arches on the roof.
    p.append(part(s.ring([(0.3, east(0.3) - 7.2), (12.2, east(12.2) - 7.2), (12.2, east(12.2) - 1.2),
                          (0.3, east(0.3) - 1.2)]), 23.6, 24.8, 1.2, 'round'))
    # The eighth floor: the guest room behind the studio, under the second vault, with the roof garden round it.
    p.append(part(s.box(6.2, 12.2, 13.0, 18.0), 23.6, 27.3, 0.9, 'round'))
    # Its mark on the map: the glass front, set-back top floors, the bow window and the balconies, the column at the door.
    mark = ['......##...',
            '..#######..',
            '.#########.',
            '.#.......#.',
            '###########',
            '##.......##',
            '###########',
            '.#.......#.',
            '###########',
            '.#.......#.',
            '.#...#...#.']
    # Seen from rue Nungesser-et-Coli, as in the photographs: the camera looks west-north-west at the glass front.
    return {'o': [outline], 'p': p, 'v': 284, 'g': mark}
