#!/usr/bin/env python3
"""Lote 2026-12-22 (produção diária de 22/12, na nuvem SEM a pasta do notebook: repositório + acervo das agências).
  29/12 (ter) 11h50 "Já passou aqui · BMW X1" (quadro 1,0 s do editado bmw_cambio_ATENCAO_melhor_preco.mp4, só o carro: 0 a 42%,
                     sem o áudio e sem a legenda da agência; capa de placa da Star) com a faixa da campanha
              16h10 FEED reel informativo "De quantos em quantos km troca o óleo do câmbio?" (reel_km_troca_1222.py)
              19h00 campanha "Faltam 2 dias" (visor da máquina, brutos/visor_oleo_velho_novo.mp4 3,0 s)
  30/12 (qua) 11h50 "Já passou aqui · Mercedes-Benz" (quadro 9,4 s do editado mercedes_cambio.mp4, 0 a 40%) com a faixa da campanha
              19h00 campanha "Amanhã é o último dia" (régua do reservatório, visor_oleo_velho_novo.mp4 12 s)
  31/12 (qui) 11h50 campanha "ÚLTIMO DIA" (maleta de adaptadores, kit_adaptadores_1.mp4 1,0 s)
              19h00 "Feliz 2027" com a equipe (brutos/equipe_fachada_ATENCAO_fixo.mp4 6,0 s, só de 40% para baixo: sem a faixa com o fixo)
"""
import sys, os
sys.path.insert(0, "/home/claude/staroleo-instagram/_codigo")
R = "/home/claude/staroleo-instagram/"
src = open(R + "_codigo/referencia/lote_2026_12_18.py").read()
src = src[:src.index("# 25/12 19h00")].replace("lote-2026-12-18", "lote-2026-12-22").replace("w1812", "w1222")
exec(compile(src, "l18", "exec"))
AG = R + "_acervo/agencias/"
BMW = AG + "editados/bmw_cambio_ATENCAO_melhor_preco.mp4"; MER = AG + "editados/mercedes_cambio.mp4"
VIS = AG + "brutos/visor_oleo_velho_novo.mp4"; KIT = AG + "brutos/kit_adaptadores_1.mp4"; EQ = AG + "brutos/equipe_fachada_ATENCAO_fixo.mp4"

def campanha(p, nome, titulo, out, cor=GOLD, tam=120):
    c = base(p, nome); d = ImageDraw.Draw(c)
    pill(d, SW / 2, 260, "CAMPANHA DE DEZEMBRO", bc(52), GRAF, GOLD, padx=34, pady=14, center=True)
    ctext(d, SW, 1110 + (120 - tam) // 2, titulo, bc(tam), cor)
    ctext(d, SW, 1245, "TROCOU O ÓLEO DO CÂMBIO,", bc(76), WHITE)
    ctext(d, SW, 1330, "GANHA A HIGIENIZAÇÃO DO AR", bc(76), WHITE)
    pill(d, SW / 2, 1445, "100% GRÁTIS · ATÉ 31/12", bc(50), WHITE, RED, padx=30, pady=12, center=True)
    ctext(d, SW, 1545, "Em até 10x sem juros · agenda no WhatsApp", mr(34), WHITE)
    c.save(out, quality=93); return out

# 29/12 11h50 BMW X1
p = topo(corta(quadro(BMW, 1.0, "bmw.jpg"), 0.0, 0.33, "bmw_c.jpg"), "bmw_t.jpg")
story_carro(p, "BMW X1", o("story_2912_1150_bmw_x1.jpg"), fy=0.0, rodape=None)
faixa_campanha(o("story_2912_1150_bmw_x1.jpg"))
# 29/12 19h00 faltam 2 dias
p = corta(quadro(VIS, 3.0, "vis.jpg"), 0.05, 0.55, "vis_c.jpg")
faltam(p, "vis_t.jpg", 2, o("story_2912_1900_faltam2.jpg"))
# 30/12 11h50 Mercedes-Benz
p = topo(corta(quadro(MER, 9.4, "mer.jpg"), 0.0, 0.31, "mer_c.jpg"), "mer_t.jpg")
story_carro(p, "MERCEDES-BENZ", o("story_3012_1150_mercedes.jpg"), fy=0.0, rodape=None)
faixa_campanha(o("story_3012_1150_mercedes.jpg"))
# 30/12 19h00 amanhã é o último dia
p = corta(quadro(VIS, 12.0, "reg.jpg"), 0.10, 0.60, "reg_c.jpg")
campanha(p, "reg_t.jpg", "AMANHÃ É O ÚLTIMO DIA", o("story_3012_1900_amanha_ultimo.jpg"), tam=100)
# 31/12 11h50 último dia
p = corta(quadro(KIT, 1.0, "kit.jpg"), 0.15, 0.62, "kit_c.jpg")
campanha(p, "kit_t.jpg", "HOJE É O ÚLTIMO DIA", o("story_3112_1150_ultimo_dia.jpg"), tam=108)
# 31/12 19h00 Feliz 2027
p = corta(quadro(EQ, 6.0, "eq.jpg"), 0.40, 1.0, "eq_c.jpg")
_im = Image.open(p); _w, _h = _im.size; _im.crop((int(_w * 0.10), 0, _w, _h)).save(p, quality=97)
c = grad(Image.open(topo(p, "eq_t.jpg", dy=250)), top=520, top_a=200, bot=760, bot_a=245); d = ImageDraw.Draw(c)
pill(d, SW / 2, 260, "EQUIPE STAR", bc(52), GRAF, GOLD, padx=34, pady=14, center=True)
ctext(d, SW, 1235, "FELIZ 2027!", bc(150), GOLD)
ctext(d, SW, 1400, "Obrigado por confiar o seu carro à Star.", mr(40), WHITE)
ctext(d, SW, 1455, "Fernando e toda a equipe Star", mr(36), WHITE)
c.save(o("story_3112_1900_feliz_2027.jpg"), quality=93)
folha_previa([o(x) for x in ["story_2912_1150_bmw_x1.jpg", "story_2912_1900_faltam2.jpg", "story_3012_1150_mercedes.jpg",
              "story_3012_1900_amanha_ultimo.jpg", "story_3112_1150_ultimo_dia.jpg", "story_3112_1900_feliz_2027.jpg"]],
             "/home/claude/w1222/previa.jpg", larg=540)
print("ok")
