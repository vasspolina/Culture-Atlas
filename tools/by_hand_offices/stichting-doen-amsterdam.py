"""The same building as vriendenloterij-n-v-amsterdam: one drawing for both."""
import runpy
from pathlib import Path


def draw(h):
    return runpy.run_path(str(Path(__file__).with_name('vriendenloterij-n-v-amsterdam.py')))['draw'](h)
