"""Print the WCAG 2 contrast of the theme colors. Usage: python3 tools/contrast.py themes/sakura-flower-color-theme.json"""
import json, sys
t = json.load(open(sys.argv[1]))
def lum(h):
    h=h.lstrip('#')[:6]; c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    c=[x/12.92 if x<=0.03928 else ((x+0.055)/1.055)**2.4 for x in c]
    return 0.2126*c[0]+0.7152*c[1]+0.0722*c[2]
def cr(a,b):
    la,lb=sorted([lum(a),lum(b)],reverse=True); return (la+0.05)/(lb+0.05)
bg = t['colors']['editor.background']
seen = {}
for tc in t['tokenColors']:
    fg = tc['settings'].get('foreground')
    if fg: seen.setdefault(fg, tc['name'])
print(f"Editor background {bg}")
for fg,name in seen.items():
    r=cr(fg,bg); print(f"{fg}  {r:5.2f}:1  {'AA ok' if r>=4.5 else 'below 4.5'}  {name}")
pairs=[('sideBar.foreground','sideBar.background'),('statusBar.foreground','statusBar.background'),('tab.inactiveForeground','tab.inactiveBackground'),('editorLineNumber.foreground','editor.background'),('button.foreground','button.background'),('badge.foreground','badge.background'),('terminal.foreground','terminal.background')]
print("\nInterface")
for f,b in pairs:
    c=t['colors']; print(f"{f}: {cr(c[f],c[b]):.2f}:1")
