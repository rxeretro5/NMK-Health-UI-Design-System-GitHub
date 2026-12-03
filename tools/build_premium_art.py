"""Build branded artwork free of application names."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "assets/premium"
dims = 'xmlns="http://www.w3.org/2000/svg"'

def write(folder, name, size, title, body):
    aspect = ' preserveAspectRatio="none"' if folder=="backgrounds" else ""
    (ROOT/folder/(name+".svg")).write_text(
        f'<svg {dims} viewBox="0 0 {size}" role="img"{aspect}><title>{title}</title>{body}</svg>\n', encoding="utf-8")

palettes = {
    "healthcare": ("#064E57","#008771","#6ADDD8","#D2F8FA"),
    "analytics": ("#12355C","#196C86","#78CEF7","#D7F9FA"),
    "technology": ("#18305E","#433B88","#91B9FA","#D3F4FF"),
    "administrative": ("#203947","#426C78","#9BD2DD","#E6F8EE"),
}
health = """<g transform="translate(888,55)">
<ellipse cx="115" cy="102" rx="124" ry="12" fill="#164c64" opacity=".25"/>
<path d="M7 54h213v48H7z" fill="#edfefe"/>
<path d="M0 49h227v10H0z" fill="#0A7180"/>
<path d="M68 41l46-29 46 29v61H68z" fill="#f9ffff"/>
<path d="M61 42l53-34 54 35" stroke="#126778" stroke-width="4" fill="none"/>
<circle cx="114" cy="42" r="11" fill="#d1fcf3"/>
<path d="M114 36v12m-6-6h12" stroke="#087A62" stroke-width="4"/>
<path d="M22 66h28v21H22zm60-5h64v41H82zm96 5h28v21h-28z" fill="url(#glass)" stroke="#0D6F7B" stroke-width="3"/>
<path d="M34 66v21m80-26v41m78-36v21" stroke="#CAF8FB" stroke-width="2"/>
<path d="M76 101h77l13 7H64z" fill="#caf6f4"/>
</g>"""
analytics = """<g transform="translate(1020,39)"><rect x="0" y="0" width="265" height="112" rx="17" fill="#102F50" fill-opacity=".82" stroke="#9FE8FF"/>
<path d="M25 24h215M25 47h215M25 70h215M25 93h215" stroke="#71ADC1" stroke-opacity=".5"/>
<path d="M27 85l50-34 46 8 38-35 38 15 40-24v78H27Z" fill="#6EE6E8" opacity=".24"/>
<path d="M27 85l50-34 46 8 38-35 38 15 40-24" stroke="#91FAEA" stroke-width="3" fill="none"/>
<g fill="#effffe"><circle cx="77" cy="51" r="4"/><circle cx="123" cy="59" r="4"/><circle cx="161" cy="24" r="4"/><circle cx="199" cy="39" r="4"/></g></g>"""
tech = """<g transform="translate(1020,45)" fill="#334576" stroke="#B6DFFF" stroke-width="2">
<path d="M36 29l88 31 86-43m-86 43 86 32M36 29L18 86l106-26" fill="none"/>
<rect x="88" y="37" width="72" height="46" rx="9"/><path d="M97 52h54m-54 15h36" stroke="#9DF8F1"/>
<circle cx="36" cy="29" r="13"/><circle cx="210" cy="17" r="13"/><circle cx="210" cy="92" r="13"/><circle cx="18" cy="86" r="9"/>
<g fill="#92F3EC" stroke="none"><circle cx="36" cy="29" r="5"/><circle cx="210" cy="17" r="5"/><circle cx="210" cy="92" r="5"/></g></g>"""
admin = """<g transform="translate(1035,44)"><rect x="35" y="0" width="175" height="109" rx="10" fill="#537E8A" stroke="#B6EAF0"/>
<rect x="0" y="15" width="189" height="103" rx="10" fill="#edfdfb"/>
<path d="M17 42h54m-54 19h101m-101 18h85m-85 18h68" stroke="#4C8490" stroke-width="4" stroke-linecap="round"/>
<circle cx="148" cy="82" r="22" fill="#c9f4e2"/><path d="M137 82l7 7 14-16" stroke="#08775E" fill="none" stroke-width="4"/>
</g>"""
glyphs = dict(zip(palettes,[health,analytics,tech,admin]))
for name,(deep,mid,sky,cold) in palettes.items():
    defs=f"""<defs>
    <linearGradient id="sky" x2="0" y2="1"><stop stop-color="{sky}"/><stop offset="1" stop-color="{cold}"/></linearGradient>
    <linearGradient id="base"><stop stop-color="#062F41"/><stop offset=".62" stop-color="{deep}"/><stop offset="1" stop-color="{mid}"/></linearGradient>
    <linearGradient id="glass" x2="0" y2="1"><stop stop-color="#C0F6FF"/><stop offset="1" stop-color="#46ACBD"/></linearGradient>
    <linearGradient id="wave"><stop stop-color="{mid}"/><stop offset="1" stop-color="{sky}"/></linearGradient>
    </defs>"""
    terrain="""<path d="M650 123L866 45l70 25 85-45 87 39 101-41 151 74 240-41v127H650z" fill="#2B7990" opacity=".63"/>
    <path d="M613 141l234-58 91 24 105-39 120 56 95-40 147 42 195-33v87H613z" fill="#2C8D89" opacity=".75"/>
    <path d="M760 148q144-64 286-9t240-15q113-34 314 0v56H760z" fill="#58B59A"/>
    <path d="M850 168q179-46 321-17t429-21v50H850z" fill="#91CDC0"/>"""
    trees=""
    if name=="healthcare":
        for x,y,k in [(864,137,1.2),(884,156,.8),(1140,150,1.15),(1197,135,.85),(1261,152,1.16),(1421,151,.85)]:
            trees+=f'<g transform="translate({x},{y}) scale({k})"><ellipse cy="10" rx="24" ry="6" fill="#2c746a" opacity=".28"/><path d="M0 10v-30" stroke="#326c5a" stroke-width="3"/><path d="M-23-13q2-16 12-16 4-14 17-10 14 1 18 16 5 13-11 15h-27q-14-1-9-5z" fill="#287c64"/><path d="M-17-21q4-10 11-8 6-12 17-3 7 2 9 10-17-5-37 1z" fill="#70ba83"/></g>'
    scenery=defs+'<rect width="1600" height="180" fill="url(#sky)"/><circle cx="1300" cy="44" r="30" fill="#EFFFE3" opacity=".76"/>'+terrain+glyphs[name]+trees
    overlay="""<path d="M0 0h530c171 4 283 84 415 139 63 26 168 38 265 41H0Z" fill="url(#base)"/>
    <path d="M498 0h68c177 13 285 89 414 137 83 30 167 39 265 43h-73c-99-6-178-18-237-42C789 77 665 9 498 0z" fill="url(#wave)" opacity=".8"/>
    <path d="M0 167c230-77 478-35 640 13H0Z" fill="#54dac2" opacity=".14"/>
    <path d="M1600 0h-80c-97 10-182 44-222 82 119-48 205-49 302-41z" fill="#077879" opacity=".38"/>"""
    write("backgrounds",name,"1600 180",name+" premium header",scenery+overlay)
    write("illustrations",name,"1600 180",name+" landscape illustration",scenery)
write("illustrations","import","144 104","Import files",'''<defs>
<linearGradient id="doc" x2="0" y2="1"><stop stop-color="#efffff"/><stop offset="1" stop-color="#b4e9f1"/></linearGradient>
<linearGradient id="chip"><stop stop-color="#0383a3"/><stop offset="1" stop-color="#31c5dd"/></linearGradient></defs>
<ellipse cx="73" cy="86" rx="61" ry="12" fill="#a9e8de" opacity=".6"/><path d="M28 16h43l22 23v48H28z" fill="url(#doc)" stroke="#095469" stroke-width="4" stroke-linejoin="round"/>
<path d="M71 16v23h22" fill="#80d9ef" stroke="#095469" stroke-width="4" stroke-linejoin="round"/>
<path d="M37 49h40m-40 9h35m-35 9h26" stroke="#2f8796" stroke-width="3" stroke-linecap="round"/>
<circle cx="99" cy="68" r="25" fill="url(#chip)" stroke="#f3ffff" stroke-width="3"/><path d="M99 82V54m-10 10 10-10 10 10" fill="none" stroke="white" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="121" cy="28" r="4" fill="#64d2c3"/><circle cx="13" cy="56" r="4" fill="#80ceee"/>''')

