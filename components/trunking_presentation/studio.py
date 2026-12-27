"""Studio sheet layout from the OOBB presentation catalogue."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


def font(size):
    for p in [Path('C:/Windows/Fonts/segoeui.ttf'), Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')]:
        if p.exists():
            return ImageFont.truetype(str(p), size)
    return ImageFont.load_default(size=size)


def sheet(cache, destination, label, dimensions, **kwargs):
    labels = kwargs.get("labels", ("Angled view","Top view"))
    canvas = Image.new('RGB', (1600, 1000), '#f6f4ef')
    for i, view in enumerate(('angle', 'top')):
        im = Image.open(cache / (view + '.png')).convert('RGBA').resize((720, 720), Image.Resampling.LANCZOS)
        canvas.paste(im, (40 + 800 * i, 105), im)
    draw = ImageDraw.Draw(canvas)
    draw.text((48, 35), label, fill='#243a3b', font=font(38))
    draw.text((48, 850), labels[0], fill='#3b4b4b', font=font(26))
    draw.text((848, 850), labels[1], fill='#3b4b4b', font=font(26))
    dims = ' × '.join(f'{v:g}' for v in dimensions)
    draw.text((48, 904), f'Print layout  {dims} mm', fill='#243a3b', font=font(26))
    draw.text((48, 955), 'AI-generated CAD illustration. Errors possible.', fill='#616966', font=font(21))
    destination.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(destination, optimize=True)
