# Figures of the demo chapter. Run from the template folder: python _tools/ch1_figs.py
# Pattern for every chapter: one script per chapter, one function per figure, save('chN/NN_name', W, H).
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from figlib import *

def circuit():
    W, H = 640, 300
    # wire loop (green = line), battery (orange), resistor (blue), current arrow (red)
    P([(120, 70), (520, 70), (520, 230), (120, 230), (120, 70)], GR, 4)
    rect(95, 120, 50, 60, LO, OR); T(120, 158, 'V', 22, OR)
    T(60, 155, 'battery', 16, OR, 'middle', 'normal')
    rect(490, 115, 60, 70, LB_, BL); T(520, 158, 'R', 22, BL)
    T(590, 155, 'part', 16, BL, 'middle', 'normal')
    AR(250, 50, 390, 50, RD); T(320, 35, 'current I', 17, RD)
    N(320, 230, '1'); T(320, 275, 'I = V ÷ R', 18, IN)
    save('ch1/01_circuit', W, H)

for f in (sys.argv[1:] or ['circuit']): globals()[f]()
