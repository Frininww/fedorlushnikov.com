"""Перекраска сайта из зелёной темы в синюю (цвета PSG).

Запуск из корня репозитория:  python3 tools/recolor_psg_blue.py site/index.html site/favicon.svg
Файлы перезаписываются на месте. Зелёная тема целиком сохранена в git-теге `theme-green`;
таблица ниже — то же соответствие цветов, по ней можно вернуть зелёный вручную (поменять пары местами).
"""
import re
import sys

# CSS-переменные: зелёная тема -> синяя
TOKENS = [
    ('--pitch:#0d3b2c', '--pitch:#13295b'),
    ('--chalk:#f3f4ee', '--chalk:#f2f4f8'),
    ('--ink:#0f1a16', '--ink:#0c1528'),
    ('--muted:#5b6b64', '--muted:#5a6578'),
    ('--line:#dfe3dd', '--line:#dce2eb'),
    ('--lime:#cde56b', '--lime:#8cc8ff'),
    ('--lime-ink:#16200a', '--lime-ink:#06183a'),
    ('--night:#070b08', '--night:#050a16'),
    ('--card:#111612', '--card:#0e1628'),
    ('--card-2:#171e18', '--card-2:#141e35'),
    ('--text:#f2f4ee', '--text:#f1f4fa'),
    ('--dim:#97a39a', '--dim:#97a3ba'),
    ('--soft:#c9d1ca', '--soft:#c8d0e0'),
    ('--card-2:#f4f5f0', '--card-2:#f3f5fa'),
    ('--stroke:rgba(15,26,22,.09)', '--stroke:rgba(12,21,40,.09)'),
    ('--dim:#64736c', '--dim:#627089'),
    ('--soft:#3d4c45', '--soft:#3b4961'),
    ('--card-2:#f3f4ee', '--card-2:#f2f4f8'),
]

# цвета, вписанные прямо в стили и SVG
HEX = {
    '#0d3b2c': '#13295b', '#cde56b': '#8cc8ff', '#0f1a16': '#0c1528',
    '#f2f4ee': '#f1f4fa', '#f3f4ee': '#f2f4f8', '#5b6b64': '#5a6578',
    '#97a39a': '#97a3ba', '#111612': '#0e1628', '#0c7a6b': '#1b5aa6',
    '#c3cdc5': '#c3cbd9', '#e6ebe4': '#e4e8ef', '#3a4a43': '#3a4560',
    '#6f7c72': '#6f7a8f', '#f6ffd6': '#e6f3ff', '#4f7a3a': '#3d6bb3',
}
RGBA = [
    ('rgba(205,229,107,', 'rgba(140,200,255,'),
    ('rgba(13,59,44,', 'rgba(19,41,91,'),
    ('rgba(7,11,8,', 'rgba(5,10,22,'),
    ('rgba(5,8,6,', 'rgba(4,8,18,'),
    ('rgba(15,26,22,', 'rgba(12,21,40,'),
]


def recolor(s: str) -> str:
    for a, b in TOKENS:
        s = s.replace(a, b)
    for a, b in HEX.items():
        s = re.sub(re.escape(a) + r'\b', b, s, flags=re.I)
    for a, b in RGBA:
        s = s.replace(a, b)
    return s


if __name__ == '__main__':
    for path in sys.argv[1:]:
        text = open(path, encoding='utf-8').read()
        new = recolor(text)
        open(path, 'w', encoding='utf-8').write(new)
        print(path, 'changed' if new != text else 'unchanged')
