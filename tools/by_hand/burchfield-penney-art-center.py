"""Burchfield Penney Art Center, 1300 Elmwood Avenue, Buffalo (Gwathmey Siegel & Associates, opened 22 Nov 2008).

A two-storey museum of 84,000 sq ft on the Buffalo State campus, at the corner of Elmwood Avenue and Rockwell Road,
facing the Buffalo AKG lawn across the avenue. Its known side is the east one: a long, gently bowed wall of grey zinc
panels on a cast-stone base, carrying the name in steel letters, which rounds the southeast corner; at its north end a
stone-clad drum, then a lower block with a terrace. Behind it a flat-roofed main block with four round skylights over the
concourse, a taller dark-brick block along the north (Rockwell Road) side, a raised gallery roof on the south, and the
entrance on the west: a zinc box with a glazed upper storey over the doors.

Sources: OpenStreetMap's outline (way 119504316, named and tagged with the address), which matches Esri satellite
imagery to within about 3 m (the imagery sits a little east of it); that imagery for the roof volumes, the drum and the
skylights; Wikimedia Commons photographs "Burchfield.jpg", "Burchfield 2.jpg", "Burchfield 3.jpg" (the east wall with
Rockwell Hall's tower behind) and "Burchfield side.jpg" (the curve against the lower brick wall); the exterior views on
buffaloah.com (from the Albright-Knox lawn, the north elevation, the drum, the entrance). Published: the floor area,
two storeys, the materials (zinc, glazed manganese brick, cast stone). Estimated from the photographs (a passer-by
against the east wall): the zinc wall 12.5 m, the drum 13.5 m, the north brick block 12 m, the main roof 9 m, the
terrace block 6.5 m, the entrance box 10.5 m, the skylights' size.

`along` runs north; `out` runs east, towards Elmwood Avenue. The frame is at the pin, which falls inside the building.
"""

OSM = [(-78.8782964, 42.9316929), (-78.8783102, 42.9316001), (-78.8784536, 42.9316114), (-78.8784636, 42.9315403),
       (-78.8784281, 42.9315381), (-78.8784403, 42.9314446), (-78.878406, 42.9314418), (-78.8784244, 42.9313247),
       (-78.8783878, 42.9313202), (-78.8784009, 42.9312258), (-78.8778717, 42.9311784), (-78.8778501, 42.9311765),
       (-78.8778528, 42.9311512), (-78.8777497, 42.9311384), (-78.8776478, 42.9311286), (-78.8775898, 42.9311311),
       (-78.8775364, 42.9311571), (-78.8775144, 42.9311775), (-78.8774994, 42.9312047), (-78.8774733, 42.9313004),
       (-78.8774659, 42.931389), (-78.8774746, 42.931471), (-78.8774903, 42.9315252), (-78.8775287, 42.9315281),
       (-78.87753, 42.9315412), (-78.8775339, 42.9315489), (-78.8775398, 42.9315558), (-78.8775484, 42.931562),
       (-78.8775587, 42.9315666), (-78.8775673, 42.9315688), (-78.8775762, 42.9315699), (-78.8775634, 42.9316433),
       (-78.8777634, 42.9316633), (-78.8777719, 42.9316481), (-78.8778013, 42.9316506)]


def draw(h):
    s = h.site(0)
    part = h.part
    p = []

    def ring(pts):            # corners given as (metres east, metres north) of the pin
        return s.ring([(n, e) for e, n in pts])

    en = [tuple(reversed(s.of(list(q)))) for q in OSM]      # the outline as (east, north)
    whole = [list(q) for q in OSM] + [list(OSM[0])]

    # The main block: the whole footprint at the low middle roof.
    p.append(part(whole, 0, 9.0))
    # The zinc gallery wall: the bowed east side and the rounded southeast corner (OpenStreetMap's own corners, 13 to 22),
    # closed inside at about 14 m east of the pin.
    curve = [(14.0, -31.0)] + en[13:23] + [(14.0, 11.7)]
    p.append(part(ring(curve), 0, 12.5))
    # The stone drum at the wall's north end.
    p.append(part(s.circle(12.4, 29.6, 4.6), 0, 13.5))
    # The north block of dark brick along Rockwell Road, and the lower terrace block east of it.
    p.append(part(ring([(-28.5, 16.0), (16.0, 16.0), (16.0, 27.6), (-28.5, 30.3)]), 0, 12.0))
    p.append(part(ring([(16.0, 16.5), (29.5, 16.6), (30.7, 24.9), (16.0, 26.5)]), 0, 6.5))
    # The raised gallery roof on the south, behind a lower brick wall along the south side.
    p.append(part(ring([(-34.0, -24.5), (12.0, -24.5), (12.0, -6.0), (-34.0, -6.0)]), 0, 11.5))
    # The entrance on the west: the zinc box with the glazed storey, over the doors.
    p.append(part(ring([(-42.8, -9.0), (-36.0, -9.0), (-36.0, 13.0), (-42.8, 13.0)]), 0, 10.5))
    # Four round skylights over the concourse.
    for e in (-18.5, -12.5, -6.5, -0.5):
        p.append(part(s.circle(14.0, e, 1.3, 16), 9.0, 10.3, 0.9, 'dome'))

    o = [whole]
    # Its mark: the long bowed wall from the lawn across Elmwood, the drum at its end, the low block beyond.
    mark = ['...........',
            '........#..',
            '#########..',
            '#########..',
            '##########.',
            '###########',
            '###########',
            '###########']
    # Seen from the Albright-Knox lawn, southeast of it: the camera looks northwest at the zinc wall.
    return {'o': o, 'p': p, 'v': 300, 'g': mark}
