# トコさんのプレゼントまとめサイトを組み立てる（2026/12/16）
# 文章はとこさんのPDF・Day3スライドの言葉をそのまま使う。作り直すときは python3 build.py
# 色と言葉の元：Canva「【Day3最終】2026年3 DAY3」の「変化の鍵は連動」「絵本を軸に連動させる」の各スライド
import math
import os
import shutil
from datetime import datetime, timedelta, timezone
from pathlib import Path
from html import escape
from collab_data import LIVES

ROOT = Path(__file__).parent
DIST = ROOT / 'dist'

SITE_TITLE = 'おうち英語ギフトボックス'  # 2026/12/16 あやさん決定
RT_URL = 'https://read-and-talk.pages.dev/'

CSS = """
:root{--bg:#F5F3F1;--white:#fff;--mocha:#A5897A;--brown:#4A3F38;--rose:#D9505F;--rose-btn:#D4566A;
--gear:#E09B9B;--peach:#F2C1A8;--blush:#EBBEBE;--blush-pale:#FBF1F1;--line:#E4D8D2;}
/* ピンクの元：Day3スライド「正しい方法で実践しているかどうか」（ローズ・くすみピンクの箱・淡いピンクの矢印） */
*,*::before,*::after{box-sizing:border-box;border-radius:0}
body{margin:0;color:var(--brown);background:var(--white);font-family:"Noto Sans JP","Hiragino Kaku Gothic ProN","Yu Gothic",sans-serif;
font-size:16px;line-height:1.9;word-break:auto-phrase;overflow-wrap:break-word}
a{color:inherit}img{display:block;max-width:100%;height:auto}
h1,h2,h3{font-family:"Shippori Mincho B1","Yu Mincho",serif;font-weight:700;line-height:1.5;margin:0 0 20px;color:var(--brown)}
h1{font-size:30px}h2{font-size:26px}h3{font-size:19px;margin-bottom:10px}
p{margin:0 0 16px}
.inner{width:min(100% - 40px,760px);margin:0 auto}
.center{text-align:center}
.topbar{height:6px;background:var(--rose-btn)}
.section{padding:64px 0}
.section--bg{background:var(--bg)}
.section--blush{background:var(--blush-pale)}
.band{display:block;width:fit-content;margin:0 auto 24px;padding:6px 22px;background:var(--mocha);color:var(--white);
font-family:"Shippori Mincho B1",serif;font-weight:700;font-size:20px;line-height:1.6;text-align:center}
.kicker{display:block;margin-bottom:10px;color:var(--rose);font-weight:700;font-size:15px;letter-spacing:.08em}
.hero{background:var(--bg);padding:56px 0 48px;text-align:center}
.hero h1{margin-bottom:28px}
.role{margin:20px 0 0;font-size:17px;line-height:1.9;font-weight:700}
.key{margin:0;font-family:"Shippori Mincho B1",serif;font-weight:700;line-height:1.3}
.key small{display:block;font-size:22px;margin-bottom:6px}
.key strong{display:block;font-size:64px;letter-spacing:.12em;color:var(--brown)}
.hero .lead{margin:28px 0 0;font-size:17px}
.why{font-weight:700;font-size:20px;line-height:1.7;margin-bottom:8px}
.wow{font-family:"Shippori Mincho B1",serif;font-weight:700;font-size:30px;color:var(--rose);line-height:1.5;margin:0 0 36px}
.gears{width:min(100%,420px);margin:0 auto 24px}
.gears text{font-family:"Noto Sans JP",sans-serif;font-weight:700;fill:var(--brown)}
.walls{list-style:none;margin:0 0 24px;padding:0;border-top:1px solid var(--line)}
.walls li{padding:16px 4px 16px 36px;border-bottom:1px solid var(--line);position:relative;font-weight:700}
.walls li::before{content:"";position:absolute;left:8px;top:28px;width:12px;height:12px;background:var(--gear)}
.cards{display:grid;gap:20px}
.card{background:var(--white);border:1px solid var(--line);border-top:5px solid var(--gear);padding:22px 20px 20px}
.card .chip{display:inline-block;margin-bottom:10px;padding:0 12px;background:var(--peach);color:var(--brown);font-size:14px;font-weight:700}
.card .chip--axis{background:var(--gear);color:var(--white)}
.card--ehon{border-top-color:#9FD3C7;background:#FBFEFD}
.card.card--ehon .chip--axis{background:#7BBFB0;color:var(--white)}
.card.card--ehon .wall{background:#E8F5F1}
.card.card--ehon .wall b{color:#3B7F8F}
.card .chip--mama{background:var(--mocha);color:var(--white)}
.card .wall{margin:0 0 14px;padding:10px 14px;background:var(--blush-pale);font-size:15px}
.card .wall b{color:var(--rose)}
.btn{display:flex;justify-content:space-between;align-items:center;min-height:56px;padding:0 20px;
background:var(--rose-btn);color:var(--white);font-weight:700;font-size:17px;text-decoration:none}
.btn::after{content:"";flex:none;width:9px;height:9px;margin-left:12px;border-top:2px solid currentColor;border-right:2px solid currentColor;transform:rotate(45deg)}
.btn--mocha{background:var(--mocha)}
.btn--off{background:var(--line);color:var(--brown)}.btn--off::after{display:none}
.btn + .btn{margin-top:10px}
.btn--float{position:relative;overflow:hidden;animation:float 3s ease-in-out infinite}
.btn--float::before{content:"";position:absolute;top:0;left:-60%;width:40%;height:100%;
background:linear-gradient(100deg,transparent,rgba(255,255,255,.45),transparent);animation:shine 4s ease-in-out infinite}
@keyframes float{0%,100%{transform:translateY(0)}50%{transform:translateY(-3px)}}
@keyframes shine{0%,60%{left:-60%}100%{left:130%}}
@media (prefers-reduced-motion:reduce){.btn--float,.btn--float::before{animation:none}}
.program{list-style:none;margin:0 0 20px;padding:0;display:grid;gap:8px}
.program li{display:flex;gap:12px;align-items:center;padding:10px 14px;background:var(--white);border:1px solid var(--line);font-weight:700}
.program li .n{flex:none;width:32px;height:32px;display:grid;place-items:center;background:var(--mocha);color:var(--white);font-size:15px}
.program li.hl{border-color:var(--gear)}
.program li.hl .n{background:var(--rose-btn)}
.program li .sub{display:block;font-size:14px;font-weight:400;color:var(--rose)}
.back{display:inline-block;margin:20px 0 0;font-size:15px}
.tools{display:grid;gap:12px;margin-top:8px;text-align:left}
.tool{border:1px solid var(--line);background:var(--white);padding:18px 20px}
.tool h3{font-size:18px;margin-bottom:10px}
.tool audio{width:100%;display:block}
.tool .note{font-size:14px;margin:8px 0 0}
.subhero{background:var(--bg);padding:48px 0 40px}
.subhero .kicker{margin-bottom:6px}
.photo{width:min(100%,280px);margin:0 auto 24px;border:1px solid var(--line)}
.step{margin-top:40px}.step:first-child{margin-top:0}
.step h3{display:flex;gap:10px;align-items:baseline}
.step h3 .no{color:var(--rose)}
.phrases{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}
.phrases li{padding:14px 0;border-bottom:1px solid var(--line)}
.phrases .en{display:block;color:var(--rose);font-weight:700;font-size:17px;line-height:1.6}
.phrases .ja{display:block;margin-top:4px}
.caution{margin-top:28px;padding:16px 20px;background:var(--blush-pale);border-left:4px solid var(--gear)}
.caution p{margin:0}
.jump{list-style:none;margin:24px 0 0;padding:0;display:grid;gap:8px}
.jump a{display:flex;justify-content:space-between;align-items:center;min-height:52px;padding:0 18px;background:var(--white);border:1px solid var(--line);border-left:4px solid var(--gear);text-decoration:none;font-weight:700}
.jump a::after{content:"";flex:none;width:8px;height:8px;margin-left:12px;border-right:2px solid var(--rose);border-bottom:2px solid var(--rose);transform:rotate(45deg)}
.live{padding:64px 0;border-top:1px solid var(--line)}
.live:nth-of-type(even){background:var(--bg)}
.live .num{display:block;margin-bottom:8px;color:var(--rose);font-weight:700;font-size:15px;letter-spacing:.08em}
.video{position:relative;aspect-ratio:16/9;margin:0 0 24px;background:var(--brown)}
.video iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.guest{margin:24px 0;padding:18px 20px;background:var(--blush-pale);border-left:4px solid var(--gear)}
.guest b{display:block;margin-bottom:6px;color:var(--rose);font-family:"Shippori Mincho B1",serif;font-size:18px}
.guest p{margin:0}
details.point{border-top:1px solid var(--line)}
details.point:last-of-type{border-bottom:1px solid var(--line)}
details.point summary{display:flex;justify-content:space-between;align-items:center;gap:12px;min-height:56px;padding:12px 4px;cursor:pointer;list-style:none;font-weight:700;font-size:17px;line-height:1.6}
details.point summary::-webkit-details-marker{display:none}
details.point summary::after{content:"＋";flex:none;color:var(--rose);font-size:20px}
details.point[open] summary::after{content:"−"}
details.point .body{padding:0 4px 20px}
details.point ul{margin:0 0 16px;padding-left:1.4em}
.points-label{margin:32px 0 8px;font-weight:700;color:var(--mocha)}
.card-img{display:block;width:calc(100% + 40px);max-width:none;margin:-20px -20px 16px;aspect-ratio:3/2;object-fit:cover;object-position:center;border-bottom:1px solid var(--line)}
.btn + .effect{margin-top:12px}
.effect{margin:0 0 8px;border:1px solid var(--line);background:var(--white)}
.effect summary{display:flex;justify-content:space-between;align-items:center;gap:12px;min-height:60px;padding:12px 18px;cursor:pointer;list-style:none;font-weight:700;font-size:17px;line-height:1.6;color:var(--brown)}
.effect summary::-webkit-details-marker{display:none}
.effect summary::after{content:"＋";flex:none;color:var(--rose);font-size:20px}
.effect[open] summary::after{content:"−"}
.effect .body{padding:0 18px 18px}
.effect ul{margin:0;padding-left:1.3em}
.effect li+li{margin-top:8px}
.acts{display:grid;gap:20px;margin-top:32px}
.act{border:1px solid var(--line);background:var(--white)}
.act img{display:block;width:100%;aspect-ratio:4/3;object-fit:cover;border-bottom:1px solid var(--line)}
.act .in{padding:20px}
.act h3{font-size:22px;margin-bottom:10px}
.act .for{margin:0 0 12px;padding:10px 14px;background:var(--blush-pale);border-left:4px solid var(--gear)}
.act .for b{display:block;color:var(--rose);font-size:15px}
.act ul{margin:0 0 16px;padding-left:1.3em}
.live-illust{display:block;width:100%;max-width:520px;height:auto;margin:24px auto 0}
.rt-lead{margin:4px 0 28px;text-align:center;font-family:"Shippori Mincho B1","Yu Mincho",serif;font-weight:700;font-size:16px;line-height:1.85;letter-spacing:.02em}
.rt-lead p{margin:0 0 12px}
.rt-lead .rt-key{margin:16px 0;font-size:19px;line-height:1.6;color:var(--rose)}
@media (min-width:720px){.rt-lead{font-size:17px}.rt-lead .rt-key{font-size:22px}}
.footer{padding:32px 0 40px;text-align:center;font-size:14px;background:var(--bg)}
.footer p{margin:0}
@media (min-width:720px){body{font-size:17px}h1{font-size:36px}h2{font-size:30px}h3{font-size:20px}
.key strong{font-size:88px}.cards{grid-template-columns:1fr 1fr}.tools{grid-template-columns:1fr 1fr}.acts{grid-template-columns:1fr 1fr}
.section{padding:80px 0}.wow{font-size:38px}}
.ph-sum{font-weight:700;color:var(--rose);margin:0 0 8px}
.ph-how{background:var(--white);border:1px solid var(--line);padding:12px 16px;margin:0 0 16px}
.ph-how b{display:block;color:var(--rose);font-size:15px}
.ph-page{display:block;width:100%;max-width:420px;height:auto;margin:0 auto;border:1px solid var(--line)}
.ph-before{border:1px solid var(--rose);background:var(--white);padding:16px 20px;margin:0 0 32px}
.ph-before h2{font-size:22px;margin:0 0 8px}
.ph-before ul{margin:0;padding-left:1.2em}
@media (min-width:720px){
.card.card--ehon{grid-column:1/-1;display:grid;grid-template-columns:58% 1fr;grid-template-rows:1fr auto auto auto auto auto 1fr;column-gap:36px;padding:0 36px 0 0}
.card.card--ehon .card-img{grid-column:1;grid-row:1/8;align-self:center;width:100%;height:auto;aspect-ratio:3/2;margin:0;border-bottom:0}
.card.card--ehon .chip{grid-column:2;grid-row:2;justify-self:start}
.card.card--ehon h3{grid-column:2;grid-row:3;font-size:26px}
.card.card--ehon .wall{grid-column:2;grid-row:4}
.card.card--ehon .btn{grid-column:2;grid-row:5;margin-bottom:0}
.card.card--ehon .btn + .btn{grid-row:6}
}
/* カードのボタンを下にそろえる（横に並んだときに高さが合う） */
.card{display:flex;flex-direction:column}
.card .chip{align-self:flex-start}
.card .btn{margin-top:auto}
.card .btn + .btn{margin-top:10px}
/* FV：文言入りのバナー画像（案1） */
.hero.hero--fv{padding:0}
.fv{max-width:1280px;margin:0 auto}
@media (min-width:720px){.hero.hero--fv{padding:32px 0 8px}.fv{max-width:960px}}
.fv-title{margin:0;font-size:inherit;line-height:0}
.fv-img{display:block;width:100%;height:auto;aspect-ratio:3/2}
/* 2026/12 クリスマス限定（12/25まで）。期間が終わったら XMAS_ON を False にする */
.card--xmas{grid-column:1/-1;border-top-color:#B8202E;background:var(--white)}
.card--xmas .chip--xmas{background:#B8202E;color:var(--white)}
.card--xmas .wall{background:#EEF6F0}
.card--xmas .wall b{color:#2E7D4F}
.card--xmas .btn{background:#B8202E}
.hero-limit{display:inline-block;margin:0 0 8px;padding:8px 20px;border:2px solid #B8202E;background:var(--white);color:#B8202E;font-weight:700;font-size:16px;line-height:1.6;text-decoration:none}
.xmas-note{margin:12px 0 0;font-size:14px;text-align:center}
.xm-things{display:grid;gap:16px;align-items:start}
.xm-things img{width:min(100%,260px);margin:0 auto;border:1px solid var(--line)}
.xm-steps{list-style:none;margin:0;padding:0;display:grid;gap:14px}
.xm-steps li{display:grid;grid-template-columns:104px 1fr;gap:14px;align-items:start;padding:14px;background:var(--white);border:1px solid var(--line);border-left:4px solid #B8202E}
.xm-steps img{width:104px;height:104px;object-fit:cover;border:1px solid var(--line)}
.xm-steps .n{display:block;color:#B8202E;font-weight:700;font-size:15px}
.xm-steps .ja{display:block;font-weight:700;line-height:1.7}
.xm-steps .en{display:block;margin-top:4px;font-size:14px;color:#2E7D4F;line-height:1.6}
.xm-sheet{margin-top:40px;text-align:center}
.subhero--xmas{background:#FBEDED}
.subhero--xmas .kicker{color:#B8202E}
.xm-hero-img{width:100%;max-width:520px;margin:0 0 20px;border:1px solid var(--line)}
.xm-list{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:8px}
.xm-list li{padding:10px 12px;background:var(--white);border:1px solid var(--line);line-height:1.5}
.xm-list .ja{display:block;font-weight:700}
.xm-list .en{display:block;font-size:13px;color:#2E7D4F}
.subhero--xmas .tool .btn,.xm-sheet .btn{background:#B8202E}
.xm-sheet img{width:min(100%,420px);margin:0 auto 16px;border:1px solid var(--line)}
@media (min-width:720px){.xm-things{grid-template-columns:1fr 240px}.xm-steps{grid-template-columns:1fr 1fr}}
@media (min-width:720px){
.card.card--xmas{display:grid;grid-template-columns:50% 1fr;grid-template-rows:1fr auto auto auto auto 1fr;column-gap:32px;padding:0 32px 0 0}
.card.card--xmas .card-img{grid-column:1;grid-row:1/7;width:100%;height:100%;margin:0;border-bottom:0;border-right:1px solid var(--line)}
.card.card--xmas .chip{grid-column:2;grid-row:2;justify-self:start}
.card.card--xmas h3{grid-column:2;grid-row:3;font-size:24px}
.card.card--xmas .wall{grid-column:2;grid-row:4}
.card.card--xmas .btn{grid-column:2;grid-row:5;margin-top:0}
}
.fv-limit{padding:16px 20px 0;text-align:center}
.fv-limit .hero-limit{margin:0}
/* Read & Talk：親子で絵本を読む写真の上に、白い文字（エモい見せ方） */
.rt-emo{position:relative;padding:88px 0 300px;color:#fff;text-align:center;text-shadow:0 1px 14px rgba(60,35,30,.45);
background:linear-gradient(rgba(70,45,40,.42),rgba(70,45,40,.30) 60%,rgba(70,45,40,0) 82%),url(rt-tall-2.webp) center bottom/cover no-repeat}
.rt-emo .kicker{color:#F6D9D6;font-size:17px;letter-spacing:.12em}
.rt-emo .rt-line{display:block;width:48px;height:1px;margin:18px auto 22px;background:#E9C98F}
.rt-emo h2{color:#fff;font-size:40px;letter-spacing:.08em}
.rt-emo .rt-lead{color:#fff;font-size:17px;line-height:1.95;margin:24px 0 40px}
.rt-emo .rt-lead .rt-key{color:#F8DCD8}
.rt-emo .btn{max-width:420px;margin:0 auto}
@media (min-width:720px){
.rt-emo{padding:110px 0 340px;background-image:linear-gradient(rgba(70,45,40,.40),rgba(70,45,40,.28) 60%,rgba(70,45,40,0) 85%),url(rt-wide-2.webp)}
.rt-emo h2{font-size:52px}
.rt-emo .rt-lead{font-size:18px}.rt-emo .rt-lead .rt-key{font-size:24px}
}
"""

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;700&family=Shippori+Mincho+B1:wght@700&display=swap" rel="stylesheet">'

def page(title, body, depth=0):
    up = '../' * depth
    return f"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<title>{escape(title)}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{FONTS}
<link rel="stylesheet" href="{up}assets/site.css">
</head>
<body>
<div class="topbar" aria-hidden="true"></div>
{body}
<footer class="footer"><div class="inner"><p>{escape(SITE_TITLE)}</p><p>© Read &amp; Talk 2026　無断転載・複製を禁じます。</p></div></footer>
</body>
</html>
"""

def gear_path(cx, cy, r_out, r_in, teeth):
    pts = []
    step = 2 * math.pi / teeth
    for i in range(teeth):
        a = i * step
        for da, r in ((-0.30, r_in), (-0.18, r_out), (0.18, r_out), (0.30, r_in)):
            ang = a + da * step * 1.6
            pts.append(f'{cx + r * math.cos(ang):.1f},{cy + r * math.sin(ang):.1f}')
    return 'M' + ' L'.join(pts) + ' Z'

def gears_svg():
    # 「絵本」を軸に、かけ流し・動画・語りかけ・アクティビティが回る図（Day3スライドの図を描き直したもの）
    parts = []
    small = [(110, 105, 'かけ流し'), (310, 105, '動画'), (110, 315, '語りかけ'), (310, 315, 'アクティビティ')]
    for x, y, label in small:
        parts.append(f'<path d="{gear_path(x, y, 84, 70, 9)}" fill="#F2C1A8"/><circle cx="{x}" cy="{y}" r="56" fill="#F5F3F1"/>')
        size = 17 if len(label) > 5 else 22
        parts.append(f'<text x="{x}" y="{y + size * 0.36:.0f}" text-anchor="middle" font-size="{size}">{label}</text>')
    parts.append(f'<path d="{gear_path(210, 210, 104, 88, 11)}" fill="#E09B9B"/><circle cx="210" cy="210" r="72" fill="#F5F3F1"/>')
    parts.append('<text x="210" y="226" text-anchor="middle" font-size="44">絵本</text>')
    return ('<svg class="gears" viewBox="0 0 420 420" role="img" aria-label="絵本を真ん中に、かけ流し・動画・語りかけ・アクティビティがつながる図">'
            + ''.join(parts) + '</svg>')

def phrases(items):
    lis = ''.join(f'<li><span class="en">{escape(en)}</span><span class="ja">{escape(ja)}</span></li>' for en, ja in items)
    return f'<ul class="phrases">{lis}</ul>'

# ---------- マグネット（とこさんの「マグネット英語フレーズ.pdf」より） ----------
MAGNET = [
    ('①', '磁石にくっ付くものを探そう！', [
        ('Magnets stick to metals.', '磁石は鉄にくっ付くよ'),
        ("Magnets don't stick to plastics.", '磁石はプラスチックにはくっ付かないよ'),
        ("Let's find things that stick to the magnets.", '磁石にくっ付くものを探そう！'),
        ('Magnets stick to a metal paper clip, a fork, a metal cookie cutter, a coin, and so on.', '磁石はクリップやフォーク、クッキー型、コインなどにくっ付く'),
    ], None),
    ('②', 'マグネット迷路　A Magnet Maze', [
        ("Let's help the fish get to the treasure chest with a magnet.", '磁石を使って魚さんが宝箱まで辿り着けるようにしよう'),
        ('Here we go!', '行こう！'),
        ("Oh no! It's a dead end!", 'あぁ！行き止まり〜！'),
        ("Let's go back!", '戻ろう！'),
        ("We're almost there!", 'もう少しだよ！'),
    ], ('迷路のプリント（Super Simple公式）', 'https://supersimple.com/free-printables/magnet-maze/')),
    ('③', 'マグネット魚釣り　Magnet Fishing', [
        ("Let's catch the colorful fish with a magnet fishing rod.", '磁石の釣竿で色とりどりの魚を釣ろう！'),
        ("Let's put a paper clip on each of the fish.", 'それぞれのお魚さんにペーパークリップを付けよう'),
        ("Let's catch the colorful fish.", 'カラフルなお魚さんをキャッチしよう！'),
        ('What color of fish shall we catch?', 'どの色のお魚さん釣る？'),
        ('How about the orange fish?', 'オレンジの魚はどう？'),
        ('We did it! ／ We got it!', 'やった〜！／ゲットした！'),
    ], ('魚釣りのプリント（Super Simple公式）', 'https://supersimple.com/article/magnet-fishing-game/')),
    ('④', 'マグネットアート　Magnet Art', [
        ("Let's paint with magnets!", 'マグネットでお絵描きしよう！'),
        ('Put a piece of paper on something sturdy, like a cutting board.', '紙を薄いまな板など何かしっかりした物の上に置こう。'),
        ('Put some paints and a metal piece on the paper.', '絵の具と鉄を紙の上に置こう'),
        ('Make it move with a magnet underneath.', '下からマグネットで動かそう！'),
    ], None),
]

# ---------- ヘアカット（とこさんの「hairdresser英語フレーズ.pdf」より） ----------
HAIR_MAKE = [
    ('Cut out the character with scissors.', 'キャラクターの顔部分をハサミで切る'),
    ('Roll it and tape it to make a tube.', '丸くチューブのようにする'),
    ('Cut construction paper into strips.', '色画用紙を細長くたくさん切る'),
    ('Glue it to the top and make hair.', '3を顔上部にのり付けして髪を作る'),
]
HAIR_PLAY = [
    ('Time for a haircut!', 'ヘアカットの時間だよ！'),
    ('His hair is so long!', '髪の毛すごい長いね！'),
    ('He needs a hair cut.', 'ヘアカットが必要だね'),
    ("Let's cut his hair a little shorter.", 'もうちょっと短くしてあげようね'),
    ("You're a hairdresser.", '美容師さんだね！'),
    ('Cut cut cut! Snip snip snip!', 'カット、カット、チョキン、チョキン！'),
    ('You have to do the other side, too.', '反対側もしないとね'),
    ("He's got curly hair.", '巻き髪だね'),
    ("He's got some long hair in the back, too.", '後ろも長いね'),
    ("Let's cut the front side, too.", '前側もカットしようね'),
    ("He's looking good!", 'よくなってきたね'),
]

# ---------- 5つのプレゼント（壁の言葉はDay3スライド「ステップ１で立ちはだかる壁とは？」より） ----------
GIFTS = [
    ('絵本', 'chip--axis', '絵本リスト35冊', 'どんなレベルの絵本がいいかわからない…', 'https://toko-ehon-35.pages.dev/', '絵本リストを見る', True),
    ('動画', '', '英語動画22選', '質の良い、見せても安心な動画が分からない…', 'https://toko-video-22.pages.dev/', '動画22選を見る', True),
    ('アクティビティ・語りかけ', '', 'マグネット遊び・ヘアカット遊び', '工作何したら？英語で声かけできない', 'activity/', 'アクティビティを見る', False),
]
THUMBS = {'絵本リスト35冊': 'ehon', '英語動画22選': 'video'}
# 2026/12/17 トコさんの解説動画（Googleドライブ。4GBあり、サイトには置けないのでリンクで開く）
VIDEO_BTNS = {'絵本リスト35冊': ('解説動画を見る', 'https://drive.google.com/file/d/1W_c-N0CUt8yNJm0aJFQBb8tD09vUUDrs/view')}

def tools(audio, pdf, extra_links=()):
    links = ''.join(f'<a class="btn btn--mocha" href="{escape(u)}" target="_blank" rel="noopener noreferrer">{escape(t)}</a>' for t, u in extra_links)
    return f"""<div class="tools">
<div class="tool"><h3>声かけフレーズを聞く</h3><audio controls preload="none" src="../assets/{audio}"></audio>
<p class="note">再生すると音が出ます。</p></div>
<div class="tool"><h3>フレーズを保存する</h3><a class="btn" href="../assets/{pdf}" target="_blank" rel="noopener">フレーズのPDFを開く</a>{links}</div>
</div>"""

def thumb(name, alt):
    return f'<img class="card-img" src="assets/thumbs/{name}.webp" alt="{escape(alt)}" width="1200" height="800" loading="lazy">'

def gift_card(label, chip_cls, title, wall, url, btn, external):
    target = ' target="_blank" rel="noopener"' if external else ''
    img = thumb(THUMBS.get(title, 'activity'), title)
    cls = 'card card--ehon' if title == '絵本リスト35冊' else 'card'
    video = ''
    if title in VIDEO_BTNS:
        v_text, v_url = VIDEO_BTNS[title]
        video = f'<a class="btn btn--mocha" href="{escape(v_url)}" target="_blank" rel="noopener noreferrer">{escape(v_text)}</a>'
    return (f'<article class="{cls}">{img}<span class="chip {chip_cls}">{escape(label)}</span><h3>{escape(title)}</h3>'
            f'<p class="wall"><b>こんなお悩みに</b><br>{escape(wall)}</p>'
            f'<a class="btn" href="{url}"{target}>{escape(btn)}</a>{video}</article>')

def build():
    DIST.mkdir(exist_ok=True)
    (DIST / 'assets').mkdir(exist_ok=True)
    (DIST / 'magnet').mkdir(exist_ok=True)
    (DIST / 'haircut').mkdir(exist_ok=True)
    (DIST / 'assets' / 'site.css').write_text(CSS.strip() + '\n')

    cards = ''.join(gift_card(*g) for g in GIFTS)
    cards += ('<article class="card">' + thumb('phonics', 'フォニックス遊び5選のワークシート') + '<span class="chip">フォニックス</span><h3>フォニックス遊び5選</h3>'
              '<p class="wall">印刷して、切って、すぐ遊べる！<br>英語絵本が「ひとりで読める」へ。1日5分の親子あそび</p>'
              '<a class="btn" href="phonics/">フォニックス遊びを見る</a></article>')
    cards += ('<article class="card">' + thumb('collab', 'コラボLIVEの様子') + '<span class="chip chip--mama">ママの勉強</span><h3>コラボLIVEコレクション</h3>'
              '<p class="wall">好評だったコラボLIVE3本を、動画とまとめで見られます。</p>'
              '<a class="btn" href="collab-live/">コラボLIVEコレクションを見る</a></article>')

    home = f"""<header class="hero hero--fv"><div class="fv">
<h1 class="fv-title"><img class="fv-img" src="assets/{FV_BANNER}" alt="LINE友だち特典 おうち英語ギフトボックス おうち英語に必要な要素が全てここに 今日からすぐに使えるコンテンツ集めました" width="1536" height="1024"></h1>
</div>{xmas_badge()}</header>
<main>
<section class="section section--bg"><div class="inner">
<h2 class="center">こんなお悩みがスッキリ！</h2>
<ul class="walls">
<li>どんなレベルの絵本がいいかわからない…</li>
<li>質の良い、見せても安心な動画が分からない…</li>
<li>工作何したら？英語で声かけできない</li>
<li>文字読みのスタート、何をすればいい？</li>
<li>おうち英語で大切な考え方、どこで学べばいいの？</li>
</ul>
<p>このお悩みを解決するヒントを、5つのプレゼントにまとめました。</p>
</div></section>
<section class="section"><div class="inner">
<h2 class="center">ギフトボックスの中身</h2>
<div class="cards">{xmas_section()}{cards}</div>
</div></section>
<section class="rt-emo"><div class="inner">
<span class="kicker center">ひとりで頑張るおうち英語は、<br>もうおしまい。</span>
<span class="rt-line" aria-hidden="true"></span>
<h2 class="center">Read &amp; Talk</h2>
<div class="rt-lead"><p>絵本の読み聞かせから、<br>日英の児童書を読み進める日まで。</p><p class="rt-key">10年後も、<br>その子の味方になる英語力を。</p><p>同じ想いの仲間と支え合いながら<br>育てていく、講座＆コミュニティです。</p></div>
<a class="btn btn--float" href="{RT_URL}" target="_blank" rel="noopener">Read &amp; Talkの詳細を見る</a>
</div></section>
</main>"""
    (DIST / 'index.html').write_text(page(SITE_TITLE, home))

    steps = ''
    for no, title, items, link in MAGNET:
        btn = f'<p style="margin:16px 0 0"><a class="btn btn--mocha" href="{link[1]}" target="_blank" rel="noopener noreferrer">{escape(link[0])}</a></p>' if link else ''
        steps += f'<div class="step"><h3><span class="no">{no}</span>{escape(title)}</h3>{phrases(items)}{btn}</div>'
    mag = f"""<header class="subhero"><div class="inner">
<span class="kicker"><a href="../activity/">親子で遊ぶアクティビティ</a></span>
<h1>マグネット遊びの<br>英語フレーズ</h1>
<p>マグネット遊びの時に使えるフレーズです。</p>
{tools('magnet-phrases.mp3', 'magnet-phrases.pdf')}
<a class="back" href="../">プレゼントの一覧へ戻る</a>
</div></header>
<main><section class="section"><div class="inner">{steps}
<div class="caution"><p>小さな磁石は、口に入れると危険です。遊ぶときは、必ず大人がそばで見ていてください。</p></div>
<a class="back" href="../">プレゼントの一覧へ戻る</a>
</div></section></main>"""
    mag = mag.replace('<a class="back" href="../">プレゼントの一覧へ戻る</a>', '<a class="back" href="../activity/">アクティビティの入口へ戻る</a>')
    (DIST / 'magnet' / 'index.html').write_text(page('マグネット遊びの英語フレーズ｜' + SITE_TITLE, mag, 1))

    hair = f"""<header class="subhero"><div class="inner">
<span class="kicker"><a href="../activity/">親子で遊ぶアクティビティ</a></span>
<h1>英語×工作をしよう！<br>ヘアカット遊び</h1>
<p>Let's be a hairdresser! Paper haircutting activity</p>
{tools('haircut-phrases.mp3', 'haircut-phrases.pdf', [('工作の動画（スーパーシンプル）', 'https://youtu.be/pbW-ijqedlo'), ('工作ワークシートPDF', 'https://tocomama.com/ehon/wp-content/uploads/2024/06/caities-classroom-game-craft-haircut.pdf')])}
<a class="back" href="../">プレゼントの一覧へ戻る</a>
</div></header>
<main><section class="section"><div class="inner">
<img class="photo" src="../assets/haircut-photo.webp" alt="紙で作ったヘアカットのキャラクター" width="488" height="496" loading="lazy">
<div class="step"><h3><span class="no">1</span>作るときの声かけ</h3>{phrases(HAIR_MAKE)}</div>
<div class="step"><h3><span class="no">2</span>ヘアカットで遊ぶときの声かけ</h3>{phrases(HAIR_PLAY)}</div>
<a class="back" href="../">プレゼントの一覧へ戻る</a>
</div></section></main>"""
    hair = hair.replace('<a class="back" href="../">プレゼントの一覧へ戻る</a>', '<a class="back" href="../activity/">アクティビティの入口へ戻る</a>')
    (DIST / 'haircut' / 'index.html').write_text(page('ヘアカット遊びの英語フレーズ｜' + SITE_TITLE, hair, 1))

def para(x):
    if isinstance(x, tuple) and x[0] == 'list':
        return '<ul>' + ''.join(f'<li>{escape(i)}</li>' for i in x[1]) + '</ul>'
    return f'<p>{escape(x)}</p>'

def live_svg():
    # コラボLIVE（オンライン対談）の絵：4分割の画面と再生ボタン。実際の画面は使わない
    tiles = [(20, 52, '#F2C1A8'), (204, 52, '#EBBEBE'), (20, 156, '#E9DDD6'), (204, 156, '#F7DCDC')]
    parts = ['<rect x="8" y="8" width="384" height="256" fill="#FFFFFF" stroke="#E4D8D2" stroke-width="2"/>',
             '<rect x="8" y="8" width="384" height="32" fill="#A5897A"/>']
    for i, c in enumerate(('#FFFFFF', '#F2C1A8', '#E09B9B')):
        parts.append(f'<rect x="{24 + i * 18}" y="20" width="10" height="10" fill="{c}"/>')
    for x, y, c in tiles:
        parts.append(f'<rect x="{x}" y="{y}" width="176" height="96" fill="{c}"/>')
        cx = x + 88
        parts.append(f'<circle cx="{cx}" cy="{y + 40}" r="18" fill="#FFFFFF" opacity=".9"/>')
        parts.append(f'<path d="M{cx - 34} {y + 96} Q{cx - 34} {y + 62} {cx} {y + 62} Q{cx + 34} {y + 62} {cx + 34} {y + 96} Z" fill="#FFFFFF" opacity=".9"/>')
    parts.append('<circle cx="200" cy="152" r="34" fill="#D9505F"/><path d="M190 134 L216 152 L190 170 Z" fill="#FFFFFF"/>')
    return ('<svg class="live-illust" viewBox="0 0 400 272" role="img" aria-label="オンラインで対談している画面の絵">'
            + ''.join(parts) + '</svg>')

def build_collab():
    (DIST / 'collab-live').mkdir(exist_ok=True)
    jump = ''.join(f'<li><a href="#live{i}">{escape(t)}</a></li>' for i, (t, *_) in enumerate(LIVES, 1))
    lives = ''
    for i, (title, vid, intro, guest, points) in enumerate(LIVES, 1):
        pts = ''.join(f'<details class="point"><summary>{escape(h)}</summary><div class="body">{"".join(para(x) for x in body)}</div></details>' for h, body in points)
        lives += f"""<section class="live" id="live{i}"><div class="inner">
<span class="num">LIVE {i:02d}</span>
<h2>{escape(title)}</h2>
<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{vid}" title="{escape(title)}" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen></iframe></div>
{''.join(para(x) for x in intro)}
<div class="guest"><b>{escape(guest[0])}</b><p>{escape(guest[1])}</p></div>
<p class="points-label">LIVEのまとめ（タップで開きます）</p>
{pts}
</div></section>"""
    body = f"""<header class="subhero"><div class="inner">
<span class="kicker">ママの勉強</span>
<h1>コラボLIVE<br>コレクション</h1>
<p>好評だったコラボLIVE3本を、動画とまとめでもう一度見られます。</p>
{live_svg()}
<ul class="jump">{jump}</ul>
<a class="back" href="../">プレゼントの一覧へ戻る</a>
</div></header>
<main>{lives}
<section class="section"><div class="inner center"><a class="back" href="../">プレゼントの一覧へ戻る</a></div></section>
</main>"""
    (DIST / 'collab-live' / 'index.html').write_text(page('コラボLIVEコレクション｜' + SITE_TITLE, body, 1))

def build_activity():
    (DIST / 'activity').mkdir(exist_ok=True)
    body = """<header class="subhero"><div class="inner">
<span class="kicker">アクティビティ・語りかけ</span>
<h1>親子で遊ぶ<br>英語アクティビティ</h1>
<p>絵本で出会ったことばを、遊びの中で使ってみる。おうちにあるもので、今日からできる2つの遊びです。</p>
<a class="btn btn--mocha" href="https://drive.google.com/file/d/1sMBE_lNxMectIg-KG1Jp_P2pKjKyUy9L/view" target="_blank" rel="noopener noreferrer">アクティビティ完全ガイド（動画）を見る</a>
<details class="effect">
<summary>アクティビティで、どんな効果があるの？</summary>
<div class="body"><ul>
<li>親子で声をかけ合いながら、楽しく英語に触れられる</li>
<li>遊びの中で同じフレーズを何度も使うので、ことばが残りやすい</li>
</ul></div>
</details>
<a class="back" href="../">プレゼントの一覧へ戻る</a>
</div></header>
<main><section class="section"><div class="inner">
<h2 class="center">どちらから始める？</h2>
<div class="acts">
<article class="act">
<img src="../assets/magnet-ocean.webp" alt="海の生き物と宝箱のマグネット迷路の絵" width="800" height="600" loading="lazy">
<div class="in">
<h3>マグネット遊び</h3>
<p class="for"><b>こんな子におすすめ</b>絵の具やお絵描きが好きな子。ハサミを使う前の小さな子も</p>
<ul><li>磁石にくっ付くものを探そう</li><li>マグネット迷路</li><li>マグネット魚釣り</li><li>マグネットアート（絵の具）</li></ul>
<a class="btn" href="../magnet/">マグネット遊びを見る</a>
</div></article>
<article class="act">
<img src="../assets/haircut-photo.webp" alt="紙で作ったヘアカットのキャラクター" width="488" height="496" loading="lazy">
<div class="in">
<h3>紙のヘアカット遊び</h3>
<p class="for"><b>こんな子におすすめ</b>ハサミが使える子。チョキチョキ切るのが好きな子</p>
<ul><li>工作の動画とワークシート</li><li>作るときの声かけ</li><li>ヘアカットで遊ぶときの声かけ</li></ul>
<a class="btn" href="../haircut/">ヘアカット遊びを見る</a>
</div></article>
</div>
<p class="center" style="margin-top:24px">どちらも、トコの声かけ音声とフレーズのPDFつきです。</p>
<div class="center"><a class="back" href="../">プレゼントの一覧へ戻る</a></div>
</div></section></main>"""
    (DIST / 'activity' / 'index.html').write_text(page('親子で遊ぶ英語アクティビティ｜' + SITE_TITLE, body, 1))

# フォニックス遊び5選（とこさんのPDF「フォニックス遊びワークシート(印刷用)」の言葉のまま）2026/12/17
PHONICS = [
    ('1', '音さがし', 'おうちの中で、その音で始まるものを探す', 'ママ「/b/ で始まるもの、どーれだ？」→ おうちの中で探して、見つけたものを下にかこう！（絵や文字で）', 2),
    ('2', '最初の音カルタ', 'ママが音を言う → 子どもが絵カードを取る', '切ってならべる → ママが /a/ /b/ /c/ /d/ /m/ /s/ と音だけ言う → 子どもがその音の絵をパッと取る！', 3),
    ('3', '体で文字づくり', 'カードの文字を体で作って、音を言う', '切って裏返す → 1枚めくって、親子で体で文字を作ろう → 最後に音を言う！', 4),
    ('4', '音ビンゴ', 'ママが音を言う → 子どもがマルをつける', 'よびふだを切って袋に入れる → ママが1枚引いて音を言う → 子どもはその文字にマル。1列そろったら Bingo！', 5),
    ('5', '音の入れかえ', '最初の文字カードを入れかえて、単語を作る', '切る →「at」「ig」の前に文字カードを置いて読んでみよう。c + at = cat！ h + at = hat！', 6),
]

def build_phonics():
    (DIST / 'phonics').mkdir(exist_ok=True)
    steps = ''
    for no, title, summary, how, pg in PHONICS:
        steps += (f'<div class="step"><h3><span class="no">{no}</span>{escape(title)}</h3>'
                  f'<p class="ph-sum">{escape(summary)}</p>'
                  f'<p class="ph-how"><b>遊び方</b>{escape(how)}</p>'
                  f'<img class="ph-page" src="../assets/phonics/page{pg}.webp" alt="{escape(title)}のワークシート" width="900" height="1272" loading="lazy"></div>')
    body = f"""<header class="subhero"><div class="inner">
<span class="kicker">印刷して、切って、すぐ遊べる！</span>
<h1>おうちでできる<br>フォニックス遊び5選</h1>
<p>英語絵本が「ひとりで読める」へ。1日5分の親子あそび</p>
<div class="tools"><div class="tool"><h3>ワークシートを印刷する</h3><a class="btn" href="../assets/phonics.pdf" target="_blank" rel="noopener">印刷用のPDFを開く</a>
<p class="note">A4で6ページです。</p></div></div>
<a class="back" href="../">プレゼントの一覧へ戻る</a>
</div></header>
<main><section class="section"><div class="inner">
<div class="ph-before"><h2>はじめる前に</h2><ul>
<li>A4で印刷して、線にそって切るだけ。厚紙に印刷すると長く使えます</li>
<li>文字の名前（エー、ビー）ではなく、音（ア、ブッ）で言うのがコツ</li>
<li>できたら大げさにほめて、1回5分で終わりにしよう</li>
</ul></div>
{steps}
<div class="center"><a class="btn" href="../assets/phonics.pdf" target="_blank" rel="noopener">印刷用のPDFを開く</a></div>
<div class="center"><a class="back" href="../">プレゼントの一覧へ戻る</a></div>
</div></section></main>"""
    (DIST / 'phonics' / 'index.html').write_text(page('フォニックス遊び5選｜' + SITE_TITLE, body, 1))

# ---------- 12/25までのクリスマス限定（トコさんのCanva「A Reindeer Craft」より） ----------
# 2026/12/26 0:00（日本時間）を過ぎて組み立てると、クリスマスの内容が消えて冬のバナーに替わる。
# 26日の朝の組み立ては .github/workflows の schedule が動かす。手元で確かめるとき：BUILD_NOW=2026-12-26T06:00 python3 build.py
JST = timezone(timedelta(hours=9))
NOW = datetime.fromisoformat(os.environ['BUILD_NOW']).replace(tzinfo=JST) if os.environ.get('BUILD_NOW') else datetime.now(JST)
XMAS_ON = NOW < datetime(2026, 12, 26, tzinfo=JST)
FV_BANNER = 'fv-banner.webp' if XMAS_ON else 'fv-banner-fuyu.webp'
XMAS_THINGS = [
    ('paper plate', '紙皿'),
    ('brown craft paint', '茶色の絵の具'),
    ('googly eyes', '動く目玉（ギョロ目シール）'),
    ('glue stick', 'スティックのり'),
    ('pencil / pen', 'えんぴつ・ペン'),
    ('scissors', 'はさみ'),
    ('red pom pom', '赤いポンポン'),
    ('different shades of brown construction paper', '色のちがう茶色の画用紙'),
]
XMAS_STEPS = [
    ('Paint the bottom of a paper plate with the brown craft paint.', '紙皿の裏を茶色の絵の具でぬる'),
    ("Trace both of your hands on a dark brown piece of construction paper and cut them out. These are going to be your reindeer's antlers!", 'こげ茶の画用紙に両手をなぞって切りとる。これがトナカイのツノになるよ！'),
    ('To make the muzzle, cut a small oval out of light brown paper.', '明るい茶色の紙を小さなだ円に切って、口のまわりを作る'),
    ('To make ears, cut big and small ear shapes from two shades of brown paper.', '2色の茶色の紙で、大きい耳と小さい耳を切る'),
    ('Put all the parts together with glue.', 'ぜんぶのパーツをのりで貼り合わせる'),
    ("All done! You can try Santa's face, too!", 'できあがり！サンタさんの顔も作ってみてね'),
]
XMAS_TALK = [
    ("Let's paint the plate brown.", 'お皿を茶色にぬろう'),
    ("Put your hand here. Let's trace it.", '手をここに置いてね。なぞろうね'),
    ('Wow, these are big antlers!', 'わあ、大きなツノだね！'),
    ('Where does the nose go?', 'お鼻はどこにつける？'),
    ('Rudolph has a red nose!', 'ルドルフは赤いお鼻だね！'),
    ("What's your reindeer's name?", 'トナカイさんのお名前は？'),
    ("It's so cute! Let's hang it on the wall / on the Christmas tree!", 'とっても可愛いね！壁にかけよう／クリスマスツリーに飾ろう'),
]

def xmas_section():
    if not XMAS_ON:
        return ''
    return ('<article class="card card--xmas" id="xmas">' + thumb('reindeer-done', '紙皿で作ったトナカイの完成図')
            + '<span class="chip chip--xmas">12/25までクリスマス限定プレゼント</span>'
            '<h3>紙皿deトナカイを作るアクティビティ</h3>'
            '<p class="wall"><b>声かけ付き</b><br>英語の声かけフレーズつきで、親子でクリスマス工作を楽しめます。</p>'
            '<a class="btn" href="christmas/">トナカイを作ってみる</a></article>')

def xmas_badge():
    if not XMAS_ON:
        return ''
    return '<p class="fv-limit"><a class="hero-limit" href="#xmas">🎄 12/25まで限定プレゼント配布中</a></p>'

def build_xmas():
    if not XMAS_ON:
        # トナカイのページを消して、前のリンクから来た人は一覧へ送る
        shutil.rmtree(DIST / 'christmas', ignore_errors=True)
        (DIST / '_redirects').write_text('/christmas / 302\n/christmas/* / 302\n')
        return
    (DIST / 'christmas').mkdir(exist_ok=True)
    nums = '①②③④⑤⑥'
    steps = ''.join(f'<li><img src="../assets/reindeer/step{i}.webp" alt="作り方{nums[i-1]}の写真" width="280" height="280" loading="lazy">'
                    f'<div><span class="n">{nums[i-1]}</span><span class="ja">{escape(ja)}</span><span class="en">{escape(en)}</span></div></li>'
                    for i, (en, ja) in enumerate(XMAS_STEPS, 1))
    things = ''.join(f'<li><span class="ja">{escape(ja)}</span><span class="en">{escape(en)}</span></li>' for en, ja in XMAS_THINGS)
    body = f"""<header class="subhero subhero--xmas"><div class="inner">
<img class="xm-hero-img" src="../assets/thumbs/reindeer.webp" alt="A Reindeer Craft" width="1200" height="800">
<span class="kicker">12/25までクリスマス限定プレゼント</span>
<h1>紙皿deトナカイを<br>作ろう！</h1>
<p>Let's make a reindeer craft. 紙皿と画用紙で作れる、クリスマスの親子工作です。</p>
<div class="tools"><div class="tool"><h3>作り方シートを印刷する</h3><a class="btn" href="../assets/reindeer-craft.pdf" target="_blank" rel="noopener">印刷用のPDFを開く</a>
<p class="note">A4で1ページです。</p></div>
<div class="tool"><h3>参考動画を見る</h3><a class="btn btn--mocha" href="https://www.youtube.com/live/73HF1wB1z2E" target="_blank" rel="noopener noreferrer">参考動画（スーパーシンプル）</a>
<p class="note">Super Simple 公式の「Christmas Time - Caitie's Classroom Live!」です。</p></div></div>
<a class="back" href="../">プレゼントの一覧へ戻る</a>
</div></header>
<main><section class="section"><div class="inner">
<div class="step"><h3><span class="no">1</span>用意するもの　Things you need</h3><div class="xm-things"><ul class="xm-list">{things}</ul><img src="../assets/reindeer/things.webp" alt="用意するもの（紙皿・画用紙・絵の具など）" width="428" height="340" loading="lazy"></div></div>
<div class="step"><h3><span class="no">2</span>作り方　How to make</h3><ol class="xm-steps">{steps}</ol></div>
<div class="step"><h3><span class="no">3</span>作りながらの声かけ</h3>{phrases(XMAS_TALK)}</div>
<div class="xm-sheet"><h3>印刷用の作り方シート</h3><img src="../assets/reindeer/page.webp" alt="A Reindeer Craft の作り方シート" width="900" height="1273" loading="lazy"><a class="btn" href="../assets/reindeer-craft.pdf" target="_blank" rel="noopener">印刷用のPDFを開く</a></div>
<div class="center"><a class="back" href="../">プレゼントの一覧へ戻る</a></div>
</div></section></main>"""
    (DIST / 'christmas' / 'index.html').write_text(page('紙皿deトナカイ｜' + SITE_TITLE, body, 1))

if __name__ == '__main__':
    build_xmas()
    build_phonics()
    build_activity()
    build_collab()
    build()
    print('built')
