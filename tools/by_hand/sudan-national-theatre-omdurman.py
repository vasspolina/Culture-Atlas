"""Sudanese National Theatre, Omdurman, on the Nile bank beside the radio and television buildings; founded 1959.

An open-air theatre: a fan of seats under the sky, walled round, facing a flat-fronted stage house with a wide
proscenium opening. From photographs of the stage front across the seats (sudanevents.com, January 2026, on its
reopening; alrakoba.net) and of the stage itself, and Esri's aerial view, where the curved rows show. The stage house
is OpenStreetMap's outline (way 814008186, named for the theatre), squared; the fan is measured from the aerial. No
height is published: 9.5 m for the stage house comes from the photograph of its front, whose width the outline gives
(29 m), and agrees with the men standing on the stage; nothing rises above the front wall, so the whole house is drawn
at that height. The stage is about 1.2 m high. The entrance block with the sign "Sudanese National Theater" is left
out: its place on the plot is not established.
`along` runs with the stage front to the north-north-east; `out` runs behind the stage, to the river.
"""


def draw(h):
    s = h.site(25.6, 15.6372404, 32.4959906)
    part = h.part
    house = [(-15, 0), (15.5, 0), (15.5, 4.7), (12, 4.7), (12, 15), (-12, 15), (-12, 4.7), (-15, 4.7)]
    fan = [(-15, 0), (-28, -47), (-14, -52.5), (0, -54.5), (14, -53), (27, -47), (37, -39), (16, 0)]
    p = [part(s.ring(fan), 0, 0.4),
         part(s.box(-10, 10, -3, 0), 0, 1.2),
         part(s.ring(house), 0, 9.5)]
    o = [s.ring(fan), s.ring(house)]
    # Its mark: the stage front, the wide opening over the stage.
    mark = ['###########',
            '###########',
            '##.......##',
            '##.......##',
            '##.......##',
            '###########']
    return {'o': o, 'p': p, 'v': 116, 'g': mark}
