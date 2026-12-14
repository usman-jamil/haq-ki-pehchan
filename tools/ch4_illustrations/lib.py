"""Chapter 4 illustration sketches: shared drawing helpers.

Briefs: notes/prompts/ch4-claude-design.md. Run any of phone_market.py,
courtyard.py, figures.py from this folder; each writes SVG to
en/illustrations/ch4/. The drawing helpers and palette are those of
chapter 3 (tools/ch3_illustrations/lib.py), loaded here so the two
chapters stay in step.
"""
import importlib.util
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('ch3lib', os.path.join(_HERE, '..', 'ch3_illustrations', 'lib.py'))
_ch3 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ch3)
globals().update({k: v for k, v in vars(_ch3).items() if not k.startswith('__')})

OUT = os.path.join(_HERE, '..', '..', 'en', 'illustrations', 'ch4')
os.makedirs(OUT, exist_ok=True)
