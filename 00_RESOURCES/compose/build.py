# Imagens do e-mail "Festas que são mais do que festas" (Natal + Réveillon + bloco Vale in Black) — 23/11
# Tipografia: Red Hat Display branca + Retro Signature amarela (#FEEC00) nas palavras especiais (padrão das redes).
import subprocess, pathlib
from PIL import Image
J = pathlib.Path(__file__).resolve().parents[2]
SRC = J/'00_RESOURCES'/'src'; OUT = J/'assets'; TMP = J/'00_RESOURCES'/'compose'
CHROME = r'C:/Program Files/Google/Chrome/Application/chrome.exe'
u = lambda p: (SRC/p).as_uri()
BASE = f"""<style>
@font-face{{font-family:Retro;src:url('{u('RetroSignature.otf')}')}}
@font-face{{font-family:RHD;src:url('{u('RedHatDisplay-Medium.ttf')}');font-weight:500}}
@font-face{{font-family:RHD;src:url('{u('RedHatDisplay-Bold.ttf')}');font-weight:700}}
@font-face{{font-family:RHD;src:url('{u('RedHatDisplay-ExtraBold.ttf')}');font-weight:800}}
@font-face{{font-family:RHD;src:url('{u('RedHatDisplay-Black.ttf')}');font-weight:900}}
@font-face{{font-family:Palisade;src:url('{u('Palisade.otf')}')}}
@font-face{{font-family:CinzelB;src:url('{u('Cinzel-Bold.ttf')}');font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{background:#2A3A76;overflow:hidden}}
body{{position:relative;color:#fff;font-family:RHD,Arial,sans-serif}}
.retro{{font-family:Retro,cursive;color:#FEEC00;font-weight:400;line-height:1}}
.gold{{font-family:CinzelB,serif;background:linear-gradient(180deg,#fde7a8 0%,#f1c867 45%,#b98a3a 100%);-webkit-background-clip:text;background-clip:text;color:transparent}}
.pal{{font-family:Palisade,cursive;font-weight:400;line-height:1;color:#fff}}
.sh{{text-shadow:0 3px 18px rgba(10,18,45,.55)}}</style>"""

def render(name, w, h, body, q=82):
    html = TMP/f'{name}.html'
    html.write_text(f'<!doctype html><meta charset="utf-8">{BASE}<body style="width:{w}px;height:{h}px">{body}</body>', encoding='utf-8')
    png = TMP/f'{name}.png'
    subprocess.run([CHROME,'--headless=new','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1',
        '--allow-file-access-from-files',f'--window-size={w},{h}','--virtual-time-budget=4000',f'--screenshot={png}',html.as_uri()],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    Image.open(png).convert('RGB').save(OUT/f'{name}.jpg', quality=q, optimize=True, progressive=True)
    print(name, (OUT/f'{name}.jpg').stat().st_size//1024, 'KB')

# 1) HERO 1200x1300 — família na piscina (@viagemcombebes) + "Festas que são mais do que festas"
render('01-hero-festas', 1200, 1300, f"""
<div style="position:absolute;inset:0;background:url('{u('hero-familia-piscina-viagemcombebes.webp')}') center 0%/cover no-repeat"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(26,38,86,.86) 0%,rgba(26,38,86,.55) 24%,rgba(26,38,86,0) 42%)"></div>
<div class="sh" style="position:absolute;left:0;right:0;top:4px;text-align:center">
  <div class="retro" style="font-size:290px;margin-left:-20px;line-height:.9">Festas</div>
  <div style="font-size:60px;font-weight:900;letter-spacing:.5px;margin-top:-26px">que são mais do que festas</div>
</div>
<div style="position:absolute;right:26px;bottom:22px;font-size:20px;font-weight:500;color:rgba(255,255,255,.85);text-shadow:0 1px 6px rgba(0,0,0,.6)">Imagem: @viagemcombebes</div>""")

# 2) CARDS 600x900 (cada card ocupa metade do e-mail, sem margens) — foto 4:5 + título dourado + frase com palavra especial em Retro Signature
def card(name, img, pos, titulo_html, l1, l2):
    render(name, 600, 900, f"""
<div style="position:absolute;inset:0;background:url('{u(img)}') {pos if '/' in pos else pos+'/cover'} no-repeat"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(26,38,86,0) 46%,rgba(26,38,86,.8) 70%,#1a2656 87%,#1a2656 100%)"></div>
<div class="sh" style="position:absolute;left:20px;right:20px;bottom:30px;text-align:center">
  {titulo_html}
  <div style="font-size:33px;font-weight:800;line-height:1.2;margin-top:18px;white-space:nowrap">{l1} {l2}</div>
</div>""")

card('02-card-natal', 'natal-familia-holi-fest.webp', 'center 30%',
     f"<img src=\"{u('kv-natal.png')}\" style=\"display:block;width:380px;margin:0 auto;filter:drop-shadow(0 4px 14px rgba(0,0,0,.6))\">",
     'Veja tudo o que', 'preparamos')
card('03-card-reveillon', 'reveillon-festa-noturna-piscina.webp', 'center 0%/auto 790px;background-color:#1a2656',
     f"<div class=\"pal\" style=\"font-size:92px\">Réveillon</div><img src=\"{u('kv-2026-7.png')}\" style=\"display:block;width:200px;margin:-30px auto 0;filter:drop-shadow(0 4px 14px rgba(0,0,0,.6))\">",
     'A virada que', 'ninguém esquecerá')

# 3) Foto aérea do bosque 1200x640 (bloco Vale in Black: imagem acima, texto abaixo)
render('04-aerea-bosque', 1200, 640, f"""
<div style="position:absolute;inset:0;background:url('{u('black-aerea-bosque.png')}') center 62%/cover no-repeat"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(9,9,9,0) 70%,#090909 100%)"></div>""")
