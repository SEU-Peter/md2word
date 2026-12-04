#!/usr/bin/env python3
"""Build the shared README layout with project-specific, self-contained SVG art."""
import argparse
from copy import deepcopy
import html
import json
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SVG = 'http://www.w3.org/2000/svg'
ET.register_namespace('', SVG)
MARK = 'M50 40C40 31 33 25 25 25C16 25 11.5 31 11.5 38.5C11.5 46 17.5 52.5 25 52.5C34 52.5 41.5 46 50 40C58.5 33.5 66 25 75 25C84 25 88.5 31 88.5 38.5C88.5 46 82.5 52.5 75 52.5C66 52.5 58.5 46 50 40M50 40V79'


def text(x, y, value, color, size=22, anchor='start', weight=400):
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{html.escape(value)}</text>'


def palette(config, dark):
    p = dict(config['palette'])
    if dark:
        p.update(bg=p['dark_bg'], paper=p['dark_paper'], ink='#edf0e9', muted='#b2bdad', line=p['dark_line'], accent=p['soft'], grid=p['dark_line'])
    else:
        p.update(paper='#ffffff', grid=p['line'])
    return p


def icon(name, x, y, size, color):
    source = ROOT / 'docs/assets/icons/source'
    manifest = json.loads((source / 'manifest.json').read_text())
    root = ET.parse(source / (manifest['icons'][name] + '.svg')).getroot()
    children = ''.join(ET.tostring(child, encoding='unicode') for child in root)
    return f'<g transform="translate({x} {y}) scale({size/24})" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{children}</g>'


def art(kind, p):
    """Small original illustrations on a 180 × 120 grid, reused by the flow guide."""
    a, ink, soft, paper, grid = p['accent'], p['ink'], p['soft'], p['paper'], p['grid']
    def rect(x, y, w, h, fill, rx=6, stroke=grid, sw=1.6):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
    def path(d, stroke=a, sw=2.3, fill='none'):
        return f'<path d="{d}" stroke="{stroke}" stroke-width="{sw}" fill="{fill}"/>'
    if kind in ('table', 'clean', 'sheets'):
        pieces = []
        if kind == 'sheets':pieces += [rect(30, 12, 128, 85, soft), rect(23, 19, 128, 85, paper)]
        pieces += [rect(16, 26, 128, 85, paper), rect(18, 28, 124, 18, soft, 4, 'none')]
        for y in (48, 68, 88):pieces += [path(f'M16 {y}H144',grid,1.2)]
        for x in (48, 80, 112):pieces += [path(f'M{x} 26V111',grid,1.2)]
        if kind == 'clean':pieces += [path('m125 90 9 9 20-24',a,5)]
        return ''.join(pieces)
    if kind in ('document', 'list', 'code'):
        pieces = [path('M42 8H119l24 24v77H42Z',grid,1.7,paper), path('M119 8v24h24',grid,1.7)]
        if kind == 'code':
            pieces += [text(92, 64, '</>', a, 28, 'middle', 600),path('M59 82h66M59 94h48',grid,2)]
        else:
            for y in (49, 68, 87):
                pieces += [path(f'M71 {y}h52',grid,2)]
                pieces += [path(f'm55 {y-2} 4 4 6-8',a,2)] if kind == 'list' else [path(f'M55 {y}h8',a,2)]
        return ''.join(pieces)
    if kind == 'photo':
        return rect(20, 15, 142, 95, paper) + rect(29, 24, 124, 67, soft,4,'none') + f'<circle cx="122" cy="40" r="10" fill="{a}" opacity=".7"/>' + path('m30 89 37-39 28 25 17-17 40 31',a,2,soft) + path('M53 102h75',grid,2)
    if kind == 'calendar':
        parts=[rect(25, 20, 130, 90, paper),rect(27,22,126,23,soft,4,'none'),path('M51 10v25M129 10v25',a,4)]
        for y in (61,80,98):
            for x in (47,73,99,125):parts.append(f'<circle cx="{x}" cy="{y}" r="3" fill="{grid}"/>')
        parts.append(f'<circle cx="125" cy="80" r="10" fill="none" stroke="{a}" stroke-width="3"/>')
        return ''.join(parts)
    if kind == 'clock':
        return f'<circle cx="86" cy="61" r="48" fill="{paper}" stroke="{grid}" stroke-width="2"/><circle cx="86" cy="61" r="38" fill="{soft}" opacity=".45"/>' + path('M86 33v30l23 12',a,4) + path('M86 18v7M86 97v7M43 61h7M122 61h7',grid,2) + f'<circle cx="86" cy="61" r="4" fill="{a}"/>'
    if kind == 'folder':
        return path('M20 31V16h54l17 15h68v75H20Z',grid,1.7,soft) + rect(35,12,96,77,paper,5) + path('M48 30h69M48 44h57M48 58h69',grid,2) + path('M17 53h144l-9 56H25Z',a,1.7,soft)
    if kind == 'chart':
        return rect(20,15,140,95,paper)+path('M41 35v55h99',grid,1.8)+f'<rect x="55" y="65" width="17" height="25" rx="3" fill="{soft}"/><rect x="83" y="48" width="17" height="42" rx="3" fill="{a}" opacity=".6"/><rect x="111" y="32" width="17" height="58" rx="3" fill="{a}"/>'
    if kind == 'media-stack':
        return rect(30,6,146,90,soft)+rect(23,12,146,90,paper)+art('media',p)
    if kind == 'media':
        return rect(16,18,146,90,paper)+rect(25,27,128,52,soft,4,'none')+path('m81 39 22 15-22 15Z',a,1,a)+path('M29 93h115',grid,2)+f'<circle cx="94" cy="93" r="5" fill="{a}"/>'
    if kind == 'grid':
        pieces=[]
        for row in range(2):
            for col in range(3):
                x,y=22+48*col,20+46*row
                pieces += [rect(x,y,38,35,soft if col==0 else paper,7),path(f'M{x+9} {y+13}h20M{x+9} {y+23}h13',a,1.8)]
        return ''.join(pieces)
    if kind == 'search':
        return rect(18,16,125,85,paper)+path('M33 36h89M33 54h73M33 72h57',grid,2)+f'<circle cx="126" cy="74" r="25" fill="{soft}" stroke="{a}" stroke-width="2.4"/>'+path('m144 93 21 19',a,7)
    if kind == 'bank':
        return path('M18 42 90 10l72 32Z',a,2,soft)+path('M20 107h140M26 96h128',a,3)+''.join(rect(x,48,18,45,paper,2,a,2) for x in (39,81,123))
    if kind == 'leaf':
        return path('M35 101C8 35 67 12 151 12c0 83-45 111-116 89Z',a,2,soft)+path('M27 111 127 34M62 77l-7-31M88 57l30 7',a,2.5)
    raise ValueError('Unknown illustration: '+kind)


def large_illustration(kind, p):
    """Editorial covers: distinct tools on an overlapping paper composition."""
    a, ink, soft, paper = p['accent'], p['ink'], p['soft'], p['paper']
    base = [f'<path d="M772 159C768 85 861 40 970 72M1048 268c58-5 85-38 78-81" fill="none" stroke="{a}" stroke-width="1.2" stroke-dasharray="3 7" opacity=".4"/>', '<g transform="translate(803 67) rotate(-7 130 110)">', f'<rect x="9" y="11" width="266" height="211" rx="19" fill="{ink}" opacity=".10"/>', f'<rect width="266" height="211" rx="19" fill="{soft}" stroke="{a}" stroke-width="1.5"/>']
    if kind == 'photo':
        base += [f'<rect x="17" y="17" width="232" height="160" rx="10" fill="{paper}"/>', f'<g transform="translate(0 -4) scale(1.48)">{art("photo",p)}</g>',text(132,195,'BASE64 → PHOTO',a,12,'middle',600)]
    elif kind == 'clock':
        base += [f'<path d="M61 193V89a72 72 0 0 1 144 0v104Z" fill="{paper}" stroke="{a}" stroke-width="1.7"/>',f'<g transform="translate(10 6) scale(1.43)">{art("clock",p)}</g>',text(133,181,'Reminder',a,17,'middle',500)]
    elif kind == 'calendar':
        base += [f'<g transform="translate(-2 2) scale(1.5)">{art("calendar",p)}</g>',text(133,191,'DATES, IN VIEW.',a,12,'middle',600)]
    elif kind == 'folder':
        base += [f'<g transform="translate(-2 6) scale(1.5)">{art("folder",p)}</g>',text(133,194,'FILE / REGISTER',a,12,'middle',600)]
    elif kind == 'document':
        base += [f'<g transform="translate(-13 -2) scale(1.65)">{art("document",p)}</g>',f'<rect x="161" y="36" width="74" height="67" rx="13" fill="{a}"/>',text(198,83,'W',paper,42,'middle',600)]
    elif kind == 'search':
        base += [f'<g transform="translate(-1 -2) scale(1.52)">{art("search",p)}</g>',text(133,191,'TITLE · DATE · LINK',a,12,'middle',600)]
    elif kind == 'bank':
        base += [f'<g transform="translate(0 0) scale(1.48)">{art("bank",p)}</g>',text(133,191,'ACCOUNTS, IN ORDER.',a,12,'middle',600)]
    elif kind == 'media':
        base += [f'<g transform="translate(-1 1) scale(1.5)">{art("media",p)}</g>']
        for i,h in enumerate([10,18,31,22,12,34,25,17]):base.append(f'<path d="M{86+i*13} {187-h/2}v{h}" stroke="{a}" stroke-width="4"/>')
    elif kind == 'leaf':
        base += [f'<g transform="translate(-1 -8) scale(1.53)">{art("table",p)}</g>',f'<g transform="translate(144 15) scale(.69)">{art("leaf",p)}</g>',text(133,193,'QINGFENG / EXCEL',a,12,'middle',600)]
    elif kind == 'grid':
        base += [f'<g transform="translate(-1 0) scale(1.49)">{art("grid",p)}</g>',text(133,191,'ALL IN ONE PLACE.',a,12,'middle',600)]
    else:raise ValueError(kind)
    base += ['</g>', f'<g transform="translate(1009 202) rotate(10)"><rect x="4" y="5" width="102" height="80" rx="9" fill="{ink}" opacity=".1"/><rect width="102" height="80" rx="9" fill="{paper}" stroke="{a}" stroke-width="1.5"/><g transform="translate(0 0) scale(.57)">{art("chart" if kind in ("bank","leaf") else "list",p)}</g></g>',f'<path d="m1128 76 4 9 10 1-8 6 2 10-8-6-9 5 3-10-7-7 10 1Z" fill="{soft}" stroke="{a}" stroke-width="1"/>']
    return ''.join(base)


def cover(config, dark):
    p=palette(config,dark)
    outline=ET.parse(ROOT/'docs/assets/wordmark.svg').getroot()
    path=next(e for e in outline if e.tag.endswith('path'))
    units=float(outline.get('data-units'));advance=float(outline.get('data-advance'))
    xmin=float(outline.get('data-xmin')); ymin=float(outline.get('data-ymin'))
    xmax=float(outline.get('data-xmax')); ymax=float(outline.get('data-ymax'))
    scale=min(89/units,650/(xmax-xmin),86/(ymax-ymin))
    baseline=88+ymax*scale
    origin=61-min(0,xmin*scale)
    word=f'<path data-font-family="{outline.get("data-font-family")}" transform="translate({origin:.3f} {baseline:.3f}) scale({scale:.7f} {-scale:.7f})" d="{path.get("d")}" fill="{p["accent"]}"/>'
    # Keep All in WAN's established W3 brand tile as its cover illustration.
    if config['kind']=='grid':
        illustration=f'<g transform="translate(844 49)"><path d="{MARK}" transform="translate(-68 -21) scale(3.1)" fill="none" stroke="{p["accent"]}" stroke-width="1" opacity=".14"/><rect width="242" height="242" rx="67" fill="#20221f"/><path d="{MARK}" transform="scale(2.42)" fill="none" stroke="#f2f0e7" stroke-width="4.3" stroke-linecap="round" stroke-linejoin="round"/><circle cx="174.24" cy="93.17" r="8.2" fill="#b9cd91"/></g>'
    else:illustration=large_illustration(config['kind'],p)
    content=[f'<rect width="1200" height="340" rx="28" fill="{p["bg"]}"/>',f'<g transform="translate(54 25) scale(.42)"><path d="{MARK}" fill="none" stroke="{p["muted"]}" stroke-width="4.3" stroke-linecap="round"/><circle cx="72" cy="38.5" r="3.4" fill="{p["accent"]}"/></g>',text(106,53,'TOOLS BY WAN YE',p['muted'],16),word,text(63,212,config['subtitle'],p['ink'],28),text(63,255,config['context'],p['muted'],19),f'<path d="M63 289H119" stroke="{p["accent"]}" stroke-width="3"/>',text(135,295,config['signature'],p['muted'],15),illustration]
    return document(1200,340,config['project']+' — '+config['subtitle'],''.join(content))


def document(width,height,title,content,description=''):
    return f'<svg xmlns="{SVG}" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc"><title id="title">{html.escape(title)}</title><desc id="desc">{html.escape(description or title)}</desc><g font-family="Arial,PingFang SC,Microsoft YaHei,sans-serif" stroke-linecap="round" stroke-linejoin="round">{content}</g></svg>\n'


def guide(config,dark,mobile):
    p=palette(config,dark)
    w,h=(600,1030) if mobile else (1200,650)
    result=[f'<rect width="{w}" height="{h}" rx="24" fill="{p["bg"]}"/>',text(36 if mobile else 44,54,'功能与使用，一眼看懂',p['ink'],31 if mobile else 29,weight=600),text(36 if mobile else 44,94 if mobile else 88,config['guide_context'],p['muted'],22 if mobile else 20)]
    if not mobile:
        for x,label in [(330,'从这里开始'),(650,'这样操作'),(990,'得到什么')]:result.append(text(x,127,label,p['muted'],18,'middle'))
    for i,op in enumerate(config['operations']):
        top=130+i*279 if mobile else 148+i*154
        result.append(f'<rect x="24" y="{top}" width="{w-48}" height="{260 if mobile else 142}" rx="17" fill="{p["paper"]}" stroke="{p["line"]}"/>')
        if mobile:
            result += [icon(op['icon'],48,top+20,29,p['accent']),text(90,top+45,op['title'],p['ink'],28,weight=600)]
            result += [f'<g transform="translate(56 {top+78}) scale(.62)">{art(op["in_art"],p)}</g>',f'<g transform="translate(434 {top+78}) scale(.62)">{art(op["out_art"],p)}</g>']
            for x in (183,392):result.append(icon('arrow',x,top+111,26,p['muted']))
            for j,line in enumerate(op['short']):result.append(text(300,top+119+j*29,line,p['ink'],23,'middle',500))
            result += [text(111,top+191,op['input'],p['muted'],19,'middle'),text(489,top+191,op['output'],p['muted'],19,'middle'),text(300,top+234,op['note'],p['muted'],20,'middle')]
        else:
            result += [icon(op['icon'],51,top+32,28,p['accent']),text(92,top+56,op['title'],p['ink'],26,weight=600),text(51,top+91,op['subtitle'],p['muted'],17)]
            result += [f'<g transform="translate(265 {top+5}) scale(.72)">{art(op["in_art"],p)}</g>',f'<g transform="translate(925 {top+5}) scale(.72)">{art(op["out_art"],p)}</g>']
            for x in (451,799):result.append(icon('arrow',x,top+44,29,p['muted']))
            result += [text(650,top+59,op['action'],p['ink'],24,'middle',500),text(650,top+93,op['note'],p['muted'],16,'middle'),text(330,top+119,op['input'],p['muted'],20,'middle'),text(990,top+119,op['output'],p['muted'],20,'middle')]
    y=996 if mobile else 630
    result += [icon('shield',39 if mobile else 44,y-18,22,p['accent']),text(74 if mobile else 80,y,config['guide_footer'],p['muted'],20 if mobile else 18)]
    desc='；'.join(op['title']+'：'+op['input']+'，'+op['action']+'，'+op['output']+'。'+op['note'] for op in config['operations'])
    return document(w,h,'功能与使用说明', ''.join(result),desc)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    config=json.loads((ROOT/'docs/readme-design.json').read_text())
    outputs={}
    for dark in (False,True):
        theme='dark' if dark else 'light'
        outputs[ROOT/f'docs/assets/cover-{theme}.svg']=cover(config,dark)
        for mobile in (False,True):
            outputs[ROOT/('docs/assets/guide-'+('mobile-' if mobile else '')+theme+'.svg')]=guide(config,dark,mobile)
    changed=[]
    for path,value in outputs.items():
        ET.fromstring(value)
        if not path.exists() or path.read_text()!=value:
            changed.append(str(path.relative_to(ROOT)))
            if not args.check:path.parent.mkdir(parents=True,exist_ok=True);path.write_text(value)
    if args.check and changed:raise SystemExit('Rebuild README assets: '+', '.join(changed))
    print(('PASS' if args.check else 'Built')+': themed cover and desktop/mobile feature guides')


if __name__=='__main__':main()
