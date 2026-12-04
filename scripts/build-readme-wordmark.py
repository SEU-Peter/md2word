#!/usr/bin/env python3
"""Outline the website's own typeface for a portable README wordmark."""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    try:
        from fontTools.pens.svgPathPen import SVGPathPen
        from fontTools.pens.boundsPen import BoundsPen
        from fontTools.pens.transformPen import TransformPen
        from fontTools.ttLib import TTFont
        import uharfbuzz as hb
    except ImportError as error:
        raise SystemExit('Install scripts/requirements-readme.txt to rebuild the wordmark.') from error
    config=json.loads((ROOT/'docs/readme-design.json').read_text())
    source=ROOT/config['font']
    font=TTFont(source)
    glyphs=font.getGlyphSet()
    order=font.getGlyphOrder()
    units=font['head'].unitsPerEm
    face=hb.Face(source.read_bytes())
    shaping=hb.Font(face)
    shaping.scale=(units,units)
    hb.ot_font_set_funcs(shaping)
    buffer=hb.Buffer()
    buffer.add_str(config['wordmark'])
    buffer.guess_segment_properties()
    hb.shape(shaping,buffer,{'kern':True,'liga':True,'calt':True})
    pen=SVGPathPen(glyphs,ntos=lambda n:f'{n:.2f}'.rstrip('0').rstrip('.'))
    bounds=BoundsPen(glyphs)
    advance=0
    for info,position in zip(buffer.glyph_infos,buffer.glyph_positions):
        offset=(1,0,0,1,advance+position.x_offset,position.y_offset)
        glyphs[order[info.codepoint]].draw(TransformPen(pen,offset))
        glyphs[order[info.codepoint]].draw(TransformPen(bounds,offset))
        advance+=position.x_advance
    family=config.get('font_family','Pacifico')
    xmin,ymin,xmax,ymax=bounds.bounds
    svg=(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {-units} {advance} {units*1.4}" data-xmin="{xmin}" data-ymin="{ymin}" data-xmax="{xmax}" data-ymax="{ymax}" data-units="{units}" data-advance="{advance}" data-font-family="{family}" role="img" aria-label="{html.escape(config["wordmark"])}">'
         f'<title>{html.escape(config["wordmark"])}</title><metadata>Outlined from {config["font"]}; font license in licenses/{family.replace(" ","-")}.txt.</metadata>'
         f'<path transform="scale(1 -1)" d="{pen.getCommands()}" fill="currentColor"/></svg>\n')
    (ROOT/'docs/assets/wordmark.svg').write_text(svg)
    font.close()
    print('Built: outlined website wordmark')


if __name__=='__main__':main()
