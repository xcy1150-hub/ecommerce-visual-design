"""Compose supplied assets and text without regenerating the product. Pillow required."""
import argparse
import json
from pathlib import Path
from PIL import Image, ImageColor, ImageDraw, ImageFont, ImageOps


def compose(config, base):
    w, h = config['size']
    if not (isinstance(w, int) and isinstance(h, int) and w > 0 and h > 0):
        raise ValueError('size must contain positive integer dimensions')
    background = config.get('background', '#ffffff')
    canvas = Image.new('RGBA', (w, h), tuple(background) if isinstance(background, list) else background)
    for layer in config.get('layers', []):
        kind = layer['type']
        x, y = layer.get('xy', [0, 0])
        if kind == 'image':
            src = ImageOps.exif_transpose(Image.open(base / layer['path'])).convert('RGBA')
            bw, bh = layer.get('box', src.size)
            if bw <= 0 or bh <= 0:
                raise ValueError('image box must be positive')
            src.thumbnail((bw, bh), Image.Resampling.LANCZOS)
            if x < 0 or y < 0 or x + src.width > w or y + src.height > h:
                raise ValueError('image layer exceeds canvas')
            canvas.alpha_composite(src, (x, y))
        elif kind == 'text':
            bw, bh = layer['box']
            font = ImageFont.truetype(str(base / layer['font']), layer['font_size'])
            draw = ImageDraw.Draw(canvas)
            lines, line = [], ''
            for char in layer['text']:
                if char == '\n':
                    lines.append(line)
                    line = ''
                elif draw.textlength(line + char, font=font) <= bw:
                    line += char
                else:
                    if not line or draw.textlength(char, font=font) > bw:
                        raise ValueError('single character exceeds text box')
                    lines.append(line)
                    line = char
            lines.append(line)
            text = '\n'.join(lines)
            spacing = layer.get('spacing', 8)
            bounds = draw.multiline_textbbox((0, 0), text, font=font, spacing=spacing)
            if bounds[2] - bounds[0] > bw or bounds[3] - bounds[1] > bh:
                raise ValueError('text overflows box; shorten copy or adjust layout')
            if x < 0 or y < 0 or x + bw > w or y + bh > h:
                raise ValueError('text box exceeds canvas')
            draw.multiline_text((x - bounds[0], y - bounds[1]), text, font=font,
                                fill=layer.get('color', '#000000'), spacing=spacing,
                                align=layer.get('align', 'left'))
        else:
            raise ValueError(f'unsupported layer type: {kind}')
    return canvas


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('config', type=Path)
    p.add_argument('--out', required=True, type=Path)
    a = p.parse_args()
    if a.out.exists():
        p.error('output exists; use a new version filename')
    result = compose(json.loads(a.config.read_text(encoding='utf-8-sig')), a.config.parent)
    if a.out.suffix.lower() not in ['.png', '.jpg', '.jpeg']:
        p.error('output must be PNG or JPG')
    a.out.parent.mkdir(parents=True, exist_ok=True)
    if a.out.suffix.lower() in ['.jpg', '.jpeg']:
        if result.getextrema()[3][0] < 255:
            p.error('transparent composition requires PNG')
        result = result.convert('RGB')
    result.save(a.out)
    print(a.out.resolve())


if __name__ == '__main__':
    main()
