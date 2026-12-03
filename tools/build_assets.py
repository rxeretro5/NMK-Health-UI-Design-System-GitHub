"""Generate the authored NMK vectors and central token exports."""
from pathlib import Path
import json
import colorsys

ROOT = Path(__file__).resolve().parents[1]

def write(name, data):
    path = ROOT / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(data + '\n', encoding='utf-8')

def dump(name, data):
    write(name, json.dumps(data, ensure_ascii=False, indent=2))

def svg(name, width, height, body, title, extra=''):
    write(name, f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" {extra}><title>{title}</title>{body}</svg>')

light = dict(primary='#007254', secondary='#075663', accent='#006C8D', success='#006446', warning='#784500',
             danger='#AC243B', information='#075B80', background='#EDF6F6', surface='#FFFFFF', border='#C5D9DE',
             textPrimary='#102D39', textSecondary='#31505D', textMuted='#4C6470', hover='#005D45',
             active='#004A38', disabled='#E0E9EB', focus='#00638D', selection='#CEF3E5',
             onPrimary='#FFFFFF', onDanger='#FFFFFF', borderStrong='#68868F', surfaceTint='#F3FAFA',
             console='#092A30', consoleText='#9CF7DA', accentSoft='#DFF5FC', warningSoft='#FFF1CF', dangerSoft='#FDE9EB')
dark = dict(primary='#64E5B6', secondary='#84D8DD', accent='#86DFFF', success='#81EBC4', warning='#FFCE77',
            danger='#FFA8B4', information='#8ADCFD', background='#0A1D24', surface='#112930', border='#37545D',
            textPrimary='#F1FAFA', textSecondary='#BBD7DC', textMuted='#A3BFC6', hover='#8CF1CD',
            active='#A8F8DA', disabled='#253C43', focus='#87DBFF', selection='#204D48',
            onPrimary='#083829', onDanger='#4A1020', borderStrong='#7D9BA4', surfaceTint='#16343B',
            console='#06171B', consoleText='#9CF7DA', accentSoft='#1B3D4E', warningSoft='#42351D', dangerSoft='#432734')

shade_names = (50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950)
levels = (.97, .93, .86, .76, .64, .50, .40, .31, .23, .15, .09)
shades = {}
for family, hue, saturation in [('emerald',.44,.75), ('teal',.52,.75), ('mint',.45,.52), ('sky',.55,.76), ('slate',.56,.22)]:
    shades[family] = {str(i): '#'+''.join(f'{round(x*255):02X}' for x in colorsys.hls_to_rgb(hue,l,saturation)) for i,l in zip(shade_names,levels)}
shades['neutral'] = {'50':'#FFFFFF', '950':'#07171B'}
def describe(color):
    return {'hex': color, 'rgb': list(bytes.fromhex(color[1:]))}
modes = {'light': light, 'dark': dark}
tokens = {'version':'1.0.0','modes': modes,'shades':shades,
          'space': {str(i): i for i in (4,8,12,16,20,24,32,40,48,64)}, 'radius': {'sm':6,'md':10,'lg':16,'xl':24},
          'borderWidth':{'default':1,'focus':2},'controlHeight':{'compact':32,'default':40,'large':48},
          'iconSize':[16,20,24,32,48], 'breakpoints':{'stack':760,'wide':1100},
          'grid':{'columns':12,'gap':16,'pageMaxWidth':1600},'shadow':{'card':'0 10px 28px #082b3310','pop':'0 16px 36px #061b3940'},
          'font':{'ui':['Noto Sans Thai','Segoe UI','Leelawadee UI','Tahoma','sans-serif'],
                  'mono':['Consolas','Leelawadee UI','Tahoma','monospace'],
                  'roles':{'display':[40,1.25,700],'page':[30,1.35,700],'section':[20,1.45,700],'body':[15,1.6,400],
                           'button':[14,1.4,600],'label':[14,1.4,600],'table':[14,1.6,400],'caption':[12,1.55,400],
                           'status':[13,1.45,600],'console':[14,1.6,400]}}}
dump('design_tokens/design_tokens.json',tokens)
dump('design_tokens/colors.json',{'modes':{m:{k:describe(v) for k,v in pairs.items()} for m,pairs in modes.items()},
                                  'shades':{f:{k:describe(v) for k,v in pairs.items()} for f,pairs in shades.items()}})
write('design_tokens/colors.py', '''"""Design tokens loader. Copy this file and design_tokens.json together."""
import json
from pathlib import Path

TOKENS = json.loads(Path(__file__).with_name("design_tokens.json").read_text(encoding="utf-8"))

def colors(mode="light"):
    return TOKENS["modes"][mode].copy()
''')
def kebab(key):
    return ''.join('-'+c.lower() if c.isupper() else c for c in key)
css = [f'{selector}{{'+''.join(f'--{kebab(k)}:{v};' for k,v in modes[m].items())+'}' for m,selector in
       [('light',':root,[data-theme="light"]'),('dark','[data-theme="dark"]')]]
css.append(':root{'+''.join(f'--space-{k}:{v}px;' for k,v in tokens['space'].items())+
           ''.join(f'--radius-{k}:{v}px;' for k,v in tokens['radius'].items())+
           '--font-ui:"Noto Sans Thai","Segoe UI","Leelawadee UI",Tahoma,sans-serif;'+
           '--font-mono:Consolas,"Leelawadee UI",Tahoma,monospace;'+
           ''.join(f'--height-{k}:{v}px;' for k,v in tokens['controlHeight'].items())+
           ''.join(f'--shadow-{k}:{v};' for k,v in tokens['shadow'].items())+'}')
write('design_tokens/variables.css','\n'.join(css))
write('showcase/token-data.js','window.NMK_TOKENS = '+json.dumps(tokens,ensure_ascii=False)+';')

records = []
geometry = set()
for line in (ROOT/'tools/icon_shapes.txt').read_text(encoding='utf-8').splitlines():
    if line.startswith('['):
        group = line[1:-1]
    elif line:
        name, path = line.split('|',1)
        assert path not in geometry, name
        geometry.add(path)
        file = f'assets/icons/{group}/{name}.svg'
        svg(file,24,24,f'<path d="{path}"/>',name,
            'fill="none" stroke="currentColor" stroke-width="1.75" stroke-linejoin="round" stroke-linecap="round"')
        records.append({'name':name,'group':group,'path':file,'style':'outline'})
assert len(records) >= 150, len(records)
for group,name,shape in [
    ('general','home','<path d="M2 11l10-9 10 9h-3v10h-5v-7h-4v7H5V11z"/>'),
    ('general','star','<path d="M12 2l3 6.2 7 .9-5 4.8 1.2 7-6.2-3.3L5.8 21 7 14 2 9l7-1z"/>'),
    ('healthcare','medical-cross','<path d="M9 3h6v6h6v6h-6v6H9v-6H3V9h6z"/>'),
    ('geography','location','<path fill-rule="evenodd" d="M12 2a8 8 0 0 1 8 8c0 5-8 12-8 12S4 15 4 10a8 8 0 0 1 8-8zm0 5a3 3 0 1 0 0 6 3 3 0 0 0 0-6z"/>'),
    ('status','success','<path fill-rule="evenodd" d="M12 2a10 10 0 1 1 0 20 10 10 0 0 1 0-20zm-1.4 14.3 6.5-7.1-1.5-1.4-5.1 5.5-2.1-2.1-1.5 1.5z"/>'),
    ('status','warning','<path fill-rule="evenodd" d="M12 2L1 21h22zm-1 7v6h2V9zm0 8v2h2v-2z"/>')]:
    file = f'assets/icons/{group}/{name}-filled.svg'
    svg(file,24,24,shape,name+' filled','fill="currentColor"')
    records.append({'name':name+'-filled','group':group,'path':file,'style':'filled'})
dump('assets/icons/manifest.json',records)
write('showcase/icon-data.js','window.NMK_ICONS = '+json.dumps(records)+';')

def mark(bg, fg, accent, general=False):
    trace = ('<path d="M37 80l23-13 20 11 27-16" fill="none" stroke-width="5"/><circle cx="37" cy="80" r="4"/>'
             '<circle cx="60" cy="67" r="4"/><circle cx="80" cy="78" r="4"/><circle cx="107" cy="62" r="4"/>') if general else (
             '<path stroke="none" d="M82 28h13v10h10v13H95v10H82V51H72V38h10z"/>'
             '<path d="M87 67v15h15" fill="none" stroke-width="4"/><circle stroke="none" cx="105" cy="82" r="5"/>')
    return (f'<rect x="4" y="4" width="120" height="120" rx="30" fill="{bg}"/>'
            f'<g fill="none" stroke="{fg}" stroke-width="5" stroke-linecap="round">'
            '<path d="M75 55c0 5-10 9-23 9s-23-4-23-9 10-9 23-9 23 4 23 9zm-46 0v33c0 5 10 10 23 10 9 0 17-2 21-6M29 72c0 5 10 9 23 9 7 0 14-1 18-4"/></g>'
            f'<g fill="{accent}" stroke="{accent}" stroke-linecap="round" stroke-linejoin="round">{trace}</g>')
for name in ('primary','horizontal','vertical','symbol','monochrome','white','dark','light-mode','dark-mode','general-technology'):
    bg,fg,ac,ink = '#07535A','#E2FBF4','#6CF4BC','#133946'
    if name == 'white':
        bg,fg,ac,ink = 'none','#FFFFFF','#FFFFFF','#FFFFFF'
    elif name in ('monochrome','dark'):
        bg,fg,ac,ink = ('none','#14343D','#14343D','#14343D') if name=='monochrome' else ('#102A33','#EDFDFB','#76FFCE','#102A33')
    elif name=='dark-mode':
        bg,fg,ac,ink = '#104750','#EFFDF9','#64E5B6','#EAFBF6'
    elif name=='light-mode':
        bg,fg,ac,ink = '#D9F8EF','#06504D','#007254','#133946'
    body = mark(bg,fg,ac,name=='general-technology')
    if name == 'horizontal':
        body = f'<g transform="translate(1 1) scale(.68)">{body}</g><text x="104" y="57" font-family="Segoe UI, sans-serif" font-size="36" font-weight="700" fill="{ink}">NMK Health UI</text>'
        dims = (385,88)
    elif name in ('primary','light-mode','dark-mode'):
        body += f'<g font-family="Segoe UI, sans-serif" fill="{ink}"><text x="148" y="65" font-size="38" font-weight="700">NMK Health UI</text><text x="150" y="94" font-size="16" letter-spacing="2">{"DESIGN SYSTEM" if name=="primary" else "HEALTHCARE TECHNOLOGY"}</text></g>'
        dims = (455,128)
    elif name=='vertical':
        body = f'<g transform="translate(71)">{body}</g><text x="135" y="163" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="28" font-weight="700" fill="{ink}">NMK Health UI</text>'
        dims = (270,185)
    else:
        dims = (128,128)
    svg(f'brand/logos/{name}.svg',*dims,body,'NMK Health UI '+name)

def landscape(kind):
    tech = kind=='technology'
    analytics = kind=='analytics'
    base = '#07536B' if tech else '#07505B'
    body = (f'<defs><linearGradient id="sky"><stop stop-color="#62DAD9"/><stop offset=".53" stop-color="#A7EEF3"/><stop offset="1" stop-color="#3EBCCB"/></linearGradient>'
            f'<linearGradient id="front"><stop stop-color="#063A48"/><stop offset=".57" stop-color="{base}"/><stop offset="1" stop-color="#087D70"/></linearGradient>'
            '<linearGradient id="wave"><stop stop-color="#06A783"/><stop offset="1" stop-color="#7FF4D7"/></linearGradient>'
            '<linearGradient id="glass" x2="0" y2="1"><stop stop-color="#C2FAF9"/><stop offset="1" stop-color="#278E9C"/></linearGradient></defs>'
            '<rect width="1600" height="400" fill="url(#sky)"/>'
            '<circle cx="1190" cy="105" r="54" fill="#D9F9E6" opacity=".85"/>')
    for x,y,s in [(780,93,.8),(1000,60,1),(1320,115,.7),(1420,69,1.1)]:
        body += f'<path transform="translate({x} {y}) scale({s})" d="M-52 14Q-48 0-29 2Q-23-21 1-10Q16-12 23 0Q42-4 54 14Z" fill="#E8FFFF" opacity=".63"/>'
    body += ('<path d="M460 241L690 119Q717 101 753 117l144 54 105-62q21-15 51 2l132 75 165-62q30-13 58 4l192 108v164H460Z" fill="#4698AE"/>'
             '<path d="M420 280l360-105q32-12 73 8l118 51 149-62q31-13 50 0l127 64 150-51 153 57v158H420Z" fill="#3A8F92"/>'
             '<path d="M450 307q161-123 358-65t355 13q221-100 437-7v152H450Z" fill="#58B792"/>'
             '<path d="M465 348q248-120 501-67t379-16q134-47 255 3v132H465Z" fill="#8ED0AB"/>'
             '<path d="M928 380q125-90 267-69c54 10 70 55 181 89h-180q-40-45-104-44-57-1-104 44z" fill="#CAEEE7" opacity=".75"/>')
    if not tech and not analytics:
        body += ('<g transform="translate(1000 159)"><path d="M-12 144h269l43 14H-34z" fill="#164F54" opacity=".25"/>'
                 '<rect x="0" y="60" width="255" height="84" rx="3" fill="#F0FBFD"/><path d="M-8 68h269V54H-8Z" fill="#1A7783"/>'
                 '<path d="M71 51l52-37 58 36v94H71Z" fill="#FFFFFF"/><path d="M62 52l60-42 68 41" fill="none" stroke="#157681" stroke-width="7"/>'
                 '<circle cx="124" cy="51" r="15" fill="#E0F9F0"/><path d="M124 42v18m-9-9h18" stroke="#07835E" stroke-width="6"/>'
                 '<path d="M94 144V87h62v57m-31-57v57M14 83h44v40H14zm181 0h44v40h-44z" fill="url(#glass)" stroke="#137282" stroke-width="4"/>'
                 '<path d="M36 83v40m181-40v40M7 128h57m125 0h57" stroke="#D9F8F3" stroke-width="3"/>'
                 '<path d="M76 144h95l16 9H60z" fill="#BCE5E0"/></g>')
        for x,y,s in [(901,266,.7),(939,282,.9),(975,298,.65),(1292,289,1.05),(1355,272,.77),(1392,280,.6),(1480,289,.8),(835,281,.55)]:
            body += f'<g transform="translate({x} {y}) scale({s})"><ellipse cy="28" rx="40" ry="8" fill="#196B63" opacity=".25"/><path d="M-3 27V-16h6v43z" fill="#347F67"/><path d="M-36 -12q-2-25 17-25 10-23 25-11 25-6 31 22 14 24-11 30H-18q-28-1-18-16z" fill="#197C66"/><path d="M-27-20q2-16 15-16 9-18 23-10 18 5 18 21-26-9-56 5z" fill="#61BE82"/></g>'
    else:
        body += ('<g fill="#C6FFF2" opacity=".3"><rect x="1010" y="132" width="365" height="177" rx="22"/><rect x="1375" y="165" width="130" height="138" rx="20"/></g>'
                 '<g stroke="#ECFFFB" fill="none" stroke-width="5">')
        body += ('<path d="M1051 270l63-47 61 21 60-75 52 28 48-32"/><path d="M1415 262v-44m28 44v-57m28 57v-82"/>' if analytics else
                 '<path d="M1063 224l78-47 76 63 85-53 140 48"/><circle cx="1063" cy="224" r="9"/><circle cx="1141" cy="177" r="9"/><circle cx="1217" cy="240" r="9"/><circle cx="1302" cy="187" r="9"/><circle cx="1442" cy="235" r="9"/>')
        body += '</g>'
    if kind!='landscape':
        body += ('<path d="M0 0h540c209 0 286 140 455 264 143 106 336 124 605 136H0Z" fill="url(#front)"/>'
                 '<path d="M518 0h44c197 12 285 151 446 269 142 106 319 119 592 131h-180c-218-12-342-40-441-113C814 166 729 19 518 0z" fill="url(#wave)" opacity=".66"/>'
                 '<path d="M0 336C217 219 488 310 672 400H0Z" fill="#198978" opacity=".31"/>')
    return body
for name,kind in [('healthcare-header','health'),('technology-header','technology'),('analytics-header','analytics'),('mountain-healthcare','landscape')]:
    svg(f'assets/backgrounds/{name}.svg',1600,400,landscape(kind),name)
svg('assets/backgrounds/splash-screen.svg',1600,900,
    '<defs><linearGradient id="s" x2="0" y2="1"><stop stop-color="#0D697A"/><stop offset="1" stop-color="#082A3C"/></linearGradient>'
    '<radialGradient id="glow"><stop stop-color="#AEFFEB" stop-opacity=".3"/><stop offset="1" stop-color="#AEFFEB" stop-opacity="0"/></radialGradient></defs>'
    '<rect width="1600" height="900" fill="url(#s)"/><ellipse cx="800" cy="330" rx="630" ry="390" fill="url(#glow)"/>'
    '<g fill="none" stroke="#B5F9F1" opacity=".23"><circle cx="800" cy="336" r="166"/><circle cx="800" cy="336" r="218" stroke-dasharray="10 10"/><path d="M800 118V61m0 492v58m-218-275h-85m521 0h85"/></g>'
    '<path d="M0 777Q206 593 539 714t498-10q231-111 563 57v139H0Z" fill="#146F77"/>'
    '<path d="M0 809q241-145 558-17t522-16q282-142 520 34v90H0Z" fill="#19A68B" opacity=".62"/>'
    '<path d="M0 857q255-100 586-2t519-12q262-105 495-7v64H0Z" fill="#6CE7C3" opacity=".53"/>','Brand-neutral launch background')
svg('assets/backgrounds/gradient.svg',1600,400,'<defs><linearGradient id="g"><stop stop-color="#053944"/><stop offset=".62" stop-color="#007B69"/><stop offset="1" stop-color="#64DAC3"/></linearGradient></defs><rect width="1600" height="400" fill="url(#g)"/>','Emerald gradient')
svg('assets/patterns/abstract-wave.svg',1000,180,'<path d="M0 118q117-79 260-14t297 26q120-56 234-32t209-36v118H0Z" fill="#73D8C4" opacity=".28"/><path d="M0 142q141-73 277-12t316 20q141-49 244-24t163-23v77H0Z" fill="#20AFC0" opacity=".17"/>','Abstract wave')
illustrations={
'hospital': '<path d="M105 114V61l55-31 55 31v53m-126 0h142M148 114V79h24v35m-12-66v17m-8-8h16m-38 38h6m48 0h6"/>',
'database':'<ellipse cx="155" cy="50" rx="44" ry="15"/><path d="M111 50v57c0 9 20 16 44 16s44-7 44-16V50m-88 27c0 9 20 16 44 16s44-7 44-16m16-10h31m-16-12 16 12-16 12"/>',
'import-file':'<path d="M113 122V39h55l26 26v57zm55-83v26h26m-66 42h51M221 103V53m-18 17 18-17 18 17"/>',
'empty-state':'<path d="M102 94l21-48h74l21 48v29H102zM102 94h37l7 12h28l7-12h37m-89-30h62"/>',
'no-data':'<path d="M108 45v75h110m-89-21V81m28 18V69m28 30V50m25 49V61" stroke-dasharray="9 10"/>',
'search-not-found':'<circle cx="148" cy="74" r="34"/><path d="M172 98l33 29m-73-69 31 31m0-31-31 31"/>',
'success':'<circle cx="160" cy="79" r="47"/><path d="M135 80l18 18 34-39"/>',
'error':'<path d="M160 29l53 94H107zm0 34v29m0 15h.1"/>'}
for name,shape in illustrations.items():
    stroke = '#A82A41' if name=='error' else '#06655D'
    svg(f'assets/illustrations/{name}.svg',320,160,
        '<path fill="#E0F7F3" d="M28 101C30 49 90 19 159 35q70-25 115 22 45 59-39 72H71q-46-4-43-28z"/>'
        '<circle cx="82" cy="55" r="6" fill="#4BCDB9"/><circle cx="246" cy="44" r="9" fill="#96E1FA"/>'
        f'<g stroke="{stroke}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none">{shape}</g>',name)
print(len(geometry),'unique icon shapes;',len(records),'total SVG icons')

