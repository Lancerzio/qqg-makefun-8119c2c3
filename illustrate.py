"""Rebuild the print illustration using Pillow and the Lato and DejaVu fonts."""
from pathlib import Path
from random import Random
from PIL import Image, ImageDraw, ImageFont

page = Image.new('RGB', (960, 960), '#f7eedc')
ink = '#192d32'
charcoal = '#293e42'
red = '#a84328'
draw = ImageDraw.Draw(page)
fonts = Path('/usr/share/fonts/truetype')

def label(x, y, words, size, face='lato/Lato-Regular', color=ink):
    font = ImageFont.truetype(str(fonts / (face + '.ttf')), size)
    draw.text((x, y), words, fill=color, font=font, anchor='lt')

bold = 'lato/Lato-Bold'
serif = 'dejavu/DejaVuSerif'
label(38, 25, 'THE WORLD IN PICTURES', 21, bold)
label(647, 25, 'SATURDAY  /  05 DEC 2026', 21, bold)
draw.rectangle((38, 61, 922, 64), fill=ink)
label(38, 89, 'DELHI   /   AIR POLLUTION', 18, bold, red)
label(33, 132, 'Childhood behind glass', 74, serif)
label(39, 221, 'In Delhi, toxic air is cutting into the time families can spend outdoors.', 26)

# The distant city is held in bands of dust, framed by a dark interior.
draw.rectangle((38, 282, 922, 715), fill='#e6ac72')
draw.ellipse((656, 317, 787, 448), fill='#ffd69a')
rng = Random(51226)
for base, tone in [(523, '#d69e72'), (565, '#c18e6e'), (617, '#a67962')]:
    x = 48
    while x < 912:
        width = rng.randrange(15, 44)
        top = base - rng.randrange(18, 76)
        draw.rectangle((x, top, min(912, x+width), 680), fill=tone)
        x += width + rng.randrange(1, 6)
# Receding silhouette of India Gate, including its open arch.
draw.rectangle((546, 480, 656, 594), fill='#936e59')
draw.rectangle((536, 474, 666, 482), fill='#936e59')
draw.rectangle((553, 461, 650, 474), fill='#936e59')
draw.rectangle((568, 451, 636, 462), fill='#936e59')
draw.ellipse((580, 513, 622, 576), fill='#c18e6e')
draw.rectangle((580, 546, 622, 594), fill='#c18e6e')
for y in [595, 602, 626]:
    draw.line((48, y, 910, y-8), fill='#c99470', width=2)
# A child standing on tiptoe, reaching toward the window latch.
draw.rectangle((38, 660, 922, 715), fill=ink)
draw.rectangle((38, 282, 55, 672), fill=charcoal)
draw.rectangle((905, 282, 922, 672), fill=charcoal)
draw.rectangle((437, 282, 447, 661), fill=charcoal)
draw.rectangle((435, 526, 464, 532), fill=charcoal)
draw.ellipse((298, 446, 369, 529), fill=ink)
draw.polygon([(353,473),(376,494),(364,498),(363,511),(346,520),(345,539),(317,537),(314,511)],fill=ink)
draw.polygon([(314,520),(346,520),(369,542),(391,552),(422,529),(427,534),(397,570),(383,573),(355,561),(363,603),(303,605),(307,558),(284,583),(276,577)],fill=ink)
draw.polygon([(305,599),(355,599),(350,658),(336,660),(328,621),(318,660),(303,660)],fill=ink)
draw.polygon([(421,531),(426,521),(429,516),(430,523),(436,518),(437,521),(428,536)],fill=ink)
label(59, 683, 'ILLUSTRATION   /   DELHI', 15, bold, '#f7eedc')

label(38, 753, 'HAVANA   /   CUBA', 18, bold, red)
label(38, 792, 'Leaflets over the capital', 29, serif)
label(38, 844, 'Cuba denounced a plane dropping', 22)
label(38, 874, 'leaflets as an airspace violation.', 22)
draw.line((479, 750, 479, 905), fill='#bdb3a2', width=2)
label(501, 753, 'SOUTHERN CHINA', 18, bold, red)
label(501, 792, 'Tunnel fire kills 26', 29, serif)
label(501, 844, 'State media reported that a lorry', 22)
label(501, 874, 'caught fire inside a highway tunnel.', 22)
draw.line((38, 923, 922, 923), fill=ink, width=2)
label(38, 936, 'REPORTING: BBC NEWS', 13, bold)
page.quantize(colors=96).save(Path(__file__).with_name('saturday.png'), optimize=True)
