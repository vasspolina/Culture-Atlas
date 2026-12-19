"""Shanghai Biennale: held at the Power Station of Art, 200 Huayanggang Road, Shanghai, since its 9th edition (2012).

The biennial has no building of its own; the Power Station of Art organises it and shows it in its galleries, and the
record's pin (31.203, 121.494) falls inside that museum's mapped rectangle, about 11 m from its centre. The Power
Station of Art is drawn by hand in power-station-of-art-shanghai.py (the converted power plant and its 165 m chimney).
Every space's building stands on the map once it is close, and a building two spaces share is drawn once only when
both carry the same drawing; a separate drawing here would stand inside the museum's and double its walls. So this
space reuses the Power Station of Art's drawing.
"""
import runpy
from pathlib import Path


def draw(h):
    return runpy.run_path(str(Path(__file__).with_name('power-station-of-art-shanghai.py')))['draw'](h)
