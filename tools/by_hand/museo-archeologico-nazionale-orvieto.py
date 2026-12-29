"""Museo Archeologico Nazionale di Orvieto, on the ground floor of the Papal Palaces beside the cathedral. The palaces are already
drawn, with Palazzo Soliano, for the cathedral museum that shares them, so this record shows the same drawing."""
import runpy
from pathlib import Path

draw = runpy.run_path(str(Path(__file__).with_name('museo-opera-del-duomo-orvieto.py')))['draw']
