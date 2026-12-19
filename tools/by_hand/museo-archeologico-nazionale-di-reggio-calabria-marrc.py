"""Museo Archeologico Nazionale di Reggio Calabria: Palazzo Piacentini, Piazza De Nava 26 (Marcello Piacentini,
1932 to 1941; renovated and roofed over by ABDR, Paolo Desideri, reopened 2016).

OpenStreetMap maps the palace as a plain rectangle (way 443732597, in relation 7154724 "Palazzo Piacentini") with an
inner ring for the old courtyard and no heights. Aerial imagery (Esri World Imagery) shows that rectangle in the right
place, about 51 m on Piazza De Nava by 41 m deep (its front edge is kept here, its back squared), and on the roof a
narrow flat rim, a set-back top floor and, over most of the middle, the glazed grid of the 2016 roof with the
courtyard's skylight as a lighter square in it. A competition entry for an extension gives the De Nava front as
about 50 m. Wikipedia gives three floors and a basement.
From frontal photographs of the De Nava front (Wikimedia Commons, "Reggio calabria, museo archeologico nazionale,
esterno 00/01.jpg", "052 Museo Nazionale della Magna Grecia, Pza. De Nava.jpg") and the 13 window bays as scale: a
travertine block of three storeys to the cornice, about 13 m; a white top floor set back about 4 m behind a railing,
to about 17.5 m; over it, on a band of glazing, the thin flat steel-and-glass canopy, about 33 m wide on the 51 m front,
at about 18.5 to 19.6 m. All heights are estimated from the photographs; none is published. The ground falls toward
the sea, so on Via Vollaro and Viale Genoese Zerbi a dark stone basement shows below the travertine; the model stands
it on level ground at the height of the De Nava front. The 1930s courtyard is now a covered hall and is drawn solid.

`along` runs from the palace's east corner on Via Romeo south-west along the Piazza De Nava front; `out` runs from that
front north-west into the building. The front is out = 0, the back on Via Vittorio Veneto out = 41.
"""


def draw(h):
    E = (15.6514993, 38.1146727)            # the mapped east corner, at Piazza De Nava and Via Romeo
    s = h.site(221.8, E[1], E[0])
    part = h.part
    # The mapped ring keeps the De Nava front but leans its back corners 2 to 4 m off square; the imagery shows a
    # true rectangle, so the outline is drawn square on that front.
    outline = s.box(0, 51.0, 0, 41.0)
    p = []
    # The travertine block, three storeys to the cornice.
    p.append([[outline], 0, 13.0, 0, '', None, 0])
    # The cornice's projecting band.
    p.append(part(s.box(-0.4, 51.4, -0.4, 41.4), 12.4, 13.0))
    # The set-back top floor, behind its railing.
    p.append(part(s.box(4.0, 47.0, 4.0, 37.0), 13.0, 17.5))
    # The band of glazing under the canopy, and the stair block at the Via Romeo end that rises to meet it.
    p.append(part(s.box(11.0, 40.0, 9.0, 32.0), 17.5, 18.5))
    p.append(part(s.box(4.5, 9.5, 22.0, 31.0), 17.5, 19.2))
    # The 2016 canopy: a thin flat roof of steel and glass floating over the top floor.
    p.append(part(s.box(9.0, 42.0, 7.0, 34.0), 18.5, 19.6))
    # The courtyard's skylight, a lighter square raised a little in the middle of it.
    p.append(part(s.box(17.0, 35.0, 12.5, 29.5), 19.6, 20.1))
    # Its mark: the De Nava front, the canopy floating over the set-back top floor, the entrance in the middle.
    mark = ['.#########.',
            '...........',
            '.#########.',
            '.#.#.#.#.#.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#...#.#',
            '#.#.#...#.#',
            '###########']
    # Seen from Piazza De Nava: the camera looks north-west at the entrance front.
    return {'o': [outline], 'p': p, 'v': 312, 'g': mark}
