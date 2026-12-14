"""Style frames for the friend's-phone kit: renders panels at 1080x1920 and tiles them small."""
import sys

sys.path.insert(0, '/home/claude/stick/phone')
import numpy as np  # noqa: E402
import skia  # noqa: E402
from PIL import Image  # noqa: E402

import phone_kit as PK  # noqa: E402
import stick as S  # noqa: E402

T = 1.3


def cam(c, zoom, cx, cy):
    c.translate(540, 960)
    c.scale(zoom, zoom)
    c.translate(-cx, -cy)


def p_bedroom(c):
    cam(c, 1.0, 520, 1080)
    PK.f_bedroom(c, T)
    c.drawRect(skia.Rect.MakeXYWH(-240, 1250, 520, 120), PK.fill('#2fbf71'))
    PK.K.pillow(c, -160, 1250)
    PK.morning_face(c, T, -150, 1235, 0.9, expr='sleep', tilt=-80)
    PK.phone(c, PK.NIGHTSTAND[0] - 20, PK.NIGHTSTAND[1] - 70, 0.24, T, expr='excited', shake=0.5)


def p_face(c):
    cam(c, 1.0, 540, 960)
    PK.f_bedroom(c, T)
    c.drawRect(skia.Rect.MakeXYWH(-2000, -2000, 5000, 5000), PK.fill('#000000', 0.25))
    PK.phone(c, 540, 1000, 1.9, T, expr='confused', banner_txt='Face not recognized', banner_u=1.0, ang=-4)


def p_morning(c):
    cam(c, 1.0, 540, 960)
    PK.f_bedroom(c, T)
    PK.morning_face(c, T, 540, 1050, 5.2)


def p_keypad(c):
    cam(c, 1.0, 540, 960)
    PK.kitchen(c, T)
    PK.phone(c, 540, 1000, 1.9, T, mode='keypad', n=3, pressed='3')


def p_reels(c):
    cam(c, 1.0, 540, 960)
    PK.bus_inside(c, T)
    PK.phone(c, 540, 1000, 1.9, T, mode='reels', scroll=2.85, heat=0.9)


def p_call(c):
    cam(c, 1.0, 540, 960)
    PK.hallway(c, T)
    PK.phone(c, 540, 1000, 1.9, T, mode='call', missed=11)


def p_chat(c):
    cam(c, 1.0, 540, 960)
    PK.schoolyard(c, T)
    PK.phone(c, 540, 1000, 1.9, T, mode='chat', typed=1.0, sent=1.0)


def p_edit(c):
    cam(c, 1.0, 540, 960)
    PK.classroom(c, T)
    PK.phone(c, 540, 1000, 1.9, T, mode='edit', u=0.8)


def p_friend(c):
    cam(c, 0.9, 540, 1150)
    PK.classroom(c, T)
    p = PK.friend_pose(540, 1.0, facing=0.4, expr='happy')
    j = PK.J(p)
    hx, hy = PK.phone_at_face(p, j)
    p.update(hr=(hx, hy), hr_w=1.0, hl=(hx - 20, hy + 10), hl_w=1.0, arms_front=True)
    j = PK.J(p)
    PK.figure(c, p, T, j)
    PK.cap(c, p, j)
    PK.phone(c, hx, hy - 30, 0.22, T, ang=-10, mode='reels', scroll=1.2)


def p_bus(c):
    cam(c, 1.0, 540, 1100)
    PK.bus_inside(c, T)
    PK.bus_seat(c, 540, 1180)
    p, j = PK.friend_seated(c, T, 540, 1330, 1.0, expr='dizzy')
    PK.phone(c, 600, 1250, 0.24, T, mode='reels', heat=1.0)


def p_toilet(c):
    cam(c, 1.0, 540, 1080)
    PK.bathroom(c, T)
    PK.friend_seated(c, T, 520, PK.TOILET_SEAT, 1.0, cap_on=False, expr='blank')


def p_pocket(c):
    cam(c, 1.0, 540, 960)
    PK.pocket(c, T)
    PK.phone(c, 540, 1050, 1.6, T, expr='pain', squash=0.72, sweat=1.0)


def p_flash(c):
    cam(c, 1.0, 540, 960)
    PK.flash_bg(c, T)
    PK.flying_cards(c, T)
    PK.pie_90(c, 540, 960, 160)


def p_ground(c):
    cam(c, 1.0, 540, 960)
    PK.ground_close(c, T)
    PK.phone(c, 540, 1240, 1.2, T, ang=80, expr='dizzy', crack=1.0)


PANELS = [p_bedroom, p_morning, p_face, p_keypad, p_reels, p_call, p_chat, p_edit, p_friend, p_bus, p_toilet,
          p_pocket, p_flash, p_ground]


def render(fn):
    surf = skia.Surface(1080, 1920)
    c = surf.getCanvas()
    c.clear(skia.ColorWHITE)
    c.save()
    fn(c)
    c.restore()
    return surf.makeImageSnapshot().toarray()[:, :, :3]


if __name__ == '__main__':
    which = sys.argv[1:] or [f.__name__ for f in PANELS]
    tiles = []
    for f in PANELS:
        if f.__name__ in which:
            a = render(f)
            tiles.append(Image.fromarray(np.ascontiguousarray(a[:, :, ::-1])).resize((270, 480)))
    cols = 7
    rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * 270, rows * 480), 'white')
    for i, im in enumerate(tiles):
        sheet.paste(im, ((i % cols) * 270, (i // cols) * 480))
    sheet.save('/home/claude/stick/phone/kit_test.png')
    print('ok', len(tiles))
