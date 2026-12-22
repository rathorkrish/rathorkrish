from pathlib import Path
from html import escape
import sys

# Run from any directory. Pass the profile repository directory as argument.
root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
out = root / "assets" / "sections"
out.mkdir(parents=True, exist_ok=True)

defs = """<defs>
<linearGradient id="bg" x2="1" y2="1"><stop stop-color="#090d20"/><stop offset=".55" stop-color="#141b38"/><stop offset="1" stop-color="#10122b"/></linearGradient>
<linearGradient id="edge"><stop stop-color="#a77bff"/><stop offset=".52" stop-color="#638fff"/><stop offset="1" stop-color="#43e7ff"/></linearGradient>
<linearGradient id="top" x2="1" y2="1"><stop stop-color="#c49aff"/><stop offset="1" stop-color="#6254d5"/></linearGradient>
<linearGradient id="left" x2="1" y2="1"><stop stop-color="#5155bd"/><stop offset="1" stop-color="#22265e"/></linearGradient>
<linearGradient id="right" x2="1" y2="1"><stop stop-color="#37ddff"/><stop offset="1" stop-color="#2160b5"/></linearGradient>
<radialGradient id="halo"><stop stop-color="#6454e8" stop-opacity=".42"/><stop offset="1" stop-color="#6454e8" stop-opacity="0"/></radialGradient>
<pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#819aff" stroke-opacity=".12"/></pattern>
<filter id="glow" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>"""

def label(x, y, text, size=18, color="#d6e3ff", weight=400, family="Arial,Helvetica,sans-serif"):
    return f'<text x="{x}" y="{y}" fill="{color}" font-family="{family}" font-size="{size}" font-weight="{weight}">{escape(text)}</text>'

def cube(x, y, s):
    def pts(coords):
        return " ".join(f"{x+a*s},{y+b*s}" for a,b in coords)
    faces = [([(0,0),(1,-.5),(2,0),(1,.5)], "top"),
             ([(0,0),(1,.5),(1,1.65),(0,1.15)], "left"),
             ([(1,.5),(2,0),(2,1.15),(1,1.65)], "right")]
    return "".join(f'<polygon points="{pts(c)}" fill="url(#{g})" stroke="#9cb8ff" stroke-width="1.2" stroke-linejoin="round"/>' for c,g in faces)

def shield(x, y, s):
    return f"""<g transform="translate({x} {y}) scale({s})">
    <path d="M0 -55L57 -35V8Q53 47 0 72Q-53 47 -57 8V-35Z" fill="url(#left)" stroke="#9cafff" stroke-width="2"/>
    <path d="M0 -55L12 -63 69 -43 57 -35Z" fill="url(#top)"/>
    <path d="M57 -35L69 -43V1Q65 42 12 65L0 72Q53 47 57 8Z" fill="url(#right)"/>
    <path d="M0 -42L43 -27V7Q38 37 0 57Q-38 37 -43 7V-27Z" fill="#101c40" stroke="#56dfff" stroke-width="2"/>
    <path d="M-19 2L-5 16 23 -15" fill="none" stroke="#74f1ff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" filter="url(#glow)"/>
    </g>"""

def frame(h, n, title, art=""):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 {h}" role="img" aria-label="{escape(title)}">
    {defs}<rect x="1" y="1" width="918" height="{h-2}" rx="19" fill="url(#bg)" stroke="url(#edge)" stroke-opacity=".7"/>
    <rect x="2" y="2" width="916" height="{h-4}" rx="18" fill="url(#grid)"/>
    <ellipse cx="790" cy="{h//2}" rx="145" ry="{h//2}" fill="url(#halo)"/>
    {label(30,30, f"{n} / {title.upper()}", 13, "#70e7ff", 700, "Consolas,monospace")}
    {art}</svg>"""

def save(name, svg):
    (out / (name + ".svg")).write_text(svg + "\n", encoding="utf-8")

orbit = '<ellipse cx="793" cy="163" rx="95" ry="27" fill="none" stroke="#6589ff" stroke-opacity=".5" stroke-dasharray="4 5"/>'
about = (label(30,75,"Krishna Rathor",42,"#bda5ff",700)
    + label(30,110,"B.Tech Computer Science & Engineering · Indore, India",23,"#7de6ff",600)
    + label(30,148,"Learning software development, cybersecurity and",23)
    + label(30,178,"full-stack development through practical projects.",23)
    + orbit + '<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -5;0 0" dur="4s" repeatCount="indefinite"/>' + shield(790,106,.9) + '</g>')
save("about", frame(215,"01","About me",about))

interest = ""
for i, (title, desc) in enumerate([("Cybersecurity","Web & network security"),
                                  ("Development","Full-stack applications"),
                                  ("Learning","Cloud, databases & code")]):
    x = 24 + i*300
    interest += f'<rect x="{x}" y="49" width="286" height="111" rx="12" fill="#1b2444" stroke="#5465b0" stroke-opacity=".7"/>'
    if i == 0:
        interest += shield(x+32,99,.30)
    elif i == 1:
        interest += cube(x+15,86,14)
    else:
        interest += cube(x+15,97,14) + cube(x+15,83,14)
    interest += label(x+58,86,title,21,"#bba5ff",700)
    interest += label(x+58,114,desc,15,"#c1d4f5")
save("interests",frame(180,"02","Current interests",interest))

skills = ""
for i,(name,level,mark) in enumerate([("Java","Basic","J"),("Python","Basic","Py"),("Git","Tool","G"),("GitHub","Tool","GH")]):
    x=25+(i%2)*440
    y=48+(i//2)*76
    skills += f'<rect x="{x}" y="{y}" width="425" height="65" rx="12" fill="#192343" stroke="#5566ae"/>'
    skills += cube(x+12,y+24,14) + label(x+60,y+30,name,27,"#d5c4ff",700)
    skills += label(x+60,y+51,level,17,"#70e7ff") + label(x+360,y+39,mark,21,"#9db8ff",700)
skills += label(30,224,"UCN STACK  /  HTML  ·  CSS  ·  JavaScript  ·  Python  ·  Flask  ·  SQLite",20,"#a4dfff",600)
save("skills",frame(245,"03","Technical skills",skills))

project = (label(30,76,"UniversCyberNexus",31,"#c0a8ff",700)
    + label(30,108,"Cybersecurity education platform",20,"#73e7ff",600)
    + label(30,142,"Courses, learning resources, security tools and video content.",18)
    + label(30,174,"HTML  ·  CSS  ·  JavaScript  ·  Python  ·  Flask  ·  SQLite",16,"#a5baff",600)
    + cube(770,83,39) + cube(789,52,22))
save("project",frame(205,"04","Featured project",project))

education = (label(30,72,"B.Tech · Computer Science and Engineering",24,"#c4b0ff",700)
    + label(30,103,"Sri Aurobindo Institute of Technology, Indore",18)
    + label(30,129,"Rajiv Gandhi Proudyogiki Vishwavidyalaya (RGPV)",16,"#a9c8ff")
    + cube(765,64,35) + cube(785,43,19))
save("education",frame(155,"05","Education",education))

# Decorative trophy artwork introduces the live GitHub trophy card.
trophy = """<g transform="translate(790 66)">
<animateTransform attributeName="transform" type="translate" values="790 66;790 62;790 66" dur="4s" repeatCount="indefinite"/>
<path d="M-31 -7H-47V4Q-45 25 -23 27M31 -7H47V4Q45 25 23 27" fill="none" stroke="#55ddff" stroke-width="5"/>
<path d="M-32 -14L31 -14 25 15Q20 31 0 36Q-20 31 -25 15Z" fill="url(#left)" stroke="#b8a1ff" stroke-width="2"/>
<path d="M-32 -14L-23 -20 39 -20 31 -14Z" fill="url(#top)"/>
<path d="M31 -14L39 -20 31 12 25 15Z" fill="url(#right)"/>
<path d="M-4 33H5V48H-4Z" fill="url(#right)"/>
<path d="M-23 49L0 38 23 49 0 60Z" fill="url(#top)"/>
<path d="M-23 49L0 60 23 49V57L0 68 -23 57Z" fill="url(#left)"/>
<path d="M0 -7L4 1 13 2 6 8 8 17 0 12 -8 17 -6 8 -13 2 -4 1Z" fill="#7cf0ff" filter="url(#glow)"/>
</g>"""
save("trophies",frame(155,"06","GitHub trophies",
    label(30,76,"GitHub achievements",26,"#c4b0ff",700)
    + label(30,108,"Live trophy card below, generated from your GitHub activity.",17)
    + trophy))

network = '<g fill="none" stroke="#60dfff" stroke-width="2" stroke-opacity=".75">'
network += '<path d="M790 78L741 109M790 78L842 109M741 109L842 109"/>'
network += '</g>' + cube(770,63,20) + cube(726,105,13) + cube(827,105,13)
save("connect",frame(170,"07","Connect",
    label(30,78,"Connect with Krishna",30,"#c4b0ff",700)
    + label(30,112,"GitHub  /  @rathorkrish",21,"#73e7ff",600) + network))
