#!/usr/bin/env python3
"""Trend "Things I'm leaving behind in 2026" (New Engen, 18/12/2026: lista do que fica no ano velho, em carrossel, sem
áudio) na versão Star: "Coisas que o seu câmbio deixa em 2026". Carrossel 1080x1350, 7 slides, 0 crédito, sem gravação,
sem cena de IA, sem número: capa; 5 itens com carimbo vermelho "FICA EM 2026" (óleo vencido, filtro entupido, tranco na
troca de marcha, troca pela metade só pelo bujão, "depois eu vejo isso"); CTA "Em 2027, ele começa assim" com troca
completa, filtro novo, máquina, 10x sem juros, "Aqui na Star a gente resolve.", WhatsApp e endereço sem o bairro.
Sem a campanha do ar (sai em 31/12 e não promete horário de véspera de feriado).
Fotos: VW (reel_cortes_cambio_tokyo_sem_audio, sem texto até 11,6 s), Cronos (faixa limpa do reel_cronos_ramone_v2),
filtro novo x velho da Pajero (2026-12/fontes/carro_1216), visor FLUIDO USADO (acervo das agências, visor_oleo_velho_novo).
Uso: python3 trend_deixa_em_2026.py"""
import os, sys, subprocess
REPO = os.path.expanduser("~/staroleo-instagram"); sys.path.insert(0, REPO + "/_codigo")
from star_lib import *
from PIL import Image, ImageDraw, ImageFilter
O = REPO + "/2026-12/trends/"; T = "/tmp/trend_2026"; os.makedirs(T, exist_ok=True)
W, H = 1080, 1350
VW = REPO + "/2026-11/lote-2026-11-27/reel_cortes_cambio_tokyo_sem_audio.mp4"
CR = REPO + "/2026-10/lote-2026-10-23/reel_cronos_ramone_v2.mp4"
VIS = REPO + "/_acervo/agencias/brutos/visor_oleo_velho_novo.mp4"
CRE = REPO + "/2026-12/lote-2026-12-07/reel_creta_ja_passou.mp4"
FIL = REPO + "/2026-12/fontes/carro_1216/foto_filtro_novo_velho.jpg"
END_ADDR = "Estr. dos Bandeirantes, 841"
N = 7
RED = (229, 57, 53)

def frame(src, t, nome, crop=None):
    p = f"{T}/{nome}.png"
    vf = ["-vf", crop] if crop else []
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", src, "-frames:v", "1", *vf, p], check=True)
    return Image.open(p).convert("RGB")

def topo(c, n):
    d = ImageDraw.Draw(c)
    d.text((60, 52), "O QUE FICA EM 2026", font=bc(40), fill=WHITE)
    t = f"{n:02d}/{N:02d}"; d.text((W - 60 - d.textlength(t, font=bc(40)), 52), t, font=bc(40), fill=GOLD)

def rodape(c):
    l = LOGO.resize((150, round(LOGO.height * 150 / LOGO.width))); c.paste(l, ((W - 150) // 2, H - 92), l)

def carimbo(c, texto="FICA EM 2026", cx=W - 250, cy=560, ang=14):
    f = bc(70); tmp = Image.new("RGBA", (560, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(tmp)
    tw = d.textlength(texto, font=f); x0 = (560 - tw) / 2 - 28
    d.rounded_rectangle((x0, 22, x0 + tw + 56, 148), radius=14, outline=RED + (255,), width=9)
    d.text((280, 85), texto, font=f, fill=RED + (255,), anchor="mm")
    tmp = tmp.rotate(ang, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", tmp.size, (255, 255, 255, 0)); sd = ImageDraw.Draw(sh)
    c.paste(tmp, (int(cx - tmp.width / 2), int(cy - tmp.height / 2)), tmp)

def slide_item(foto, n, titulo, sub, out, fy=0.5):
    c = Image.new("RGB", (W, H), GRAF)
    ph = cover(foto, W - 120, 700, fy=fy)
    ph = Image.blend(ph, Image.new("RGB", ph.size, (60, 60, 60)), 0.12)
    m = Image.new("L", ph.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, ph.width, ph.height), radius=34, fill=255)
    c.paste(ph, (60, 140), m)
    carimbo(c, cy=760)
    d = ImageDraw.Draw(c)
    y = 880
    for i, linha in enumerate(titulo):
        f = bc(96)
        while d.textlength(linha, font=f) > W - 120: f = bc(f.size - 4)
        d.text((60, y), linha, font=f, fill=WHITE if i == 0 else GOLD); y += 100
    for linha in quebrar(d, sub, mr(38), W - 120):
        d.text((60, y + 14), linha, font=mr(38), fill=MUTED); y += 50
    topo(c, n); rodape(c); c.save(out, quality=93)

def capa(foto, out):
    c = cover(foto, W, H, fy=0.75)
    c = grad(c, top=260, top_a=190, bot=900, bot_a=235, full=0.35)
    d = ImageDraw.Draw(c)
    pill(d, 60, 700, "LISTA DE FIM DE ANO", bc(42), GRAF, GOLD, padx=24, pady=10)
    y = 790
    for linha, cor in [("COISAS QUE O SEU", WHITE), ("CÂMBIO DEIXA", WHITE), ("EM 2026", GOLD)]:
        d.text((60, y), linha, font=bc(124), fill=cor, stroke_width=4, stroke_fill=GRAF); y += 128
    d.text((60, y + 18), "ARRASTA PRO LADO  >>", font=bc(44), fill=WHITE)
    topo(c, 1); c.save(out, quality=93)

def slide_texto(n, out):
    c = Image.new("RGB", (W, H), GRAF); d = ImageDraw.Draw(c)
    d.text((W / 2, 400), "“", font=bc(300), fill=GOLD, anchor="mm")
    for i, (linha, cor) in enumerate([("DEPOIS", WHITE), ("EU VEJO ISSO.", WHITE)]):
        ctext(d, W, 470 + i * 140, linha, bc(150), cor)
    ctext(d, W, 800, "A frase que mais saiu cara em 2026.", mr(42), MUTED)
    carimbo(c, cx=W / 2, cy=1010, ang=-6)
    topo(c, n); rodape(c); c.save(out, quality=93)

def cta(n, out):
    c = Image.new("RGB", (W, H), GRAF); d = ImageDraw.Draw(c)
    ctext(d, W, 170, "EM 2027,", bc(120), WHITE)
    ctext(d, W, 295, "ELE COMEÇA ASSIM:", bc(120), GOLD)
    y = 500
    for txt in ["Troca completa do óleo do câmbio", "Filtro novo no lugar do velho", "Feita na máquina especializada",
                "Em até 10x sem juros"]:
        d.rounded_rectangle((110, y, 184, y + 74), radius=14, fill=GOLD)
        d.line([(126, y + 38), (142, y + 54), (170, y + 20)], fill=GRAF, width=9, joint="curve")
        d.text((215, y + 37), txt, font=mr(44), fill=WHITE, anchor="lm"); y += 112
    ctext(d, W, 980, "Aqui na Star a gente resolve.", mrs(48), WHITE)
    pill(d, W / 2, 1090, f"WHATSAPP  {WA}", bc(60), GRAF, GOLD, padx=34, pady=16, center=True)
    ctext(d, W, 1180, END_ADDR, mr(36), MUTED)
    topo(c, n); rodape(c); c.save(out, quality=93)

if __name__ == "__main__":
    vw_carter = frame(VW, 5.0, "vw_carter")
    vw_balde = frame(CRE, 2.0, "creta_balde", "crop=1080:883:0:346")
    cr_borra = frame(CR, 8.8, "cr_borra", "crop=1080:787:0:480")
    visor = frame(VIS, 1.0, "visor")
    filtro = carregar(FIL)
    capa(vw_carter, O + "deixa2026_01.jpg")
    slide_item(cr_borra, 2, ["ÓLEO", "VENCIDO"], "Escuro, grosso e cheio de borra no cárter.", O + "deixa2026_02.jpg")
    slide_item(filtro, 3, ["FILTRO", "ENTUPIDO"], "O filtro segura a sujeira do câmbio. Uma hora ele não aguenta mais.", O + "deixa2026_03.jpg")
    slide_item(visor, 4, ["TRANCO NA", "TROCA DE MARCHA"], "Muitas vezes é o óleo do câmbio pedindo troca.", O + "deixa2026_04.jpg", fy=0.45)
    slide_item(vw_balde, 5, ["TROCA", "PELA METADE"], "Só tirar pelo bujão deixa boa parte do óleo velho lá dentro.", O + "deixa2026_05.jpg")
    slide_texto(6, O + "deixa2026_06.jpg")
    cta(7, O + "deixa2026_07.jpg")
    folha_previa([O + f"deixa2026_0{i}.jpg" for i in range(1, 8)], T + "/previa.jpg")
    print("ok")
