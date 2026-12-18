"""Teatro Comunale di Bologna, Largo Respighi 1 (Antonio Galli Bibiena, 1756 to 1763; stage rebuilt by Armando Villa
after the fire of 1931; front on Piazza Verdi completed by Umberto Rizzi, 1933 to 1937).

OpenStreetMap maps the theatre as three pieces with no heights: the theatre itself (way 148753535), the arcade that
wraps its front and both ends (148753067, wrongly tagged as apartments) and the stage house behind (148753021). Their
union is the outline here. The parts come from photographs on Wikimedia Commons ("Bologna Teatro Comunale Esterno 1"
and "2", "Bologna, Teatro Comunale", "Piazza Giuseppe Verdi - Teatro Comunale (Bologna)": the front from the piazza
and from the Largo Respighi corner) and from Esri aerial imagery (the hipped roof of the front block with its terrace,
the large hipped roof of the auditorium behind, the stage house under a separate roof of newer tiles, and stepped
terraces along Largo Respighi). The front is an arcade of some thirteen bays, about 4.3 m each, carrying a terrace with
a balustrade; behind it the upper storey of tall arched windows, set back, under a low hipped roof.
No heights are published. Estimated from the photographs, scaled by people and by the bay width: the terrace at about
8.5 m (balustrade to 9.5), the cornice of the front block at 16.5 m. Estimated without a photograph that shows them:
the auditorium walls (21 m, roof to 26 m), the stage house (31 m with its roof) and the stepped block on Largo
Respighi (to 25 m, as it shows above the front in the corner views). Plan positions are from the mapped outline.
`along` runs west-south-west along the front on Piazza Verdi, from the east corner (0) to the Largo Respighi corner
(56); `out` runs north-north-west from the front into the block, to the back of the stage house at out = 67.
"""


def draw(h):
    s = h.site(242, 44.49644, 11.351029)
    part = h.part
    p = []
    # The arcade on Piazza Verdi and its returns along both ends, roofed by the terrace and its balustrade.
    p.append(part(s.box(0, 56.2, 0, 4.5), 0, 9.5))
    p.append(part(s.box(0, 5.5, 4.5, 24.2), 0, 9.5))
    p.append(part(s.box(50.8, 55.8, 4.5, 24.4), 0, 9.5))
    # The front block: the foyer storey with the arched windows, set back behind the terrace, under a low hipped roof.
    p.append(part(s.box(5.5, 50.8, 4.5, 20.0), 0, 19.5, 3.0, 'hipped'))
    p.append(part(s.box(5.5, 13.0, 20.0, 26.6), 0, 16.5))
    p.append(part(s.box(13.0, 18.6, 20.0, 24.0), 0, 16.5))
    # The auditorium (bell-shaped, four tiers of boxes and the gallery) under one big hipped roof.
    p.append(part(s.box(18.6, 50.8, 20.0, 42.6), 0, 26.0, 5.0, 'hipped'))
    # The stage house behind it, rebuilt in the 1930s.
    p.append(part(s.box(20.2, 47.6, 42.6, 66.8), 0, 31.0, 2.5, 'hipped'))
    # Along Largo Respighi, between the front and the stage: a link and the block of stepped terraces.
    p.append(part(s.box(48.0, 51.1, 24.2, 34.9), 0, 17.0))
    p.append(part(s.box(48.0, 56.8, 34.9, 52.5), 0, 17.0))
    p.append(part(s.box(48.0, 54.6, 34.9, 52.5), 17.0, 21.0))
    p.append(part(s.box(48.0, 52.4, 36.5, 51.0), 21.0, 25.0))
    outline = s.ring([(0, 0), (56.2, 0), (56.4, 5.8), (55.1, 5.9), (55.7, 24.4), (51.2, 24.2), (51.1, 34.7), (56.9, 34.9),
                      (56.5, 52.5), (47.8, 52.6), (47.4, 66.8), (20.2, 66.8), (20.3, 42.5), (18.2, 43.0), (18.6, 19.6),
                      (13.1, 19.6), (13.0, 26.8), (6.6, 26.6), (6.3, 23.9), (1.5, 24.2), (0.6, 4.9), (0, 4.9)])
    # Its mark: the front on Piazza Verdi, the low roof, the arched windows, the terrace and the arcade.
    mark = ['.#########.',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from Piazza Verdi: the front faces south-south-east, so the camera looks north-north-west.
    return {'o': [outline], 'p': p, 'v': 332, 'g': mark}
