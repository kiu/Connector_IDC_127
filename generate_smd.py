#!/usr/bin/env python3

import uuid

indent = 0
rows = 0
rowsp = "00"
f = ""

def pt(str):
    global indent
    if str == ')':
        indent = indent - 1
    tabs = "\t" * indent
    print(tabs + str, file=f)
    if not str.endswith(')'):
        indent = indent + 1

def print_uuid():
    pt('(uuid "{0}")'.format(uuid.uuid4()))

def pad(num, x, y):
    pt('(pad "{0}" smd roundrect'.format(num))
    pt('(at {0} {1})'.format(x, y))
    pt('(size 2.5 0.74)')
    pt('(layers "F.Cu" "F.Mask" "F.Paste")')
    pt('(roundrect_rratio 0.245098)')
    print_uuid()
    pt(')')
    
def pads():
    for row in range(0, rows):        
        y = row * 1.27 - ((rows - 1) / 2 * 1.27)        
        pad(row * 2 + 1, -2, y)
        pad(row * 2 + 2, 2, y)

def line(layer, width, x1, y1, x2, y2):
    pt('(fp_line')
    pt('(start {0} {1})'.format(x1, y1))
    pt('(end {0} {1})'.format(x2, y2))
    pt('(stroke')
    pt('(width {0})'.format(width))
    pt('(type solid)')
    pt(')')
    pt('(layer "{0}")'.format(layer))
    print_uuid()
    pt(')')

def fab(x1, y1, x2, y2):
    line("F.Fab", "0.1", x1, y1, x2, y2)

def silk(x1, y1, x2, y2):
    line("F.SilkS", "0.12", x1, y1, x2, y2)

def court(x1, y1, x2, y2):
    line("F.CrtYd", "0.05", x1, y1, x2, y2)
    
def lines():
    h = 6.3 + (rows * 1.27)
    w = 5
    fab(-w/2, -h/2 + 0.635, -w/2, h/2)
    fab(w/2, -h/2, w/2, h/2)
    fab(-w/2 + 0.635, -h/2, w/2, -h/2)
    fab(-w/2, h/2, w/2, h/2)
    fab(-w/2 + 0.635, -h/2, -w/2, -h/2 + 0.635)

    h2 = h - 1.6
    w2 = w - 1.6
    n = 2.45 / 2    
    fab(-w2/2, -h2/2, -w2/2, -n)
    fab(-w/2, -n, -w2/2, -n)
    fab(-w2/2, h2/2, -w2/2, n)
    fab(-w/2, n, -w2/2, n)

    fab(w2/2, -h2/2, w2/2, h2/2)
    fab(-w2/2, -h2/2, w2/2, -h2/2)
    fab(-w2/2, h2/2, w2/2, h2/2)

    s = 0.2
    l = (rows / 2) * 1.27
    silk(-w/2-s, -h/2-s, -w/2-s, -l)
    silk(-w/2-s, h/2+s, -w/2-s, l)
    silk(w/2+s, -h/2-s, w/2+s, -l)
    #silk(-w/2-s, -l, -w2/2, -l)
    silk(-3.25, -l, -w2/2, -l)
    silk(w/2+s, h/2+s, w/2+s, l)
    #silk(-w/2-s, l, -w2/2, l)
    silk(-3.25, l, -w2/2, l)
    silk(-w/2-s, -h/2-s, w/2+s, -h/2-s)    
    silk(-w/2-s, h/2+s, w/2+s, h/2+s)

    x = -3.175
    t = -(rows + 1) / 2 * 1.27            
    silk(x, t, x - 0.635, t - 0.635)
    silk(x, t, x - 0.635, t + 0.635)
    silk(x - 0.635, t - 0.635, x - 0.635, t + 0.635)
    
    c = 0.5
    px = 2 + 1.25 + c
    py = (rows - 1) / 2 * 1.27 + (0.74 / 2) + c
    
    court(-w/2 - c, -h/2 - c, -w/2 - c, -py)
    court(-px, -py, -w/2 - c, -py)
    court(-px, -py, -px, py)
    court(-px, py, -w/2 - c, py)
    court(-w/2 - c, h/2 + c, -w/2 - c, py)

    court(w/2 + c, -h/2 - c, w/2 + c, -py)
    court(px, -py, w/2 + c, -py)
    court(px, -py, px, py)
    court(px, py, w/2 + c, py)
    court(w/2 + c, h/2 + c, w/2 + c, py)
    
    court(-w/2 - c, -h/2 - c, w/2 + c, -h/2 - c)
    court(-w/2 - c, h/2 + c, w/2 + c, h/2 + c)

def common():
    p = 1.27 * (3.5 + (rows / 2))
    pt('(footprint "IDC-Header_2x{0}_P1.27mm_Vertical_SMD"'.format(rowsp))
    pt('(version 20241229)')
    pt('(generator "pcbnew")')
    pt('(generator_version "9.0")')
    pt('(layer "F.Cu")')
    pt('(descr "SMD IDC box header, 2x{0}, 1.27mm pitch, double rows")'.format(rowsp))
    pt('(tags "SMD vertical IDC box header 2x{0} 1.27mm double row")'.format(rowsp))

    pt('(property "Reference" "REF**"')
    pt('(at 0 {0} 0)'.format(-p))
    pt('(layer "F.SilkS")')
    print_uuid()
    pt('(effects')
    pt('(font')
    pt('(size 1 1)')
    pt('(thickness 0.15)')
    pt(')')
    pt(')')
    pt(')')
    
    pt('(property "Value" "IDC-Header_2x{0}_P1.27mm_Vertical_SMD"'.format(rowsp))
    pt('(at 0 {0} 0)'.format(p))
    pt('(layer "F.Fab")')
    print_uuid()
    pt('(effects')
    pt('(font')
    pt('(size 1 1)')
    pt('(thickness 0.15)')
    pt(')')
    pt(')')
    pt(')')
    
    pt('(property "Datasheet" "https://www.lcsc.com/datasheet/C42372555.pdf"')
    pt('(at 0 0 0)')
    pt('(layer "F.Fab")')
    pt('(hide yes)')
    print_uuid()
    pt('(effects')
    pt('(font')
    pt('(size 1.27 1.27)')
    pt('(thickness 0.15)')
    pt(')')
    pt(')')
    pt(')')
    
    pt('(property "Description" ""')
    pt('(at 0 0 0)')
    pt('(layer "F.Fab")')
    pt('(hide yes)')
    print_uuid()
    pt('(effects')
    pt('(font')
    pt('(size 1.27 1.27)')
    pt('(thickness 0.15)')
    pt(')')
    pt(')')
    pt(')')
    
    pt('(attr smd)')
    lines()

    pt('(fp_text user "${REFERENCE}"')
    pt('(at 0 0 90)')
    pt('(layer "F.Fab")')
    print_uuid()
    pt('(effects')
    pt('(font')
    pt('(size 1 1)')
    pt('(thickness 0.15)')
    pt(')')
    pt(')')
    pt(')')
	
    pads()
    
    pt('(embedded_fonts no)')
    
    pt('(model "${{KICAD9_3DMODEL_DIR}}/Connector_IDC.3dshapes/IDC-Header_2x{0}_P2.54mm_Vertical_SMD.step"'.format(rowsp))
    pt('(offset')
    pt('(xyz 0 0 0)')
    pt(')')
    pt('(scale')
    pt('(xyz 0.5 0.5 0.5)')
    pt(')')
    pt('(rotate')
    pt('(xyz -0 -0 -0)')
    pt(')')
    pt(')')
    pt(')')

for r in range(3, 31):
    rows = r
    rowsp = "{:02d}".format(r)
    indent = 0
    print("Generating 2x{0}".format(rowsp))
    with open("Connector_IDC_127.pretty/IDC-Header_2x{0}_P1.27mm_Vertical_SMD.kicad_mod".format(rowsp), "w") as f:
        common()

