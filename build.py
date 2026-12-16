# トコさんのプレゼントまとめサイトを組み立てる（2026/12/16）
# 文章はとこさんのPDFの言葉をそのまま使う。作り直すときは python3 build.py
from pathlib import Path
from html import escape

ROOT = Path(__file__).parent
DIST = ROOT / 'dist'

SITE_TITLE = 'トコのおうち英語プレゼント'  # 仮の名前。決まったらここだけ変える

CSS = """
:root{--white:#fff;--pale:#F2FBFD;--cream:#FFFBEE;--pink:#EE5960;--turquoise:#23B7C8;--blue:#168FCC;
--purple:#8E4AA3;--yellow:#F8C83E;--green:#66B84B;--ink:#46545A;--deep:#176F91;--line:#D5E6EA;}
*,*::before,*::after{box-sizing:border-box;border-radius:0}
body{margin:0;color:var(--ink);background:var(--white);font-family:"Zen Kaku Gothic New","Yu Gothic",sans-serif;
font-size:16px;line-height:1.9;word-break:auto-phrase;overflow-wrap:break-word}
a{color:inherit}img{display:block;max-width:100%;height:auto}
h1,h2,h3{color:var(--deep);font-family:"M PLUS Rounded 1c","Yu Gothic",sans-serif;font-weight:800;line-height:1.45;margin:0 0 20px}
h1{font-size:32px}h2{font-size:26px}h3{font-size:19px;margin-bottom:12px}
p{margin:0 0 16px}
.inner{width:min(100% - 40px,760px);margin:0 auto}
.rainbow{height:8px;background:linear-gradient(90deg,var(--pink) 0 20%,var(--yellow) 20% 40%,var(--green) 40% 60%,var(--turquoise) 60% 80%,var(--purple) 80%)}
.hero{background:var(--pale);padding:48px 0 40px;border-bottom:1px solid var(--line)}
.hero .kicker{display:inline-block;margin-bottom:12px;padding:2px 12px;background:var(--white);border:1px solid var(--line);
color:var(--purple);font-family:"M PLUS Rounded 1c",sans-serif;font-weight:700;font-size:15px}
.hero p.lead{font-size:17px;margin:0}
.section{padding:56px 0;border-bottom:1px solid var(--line)}
.section--cream{background:var(--cream)}
.shelf-head{display:flex;align-items:center;gap:12px;margin-bottom:20px}
.shelf-head .num{flex:none;width:44px;height:44px;display:grid;place-items:center;color:var(--white);
font-family:"M PLUS Rounded 1c",sans-serif;font-weight:800;font-size:20px}
.shelf-head h2{margin:0}
.c-pink{background:var(--pink)}.c-blue{background:var(--blue)}.c-purple{background:var(--purple)}
.cards{display:grid;gap:16px}
.card{display:block;background:var(--white);border:1px solid var(--line);border-top:4px solid var(--turquoise);padding:20px;text-decoration:none}
.card h3{margin-bottom:8px}.card p{margin:0 0 14px}
.card .go{display:flex;justify-content:space-between;align-items:center;min-height:52px;padding:0 18px;
background:var(--deep);color:var(--white);font-weight:700;font-size:17px}
.card .go::after{content:"";width:9px;height:9px;border-top:2px solid currentColor;border-right:2px solid currentColor;transform:rotate(45deg)}
.card.soon{border-top-color:var(--line)}
.card.soon .go{background:var(--line);color:var(--ink)}.card.soon .go::after{display:none}
.tag{display:inline-block;margin-bottom:8px;padding:0 10px;font-size:14px;font-weight:700;color:var(--deep);background:var(--pale);border:1px solid var(--line)}
.back{display:inline-block;margin:20px 0 0;font-size:15px;color:var(--deep)}
.tools{display:grid;gap:12px;margin-top:8px}
.tool{border:1px solid var(--line);background:var(--white);padding:18px 20px}
.tool h3{font-size:18px;margin-bottom:10px}
.tool audio{width:100%;display:block}
.tool .note{font-size:14px;margin:8px 0 0}
.btn{display:flex;justify-content:space-between;align-items:center;min-height:56px;padding:0 20px;
background:var(--pink);color:var(--white);font-weight:700;font-size:17px;text-decoration:none}
.btn::after{content:"";width:9px;height:9px;border-top:2px solid currentColor;border-right:2px solid currentColor;transform:rotate(45deg)}
.btn--blue{background:var(--blue)}
.btn + .btn{margin-top:10px}
.photo{width:min(100%,280px);margin:0 auto 24px;border:1px solid var(--line)}
.step{margin-top:40px}
.step:first-child{margin-top:0}
.step h3{display:flex;gap:10px;align-items:baseline}
.step h3 .no{color:var(--pink)}
.phrases{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}
.phrases li{padding:14px 0;border-bottom:1px solid var(--line)}
.phrases .en{display:block;color:var(--deep);font-weight:700;font-size:17px;line-height:1.6}
.phrases .ja{display:block;margin-top:4px}
.caution{margin-top:28px;padding:16px 20px;background:var(--white);border:1px solid var(--line);border-left:4px solid var(--yellow)}
.caution p{margin:0}
.footer{padding:32px 0 40px;text-align:center;font-size:14px;color:var(--ink)}
.footer p{margin:0}
@media (min-width:720px){body{font-size:17px}h1{font-size:40px}h2{font-size:30px}h3{font-size:20px}
.cards--2{grid-template-columns:1fr 1fr}.tools{grid-template-columns:1fr 1fr}.hero{padding:72px 0 56px}.section{padding:72px 0}}
"""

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
<link href="https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@700;800&family=Zen+Kaku+Gothic+New:wght@400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}assets/site.css">
</head>
<body>
<div class="rainbow" aria-hidden="true"></div>
{body}
<footer class="footer"><div class="inner"><p>{escape(SITE_TITLE)}</p><p>© Read &amp; Talk 2026　無断転載・複製を禁じます。</p></div></footer>
</body>
</html>
"""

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

def tools(audio, pdf, extra_links=()):
    links = ''.join(f'<a class="btn btn--blue" href="{escape(u)}" target="_blank" rel="noopener noreferrer">{escape(t)}</a>' for t, u in extra_links)
    return f"""<div class="tools">
<div class="tool"><h3>声かけフレーズを聞く</h3><audio controls preload="none" src="../assets/{audio}"></audio>
<p class="note">再生すると音が出ます。</p></div>
<div class="tool"><h3>フレーズを保存する</h3><a class="btn" href="../assets/{pdf}" target="_blank" rel="noopener">フレーズのPDFを開く</a>{links}</div>
</div>"""

def build():
    DIST.mkdir(exist_ok=True)
    (DIST / 'assets').mkdir(exist_ok=True)
    (DIST / 'assets' / 'site.css').write_text(CSS.strip() + '\n')

    # 入口
    home = f"""<header class="hero"><div class="inner">
<span class="kicker">プレゼント</span>
<h1>{escape(SITE_TITLE)}</h1>
<p class="lead">親子で遊べるアクティビティと、<br>おうち英語を応援するコンテンツを<br>ひとつにまとめました。</p>
</div></header>
<main>
<section class="section"><div class="inner">
<div class="shelf-head"><span class="num c-pink">1</span><h2>親子で遊ぶ</h2></div>
<div class="cards cards--2">
<a class="card" href="magnet/"><span class="tag">アクティビティ</span><h3>マグネット遊び</h3><p>磁石さがし・迷路・魚釣り・お絵描き。遊びながら使える英語の声かけと音声つき。</p><span class="go">マグネット遊びを見る</span></a>
<a class="card" href="haircut/"><span class="tag">アクティビティ</span><h3>紙のヘアカット</h3><p>紙で作ったキャラクターの髪を切って遊ぶ工作。作り方と遊ぶときの声かけと音声つき。</p><span class="go">ヘアカットを見る</span></a>
</div></div></section>
<section class="section section--cream"><div class="inner">
<div class="shelf-head"><span class="num c-blue">2</span><h2>英語を応援するコンテンツ</h2></div>
<div class="cards cards--2">
<a class="card" href="https://toko-video-22.pages.dev/" target="_blank" rel="noopener"><span class="tag">動画</span><h3>英語動画22選</h3><p>年齢や好きなものから、今のお子さんに合う英語動画を探せます。</p><span class="go">動画22選を見る</span></a>
<a class="card" href="https://toko-ehon-35.pages.dev/" target="_blank" rel="noopener"><span class="tag">絵本</span><h3>絵本リスト35冊</h3><p>トコの絵本棚から、親子で読みたい絵本を35冊。</p><span class="go">絵本リストを見る</span></a>
</div></div></section>
<section class="section"><div class="inner">
<div class="shelf-head"><span class="num c-purple">3</span><h2>ママの勉強</h2></div>
<div class="cards">
<div class="card soon"><span class="tag">コラボLIVE</span><h3>好評だったコラボLIVEのまとめ</h3><p>英語の専門家の方々とのコラボLIVEを、まとめて見られるようにします。</p><span class="go">準備中</span></div>
</div></div></section>
</main>"""
    (DIST / 'index.html').write_text(page(SITE_TITLE, home))

    # マグネット
    steps = ''
    for no, title, items, link in MAGNET:
        btn = f'<p style="margin:16px 0 0"><a class="btn btn--blue" href="{link[1]}" target="_blank" rel="noopener noreferrer">{escape(link[0])}</a></p>' if link else ''
        steps += f'<div class="step"><h3><span class="no">{no}</span>{escape(title)}</h3>{phrases(items)}{btn}</div>'
    mag = f"""<header class="hero"><div class="inner">
<span class="kicker">親子で遊ぶ</span>
<h1>マグネット遊びの<br>英語フレーズ</h1>
<p class="lead">マグネット遊びの時に使えるフレーズです。</p>
{tools('magnet-phrases.mp3', 'magnet-phrases.pdf')}
<a class="back" href="../">プレゼントの一覧へ戻る</a>
</div></header>
<main><section class="section"><div class="inner">{steps}
<div class="caution"><p>小さな磁石は、口に入れると危険です。遊ぶときは、必ず大人がそばで見ていてください。</p></div>
<a class="back" href="../">プレゼントの一覧へ戻る</a>
</div></section></main>"""
    (DIST / 'magnet' / 'index.html').write_text(page('マグネット遊びの英語フレーズ｜' + SITE_TITLE, mag, 1))

    # ヘアカット
    hair = f"""<header class="hero"><div class="inner">
<span class="kicker">親子で遊ぶ</span>
<h1>英語×工作をしよう！<br>ヘアカット遊び</h1>
<p class="lead">Let's be a hairdresser! Paper haircutting activity</p>
{tools('haircut-phrases.mp3', 'haircut-phrases.pdf', [('工作の動画（スーパーシンプル）', 'https://youtu.be/pbW-ijqedlo'), ('工作ワークシートPDF', 'https://tocomama.com/ehon/wp-content/uploads/2024/06/caities-classroom-game-craft-haircut.pdf')])}
<a class="back" href="../">プレゼントの一覧へ戻る</a>
</div></header>
<main><section class="section"><div class="inner">
<img class="photo" src="../assets/haircut-photo.webp" alt="紙で作ったヘアカットのキャラクター" width="488" height="496" loading="lazy">
<div class="step"><h3><span class="no">1</span>作るときの声かけ</h3>{phrases(HAIR_MAKE)}</div>
<div class="step"><h3><span class="no">2</span>ヘアカットで遊ぶときの声かけ</h3>{phrases(HAIR_PLAY)}</div>
<a class="back" href="../">プレゼントの一覧へ戻る</a>
</div></section></main>"""
    (DIST / 'haircut' / 'index.html').write_text(page('ヘアカット遊びの英語フレーズ｜' + SITE_TITLE, hair, 1))

if __name__ == '__main__':
    build()
    print('built')
