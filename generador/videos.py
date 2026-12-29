import sys
from engine import *

EB = "APRENDÉ CON CALA"


def endcard_organic():
    return Scene(3.4, PAPEL, [
        wordmark(W / 2, 960, 230, 0.1),
        Text(W / 2, 1075, [("Tu plata, con calma.", F(SANS, 54), MUTED)], 0.55, anchor="m"),
        Text(W / 2, 1250, [("SEGUINOS PARA MÁS", F(SANS_B, 30), ARCILLA)], 1.1, anchor="m", track=4),
    ], head=False, fade_out=False)


def item(y, text, t0, font=None, kind="dot", color=TINTA):
    font = font or F(SANS, 52)
    mx = X + 4 if kind == "dot" else X
    tx = X + 46 if kind == "dot" else X + 80
    return [Marker(mx, y, kind, t0), T(tx, y, text, font, color, t0)]


# ---------------- 1. Gastos hormiga ----------------
def v1():
    S1 = F(SERIF, 124)
    a = Scene(3.2, PAPEL,
              words(X, 820, [("¿A", TINTA), ("dónde", TINTA)], S1, -1.2)
              + words(X, 965, [("se", TINTA), ("va", TINTA), ("tu", TINTA)], S1, -1.2)
              + words(X, 1110, [("sueldo?", ARCILLA)], S1, -1.2), EB)
    S2 = F(SERIF, 96)
    b = Scene(7.0, PAPEL, [
        T(X, 560, "No suele irse", S2, TINTA, 0.1),
        T(X, 672, "en lo grande.", S2, TINTA, 0.3),
        *item(880, "Un café al paso", 1.5),
        *item(990, "El delivery del jueves", 2.3),
        *item(1100, "La suscripción que no usás", 3.1),
        *item(1210, "El “es poquito, ya fue”", 3.9),
    ], EB)
    c = Scene(4.4, TINTA, [
        T(X, 860, "Gastos", F(SERIF_B, 176), PAPEL, 0.1),
        Text(X, 1045, [("hormiga", F(SERIF_B, 176), PAPEL), (".", F(SERIF_B, 176), ARCILLA)], 0.3),
        T(X, 1225, "Solos, no pesan.", F(SANS, 58), PMUTED, 1.2),
        T(X, 1305, "Juntos, sí.", F(SANS_B, 58), ARCILLA, 1.9),
    ], EB)
    S4 = F(SERIF, 100)
    d = Scene(6.4, PAPEL, [
        T(X, 620, "PROBÁ ESTO", F(SANS_B, 30), ARCILLA, 0.1, track=4),
        T(X, 780, "Durante 30 días,", S4, TINTA, 0.3),
        T(X, 895, "anotá todo.", S4, TINTA, 0.5),
        T(X, 1010, "Hasta lo más chico.", S4, ARCILLA, 1.3),
        T(X, 1190, "Lo que no se mide,", F(SANS, 52), MUTED, 2.6),
        T(X, 1260, "no se puede ordenar.", F(SANS, 52), MUTED, 2.8),
    ], EB)
    return [a, b, c, d, endcard_organic()]


# ---------------- 2. Pagate primero ----------------
def v2():
    S = F(SERIF, 132)
    a = Scene(5.2, PAPEL, [
        T(X, 640, "El error más común", F(SANS, 56), MUTED, 0.1),
        T(X, 715, "al ahorrar:", F(SANS, 56), MUTED, 0.25),
        T(X, 905, "Ahorrar", S, TINTA, 0.7),
        T(X, 1055, "lo que sobra.", S, TINTA, 0.95),
        Strike(X - 6, X + int(S.getlength("lo que sobra")) + 8, 1015, 2.3),
        T(X, 1215, "Spoiler: nunca sobra.", F(SANS_B, 54), ARCILLA, 3.0),
    ], EB)
    bw = XR - X
    b = Scene(6.6, PAPEL, [
        T(X, 520, "CÓMO LO HACE LA MAYORÍA", F(SANS_B, 30), MUTED, 0.1, track=4),
        T(X, 640, "Cobrás → gastás →", F(SANS, 50), TINTA, 0.3),
        T(X, 710, "ahorrás lo que queda.", F(SANS, 50), TINTA, 0.45),
        Bar(X, 790, bw, 130, [(.34, TINTA, .9, 1.5), (.22, TINTA2, 1.5, 1.9), (.18, TINTA3, 1.9, 2.25),
                              (.17, TINTA4, 2.25, 2.6), (.06, TINTA3, 2.6, 2.85), (.03, ARCILLA, 2.95, 3.1)], 0.7),
        T(X, 985, "gastos", F(SANS_B, 34), MUTED, 1.2),
        Text(XR, 985, [("ahorro ↑", F(SANS_B, 34), ARCILLA)], 3.1, anchor="r"),
        T(X, 1180, "¿Y lo que queda?", F(SERIF, 96), TINTA, 3.6),
        T(X, 1290, "Casi nunca queda nada.", F(SERIF, 72), ARCILLA, 4.3),
    ], EB)
    c = Scene(6.8, PAPEL, [
        T(X, 520, "PAGATE PRIMERO", F(SANS_B, 30), ARCILLA, 0.1, track=4),
        T(X, 640, "Cobrás → ahorrás →", F(SANS, 50), TINTA, 0.3),
        T(X, 710, "gastás lo que queda.", F(SANS, 50), TINTA, 0.45),
        Bar(X, 790, bw, 130, [(.12, ARCILLA, .9, 1.5), (.30, TINTA, 1.8, 2.2), (.22, TINTA2, 2.2, 2.5),
                              (.18, TINTA3, 2.5, 2.8), (.18, TINTA4, 2.8, 3.1)], 0.7),
        T(X, 985, "ahorro", F(SANS_B, 34), ARCILLA, 1.3),
        Text(XR, 985, [("gastos", F(SANS_B, 34), MUTED)], 2.6, anchor="r"),
        T(X, 1180, "Primero vos.", F(SERIF, 104), TINTA, 3.4),
        T(X, 1300, "Después, el resto.", F(SERIF, 104), ARCILLA, 4.0),
    ], EB)
    N, B = F(SERIF_B, 84), F(SANS, 50)
    def step(y, n, l1, l2, t0):
        return [T(X, y + 18, n, N, ARCILLA, t0), T(X + 100, y, l1, B, TINTA, t0 + .1), T(X + 100, y + 66, l2, B, TINTA, t0 + .2)]
    d = Scene(8.0, PAPEL, [
        T(X, 560, "Cómo arrancar", F(SERIF, 104), TINTA, 0.1),
        *step(760, "1", "El día que cobrás,", "separá tu ahorro.", 0.9),
        *step(940, "2", "Mandalo a una cuenta", "que no mires seguido.", 2.3),
        *step(1120, "3", "Empezá chico:", "aunque sea un 5%.", 3.7),
    ], EB)
    return [a, b, c, d, endcard_organic()]


# ---------------- 3. Anuncio ----------------
# Todo el texto dentro de la zona segura de anuncios Reels (y 270-1248, x 65-1015)
def v3():
    S = F(SERIF, 124)
    a = Scene(3.9, PAPEL, [
        T(X, 540, "Cobrás.", S, TINTA, -0.6),          # visible desde el primer cuadro
        T(X, 685, "Pagás.", S, TINTA, 0.35),
        T(X, 830, "Gastás.", S, TINTA, 0.85),
        T(X, 960, "Y a fin de mes…", F(SANS, 54), MUTED, 1.45),
        T(X, 1095, "¿en qué se fue?", F(SERIF, 108), ARCILLA, 1.95),
    ], head=False)
    b = Scene(4.9, TINTA, [
        T(X, 500, "A veces", S, PAPEL, 0.05),
        T(X, 640, "no alcanza.", S, PAPEL, 0.2),
        T(X, 830, "A veces", S, PAPEL, 1.15),
        T(X, 970, "falta orden.", S, PAPEL, 1.3),
        T(X, 1120, "En los dos casos, lo miramos sin culpa.", F(SANS, 48), PMUTED, 2.2),
    ], head=False)
    C = F(SANS, 50)
    c = Scene(5.2, PAPEL, [
        T(X, 470, "Te acompañamos", F(SERIF, 92), TINTA, 0.05),
        T(X, 575, "uno a uno:", F(SERIF, 92), ARCILLA, 0.2),
        *item(760, "Ordenamos ingresos y gastos", 0.9, C, "check"),
        *item(880, "Armamos un plan de ahorro", 1.6, C, "check"),
        *item(1000, "Medimos tu avance mes a mes", 2.3, C, "check"),
    ], head=False)
    d = Scene(5.4, PAPEL, [
        T(W / 2, 370, "ÍNDICE CALA", F(SANS_B, 30), ARCILLA, 0.05, anchor="m", track=5),
        Ring(W / 2, 615, 185, 28, 78, 0.3, dur=1.5, num_size=168, num_dy=52, lab_dy=104),
        T(W / 2, 960, "Tu salud financiera,", F(SERIF, 74), TINTA, 1.3, anchor="m"),
        T(W / 2, 1048, "de 0 a 100.", F(SERIF, 74), TINTA, 1.45, anchor="m"),
        T(W / 2, 1165, "¿Qué número te darías hoy?", F(SANS_B, 46), ARCILLA, 2.4, anchor="m"),
    ], head=False)
    e = Scene(3.6, TINTA, [
        T(X, 640, "Somos Camil y Lautaro,", F(SERIF, 82), PAPEL, 0.05),
        T(X, 740, "economistas.", F(SERIF, 82), PAPEL, 0.2),
        T(X, 900, "Te ayudamos a ordenar tu plata.", F(SANS, 48), PMUTED, 1.0),
    ], head=False)
    f = Scene(4.4, PAPEL, [
        wordmark(W / 2, 610, 200, 0.05),
        Text(W / 2, 705, [("Tu plata, con calma.", F(SANS, 50), MUTED)], 0.35, anchor="m"),
        Pill(W / 2, 875, [("Escribinos ", F(SANS, 48), PAPEL), ("CALMA", F(SANS_B, 48), ARCILLA_CL), (" por DM", F(SANS, 48), PAPEL)], 0.75),
        T(W / 2, 1020, "y te contamos cómo arrancar.", F(SANS, 44), MUTED, 1.25, anchor="m"),
    ], head=False, fade_out=False)
    return [a, b, c, d, e, f]


# ---------------- 4. Anuncio: fondo de emergencia ----------------
class Months:
    """6 bloques que se llenan: 1-3 tinta (mínimo), 4-6 arcilla (ideal)."""
    def __init__(self, y, h, t0, step=0.28):
        self.y, self.h, self.t0, self.step = y, h, t0, step

    def draw(self, c):
        gap, n = 16, 6
        bw = int((XR - X - gap * (n - 1)) / n)
        h = self.h
        mask = sprite(("blk", bw, h), (bw, h), lambda d, k: d.rounded_rectangle([0, 0, bw * k - 1, h * k - 1], 18 * k, fill=255), ss=3)
        base = ease((c.t - self.t0 + 0.4) / FADE) * c.out
        for i in range(n):
            x = X + i * (bw + gap)
            paste_color(c.img, TRACK, mask, (x, self.y), base)
            p = ease((c.t - self.t0 - i * self.step) / 0.3) * c.out
            paste_color(c.img, TINTA if i < 3 else ARCILLA, mask, (x, self.y), p)
            col = PAPEL
            if p > 0.01:
                c.d.text((x + bw / 2, self.y + h / 2), str(i + 1), font=F(SERIF, 64),
                         fill=lerp(TINTA if i < 3 else ARCILLA, col, p), anchor="mm")
        lab = F(SANS_B, 32)
        a1 = ease((c.t - self.t0 - 0.9) / FADE) * c.out
        a2 = ease((c.t - self.t0 - 1.75) / FADE) * c.out
        mid1 = X + 1.5 * bw + gap
        mid2 = X + 4.5 * bw + 4 * gap
        if a1 > 0: c.d.text((mid1, self.y + h + 58), "mínimo", font=lab, fill=lerp(c.bg, TINTA, a1), anchor="ms")
        if a2 > 0: c.d.text((mid2, self.y + h + 58), "ideal", font=lab, fill=lerp(c.bg, ARCILLA, a2), anchor="ms")


def v4():
    a = Scene(3.6, PAPEL, [
        T(X, 470, "Si mañana", F(SERIF, 104), TINTA, -0.6),
        T(X, 590, "dejás de cobrar,", F(SERIF, 104), TINTA, -0.6),
        T(X, 800, "¿cuántos meses", F(SERIF, 118), ARCILLA, 0.7),
        T(X, 935, "aguantás?", F(SERIF, 118), ARCILLA, 0.95),
    ], head=False)
    b = Scene(5.4, PAPEL, [
        T(X, 440, "Lo recomendable:", F(SANS, 52), MUTED, 0.05),
        T(X, 590, "3 a 6 meses", F(SERIF_B, 132), TINTA, 0.25),
        T(X, 690, "de gastos guardados", F(SERIF, 72), TINTA, 0.5),
        T(X, 775, "para imprevistos.", F(SERIF, 72), TINTA, 0.65),
        Months(860, 150, 1.4),
    ], head=False)
    c = Scene(4.0, TINTA, [
        T(X, 520, "FONDO DE TRANQUILIDAD", F(SANS_B, 30), ARCILLA, 0.05, track=4),
        T(X, 680, "No es un lujo.", F(SERIF, 104), PAPEL, 0.2),
        T(X, 830, "Es lo que te deja", F(SERIF, 104), PAPEL, 1.1),
        T(X, 955, "dormir tranquilo.", F(SERIF, 104), ARCILLA, 1.3),
    ], head=False)
    C = F(SANS, 48)
    d = Scene(5.4, PAPEL, [
        T(X, 470, "Lo armamos con vos,", F(SERIF, 88), TINTA, 0.05),
        T(X, 575, "paso a paso:", F(SERIF, 88), ARCILLA, 0.2),
        *item(760, "Calculamos cuánto necesitás", 0.9, C, "check"),
        *item(880, "Definimos cuánto separar por mes", 1.6, C, "check"),
        *item(1000, "Lo seguimos hasta completarlo", 2.3, C, "check"),
    ], head=False)
    e = Scene(4.6, PAPEL, [
        wordmark(W / 2, 590, 200, 0.05),
        Text(W / 2, 685, [("Tu plata, con calma.", F(SANS, 50), MUTED)], 0.35, anchor="m"),
        Pill(W / 2, 850, [("Escribinos ", F(SANS, 48), PAPEL), ("CALMA", F(SANS_B, 48), ARCILLA_CL), (" por DM", F(SANS, 48), PAPEL)], 0.75),
        T(W / 2, 1000, "Camil y Lautaro", F(SANS, 40), MUTED, 1.25, anchor="m"),
    ], head=False, fade_out=False)
    return [a, b, c, d, e]


# ---------------- 5. Caso ejemplo: planilla + Índice CALA ----------------
CARD = HUESO

def money(n):
    return "$" + f"{n:,}".replace(",", ".")


class Sheet:
    """Planilla de gastos que se completa fila por fila."""
    def __init__(self, y, rows, t0, step=0.55, rh=72, heads=("CATEGORÍA", "MONTO")):
        self.heads = heads
        self.y, self.rows, self.t0, self.step, self.rh = y, rows, t0, step, rh

    def draw(self, c):
        a = ease((c.t - self.t0) / FADE) * c.out
        if a <= .001:
            return
        rh, hh = self.rh, 70
        h = hh + rh * len(self.rows) + 24
        w = XR - X
        mask = sprite(("card", w, h), (w, h), lambda d, k: d.rounded_rectangle([0, 0, w * k - 1, h * k - 1], 28 * k, fill=255), ss=3)
        paste_color(c.img, CARD, mask, (X, self.y), a)
        bgc = lerp(c.bg, CARD, a)
        d, lx, rx = c.d, X + 40, XR - 40
        hf = F(SANS_B, 24)
        for txt, xx, anc in ((self.heads[0], lx, "ls"), (self.heads[1], rx, "rs")):
            d.text((xx, self.y + 52), txt, font=hf, fill=lerp(bgc, MUTED, a), anchor=anc)
        d.line([(lx, self.y + hh), (rx, self.y + hh)], fill=lerp(bgc, TRACK, a), width=2)
        for i, (label, amount, kind) in enumerate(self.rows):
            ts = self.t0 + 0.5 + i * self.step
            ry = self.y + hh + i * rh
            pa = ease((c.t - ts) / 0.3) * c.out
            if kind == "total":
                d.line([(lx, ry + 6), (rx, ry + 6)], fill=lerp(bgc, TINTA, pa * .6), width=3)
            # fila activa: resaltado tipo celda seleccionada
            active = clamp((c.t - ts) / 0.08) * (1 - clamp((c.t - ts - self.step) / 0.2))
            if active > 0 and kind != "total":
                d.rectangle([lx - 16, ry + 8, rx + 16, ry + rh - 4], fill=lerp(bgc, ARCILLA_CL, active * c.out))
            under = bgc
            if pa <= .001:
                continue
            col = TINTA
            lf = F(SANS_B if kind != "row" else SANS, 40)
            d.text((lx, ry + rh / 2 + 4), label, font=lf, fill=lerp(under, col, pa), anchor="lm")
            s = amount if isinstance(amount, str) else money(amount)
            nchar = int(round(len(s) * clamp((c.t - ts - 0.1) / 0.35)))
            if nchar:
                d.text((rx, ry + rh / 2 + 4), s[:nchar], font=F(SANS_B, 40), fill=lerp(under, col, pa), anchor="rm")
            if kind == "row" and i < len(self.rows) - 1 and self.rows[i + 1][2] == "row":
                d.line([(lx, ry + rh), (rx, ry + rh)], fill=lerp(bgc, TRACK, pa), width=1)


class Pillar:
    def __init__(self, y, label, value, t0):
        self.y, self.label, self.value, self.t0 = y, label, value, t0

    def draw(self, c):
        p = ease((c.t - self.t0) / FADE)
        a = p * c.out
        if a <= .001:
            return
        c.d.text((X, self.y), self.label, font=F(SANS, 40), fill=lerp(c.bg, TINTA, a), anchor="ls")
        q = ease_io((c.t - self.t0 - 0.2) / 0.9)
        c.d.text((XR, self.y), str(int(round(self.value * q))), font=F(SANS_B, 40), fill=lerp(c.bg, ARCILLA, a), anchor="rs")
        bw, bh, by = XR - X, 22, self.y + 26
        tr = sprite(("ptr", bw, bh), (bw, bh), lambda d, k: d.rounded_rectangle([0, 0, bw * k - 1, bh * k - 1], bh * k // 2, fill=255), ss=3)
        paste_color(c.img, TRACK, tr, (X, by), a)
        fw = int(bw * self.value / 100 * q)
        if fw > bh:
            fm = sprite(("pf", fw, bh), (fw, bh), lambda d, k: d.rounded_rectangle([0, 0, fw * k - 1, bh * k - 1], bh * k // 2, fill=255), ss=2)
            paste_color(c.img, TINTA, fm, (X, by), a)


class Counter:
    def __init__(self, x, y, value, t0, dur, font, color, anchor="ls", suffix=""):
        self.x, self.y, self.value, self.t0, self.dur, self.font, self.color, self.anchor = x, y, value, t0, dur, font, color, anchor
        self.suffix = suffix

    def draw(self, c):
        a = ease((c.t - self.t0 + 0.3) / FADE) * c.out
        if a <= .001:
            return
        n = int(round(self.value * ease_io((c.t - self.t0) / self.dur)))
        c.d.text((self.x, self.y), str(n) + self.suffix, font=self.font, fill=lerp(c.bg, self.color, a), anchor=self.anchor)


class GoalCard:
    def __init__(self, y, title, t0, fill_t0, fill_dur=1.8, h=250):
        self.y, self.title, self.t0, self.ft, self.fd, self.h = y, title, t0, fill_t0, fill_dur, h

    def draw(self, c):
        p = ease((c.t - self.t0) / FADE)
        a = p * c.out
        if a <= .001:
            return
        w, h = XR - X, self.h
        y = int(self.y + (1 - p) * 24)
        mask = sprite(("gcard", w, h), (w, h), lambda d, k: d.rounded_rectangle([0, 0, w * k - 1, h * k - 1], 28 * k, fill=255), ss=3)
        paste_color(c.img, CARD, mask, (X, y), a)
        bg = lerp(c.bg, CARD, a)
        lx, rx = X + 44, XR - 44
        c.d.text((lx, y + 62), "OBJETIVO DE SOFI", font=F(SANS_B, 24), fill=lerp(bg, MUTED, a), anchor="ls")
        c.d.text((lx, y + 140), self.title, font=F(SERIF, 66), fill=lerp(bg, TINTA, a), anchor="ls")
        q = ease_io((c.t - self.ft) / self.fd)
        done = ease((c.t - self.ft - self.fd) / 0.4) * c.out
        pct = f"{int(round(100 * q))}%"
        if done > 0.01:
            c.d.text((rx, y + 140), "¡Lo logró!", font=F(SANS_B, 40), fill=lerp(bg, ARCILLA, done), anchor="rs")
        else:
            c.d.text((rx, y + 140), pct, font=F(SANS_B, 40), fill=lerp(bg, ARCILLA, a), anchor="rs")
        bw, bh, by = rx - lx, 26, y + 180
        tr = sprite(("gtr", bw, bh), (bw, bh), lambda d, k: d.rounded_rectangle([0, 0, bw * k - 1, bh * k - 1], bh * k // 2, fill=255), ss=3)
        paste_color(c.img, TRACK, tr, (lx, by), a)
        fw = int(bw * q)
        if fw > bh:
            fm = sprite(("gf", fw, bh), (fw, bh), lambda d, k: d.rounded_rectangle([0, 0, fw * k - 1, bh * k - 1], bh * k // 2, fill=255), ss=2)
            paste_color(c.img, ARCILLA, fm, (lx, by), a)


class Cycler:
    """Palabras que rotan en el mismo lugar; la última queda."""
    def __init__(self, x, y, items, font, color, t0, period=0.75):
        self.x, self.y, self.items, self.font, self.color, self.t0, self.per = x, y, items, font, color, t0, period

    def draw(self, c):
        rel = c.t - self.t0
        if rel < 0:
            return
        i = min(int(rel / self.per), len(self.items) - 1)
        lt = rel - i * self.per
        pin = ease(lt / 0.25)
        pout = 1.0 if i == len(self.items) - 1 else 1 - ease((lt - (self.per - 0.18)) / 0.18)
        a = pin * pout * c.out
        if a <= .001:
            return
        dy = (1 - pin) * 30 - (1 - pout) * 30
        c.d.text((self.x, self.y + dy), self.items[i], font=self.font, fill=lerp(c.bg, self.color, a), anchor="ls")


def v5():
    a = Scene(3.8, PAPEL, [
        T(X, 400, "CASO EJEMPLO", F(SANS_B, 30), ARCILLA, -0.6, track=4),
        T(X, 560, "Sofi cobra", F(SERIF, 112), TINTA, -0.6),
        T(X, 690, "$1.800.000", F(SERIF_B, 112), TINTA, -0.6),
        T(X, 860, "y no sabe", F(SERIF, 112), ARCILLA, 0.8),
        T(X, 990, "en qué se le va.", F(SERIF, 112), ARCILLA, 1.05),
    ], head=False)
    rows = [("Alquiler", 540000, "row"), ("Súper", 330000, "row"), ("Servicios", 120000, "row"),
            ("Transporte", 90000, "row"), ("Salidas y eventos", 280000, "row"), ("Suscripciones", 45000, "row"),
            ("Varios", 130000, "row"), ("Total gastos", 1535000, "total"), ("Debería quedarle", 265000, "save")]
    b = Scene(7.0, PAPEL, [
        T(X, 345, "PASO 1", F(SANS_B, 28), ARCILLA, 0.05, track=4),
        T(X, 420, "Anotamos todo.", F(SERIF, 72), TINTA, 0.1),
        Sheet(460, rows, 0.3, step=0.47),
    ], head=False)
    c = Scene(4.8, PAPEL, [
        T(X, 345, "PASO 2 · ÍNDICE CALA HOY", F(SANS_B, 28), ARCILLA, 0.05, track=4),
        Counter(X, 545, 50, 0.3, 1.3, F(SERIF, 190), TINTA),
        T(X + 235, 545, "/ 100", F(SANS, 48), MUTED, 0.5),
        Pillar(680, "Capacidad de ahorro", 58, 0.7),
        Pillar(815, "Control de gastos", 41, 1.0),
        Pillar(950, "Patrimonio", 36, 1.3),
        Pillar(1085, "Progreso hacia el objetivo", 65, 1.6),
    ], head=False)
    d = Scene(4.8, TINTA, [
        T(X, 380, "PASO 3 · EL PLAN", F(SANS_B, 28), ARCILLA, 0.05, track=4),
        T(X, 540, "Ajustamos,", F(SERIF, 104), PAPEL, 0.15),
        T(X, 665, "no prohibimos.", F(SERIF, 104), ARCILLA, 0.45),
        T(X, 780, "Sofi sigue saliendo,", F(SANS, 46), PMUTED, 1.2),
        T(X, 845, "pero con un tope por mes.", F(SANS, 46), PMUTED, 1.35),
        T(X, 1000, "+$140.000 por mes", F(SERIF_B, 84), PAPEL, 2.2),
        T(X, 1075, "para su objetivo.", F(SANS, 46), PMUTED, 2.5),
    ], head=False)
    e = Scene(6.6, PAPEL, [
        T(W / 2, 345, "6 MESES DESPUÉS", F(SANS_B, 28), ARCILLA, 0.05, anchor="m", track=4),
        Ring(W / 2, 590, 170, 26, 74, 0.6, dur=1.8, num_size=150, num_dy=46, lab_dy=96, start=50, label="Índice CALA"),
        GoalCard(830, "Irse de vacaciones", 1.9, 2.5, 1.9),
        T(W / 2, 1180, "Caso ficticio", F(SANS, 26), MUTED, 1.9, anchor="m"),
    ], head=False)
    f = Scene(5.0, TINTA, [
        T(X, 520, "¿Y el tuyo?", F(SERIF, 120), PAPEL, 0.05),
        Cycler(X, 700, ["Tu primer auto", "Esas vacaciones", "Mudarte", "Tu hipotecario", "Lo que quieras"], F(SERIF, 88), PAPEL, 0.6, 0.62),
        T(X, 880, "Lo armamos con vos,", F(SANS, 50), PMUTED, 1.4),
        T(X, 950, "paso a paso.", F(SANS, 50), PMUTED, 1.55),
    ], head=False)
    g = Scene(4.2, PAPEL, [
        wordmark(W / 2, 600, 190, 0.05),
        Text(W / 2, 695, [("Tu plata, con calma.", F(SANS, 48), MUTED)], 0.3, anchor="m"),
        Pill(W / 2, 860, [("Escribinos ", F(SANS, 48), PAPEL), ("CALMA", F(SANS_B, 48), ARCILLA_CL), (" por DM", F(SANS, 48), PAPEL)], 0.65),
        T(W / 2, 1005, "Camil y Lautaro", F(SANS, 40), MUTED, 1.0, anchor="m"),
        T(W / 2, 1180, "Caso ficticio con fines ilustrativos.", F(SANS, 28), MUTED, 1.0, anchor="m"),
    ], head=False, fade_out=False)
    return [a, b, c, d, e, f, g]


# ---------------- 6. Aguinaldo ----------------
CLAY_L = ARCILLA_CL

def v6():
    a = Scene(3.8, PAPEL, [
        T(X, 400, "DICIEMBRE", F(SANS_B, 30), ARCILLA, -0.6, track=4),
        T(X, 560, "Se viene", F(SERIF, 120), TINTA, -0.6),
        T(X, 695, "el aguinaldo.", F(SERIF, 120), TINTA, -0.6),
        T(X, 880, "¿Ya sabés qué", F(SERIF, 96), ARCILLA, 0.8),
        T(X, 995, "vas a hacer con él?", F(SERIF, 96), ARCILLA, 1.0),
    ], head=False)
    b = Scene(4.4, TINTA, [
        T(X, 600, "Si no tiene destino,", F(SERIF, 96), PAPEL, 0.05),
        T(X, 730, "se evapora.", F(SERIF, 120), ARCILLA, 0.6),
        T(X, 900, "Fiestas, regalos, vacaciones…", F(SANS, 48), PMUTED, 1.6),
        T(X, 970, "y en enero, como si nada.", F(SANS, 48), PMUTED, 2.2),
    ], head=False)
    bw = XR - X
    segs = [(.34, TINTA, .7, 1.3), (.33, ARCILLA, 1.3, 1.9), (.33, CLAY_L, 1.9, 2.5)]
    def seglab(i, txt, col, t0):
        cx = X + bw * (sum(s[0] for s in segs[:i]) + segs[i][0] / 2)
        return Text(cx, 720, [(txt, F(SANS_B, 32), col)], t0, anchor="m")
    def row(y, kind_col, text, t0):
        return [Marker(X, y, "sq", t0, color=kind_col), T(X + 58, y, text, F(SANS, 50), TINTA, t0)]
    c = Scene(8.0, PAPEL, [
        T(X, 360, "UNA FORMA SIMPLE", F(SANS_B, 28), ARCILLA, 0.05, track=4),
        T(X, 470, "Dividilo en tres.", F(SERIF, 88), TINTA, 0.1),
        Bar(X, 540, bw, 120, segs, 0.4),
        seglab(0, "1/3", TINTA, 1.2), seglab(1, "1/3", ARCILLA, 1.8), seglab(2, "1/3", ARCILLA, 2.4),
        *row(850, TINTA, "Cancelá deudas o cuotas", 3.0),
        *row(960, ARCILLA, "Sumalo a tu objetivo", 3.8),
        *row(1070, CLAY_L, "Disfrutalo sin culpa", 4.6),
        T(X, 1180, "¿Sin deudas? Más para tu objetivo.", F(SANS, 38), MUTED, 5.6),
    ], head=False)
    d = Scene(4.0, TINTA, [
        T(X, 640, "Disfrutar también", F(SERIF, 104), PAPEL, 0.05),
        T(X, 770, "es parte del plan.", F(SERIF, 104), ARCILLA, 0.5),
    ], head=False)
    e = Scene(4.4, PAPEL, [
        T(W / 2, 430, "¿Lo planificamos juntos?", F(SERIF, 72), TINTA, 0.05, anchor="m"),
        wordmark(W / 2, 640, 180, 0.35),
        Text(W / 2, 730, [("Tu plata, con calma.", F(SANS, 48), MUTED)], 0.55, anchor="m"),
        Pill(W / 2, 890, [("Escribinos ", F(SANS, 48), PAPEL), ("CALMA", F(SANS_B, 48), ARCILLA_CL), (" por DM", F(SANS, 48), PAPEL)], 0.9),
        T(W / 2, 1035, "Camil y Lautaro", F(SANS, 40), MUTED, 1.25, anchor="m"),
    ], head=False, fade_out=False)
    return [a, b, c, d, e]


# ---------------- 7. Buenas prácticas: 5 reglas ----------------
def v7():
    EBF = F(SANS_B, 28)
    BIG = F(SERIF_B, 220)
    def eb(txt, col=ARCILLA):
        return T(X, 360, txt, EBF, col, 0.05, track=4)
    a = Scene(3.4, PAPEL, [
        T(X, 400, "EDUCACIÓN FINANCIERA", F(SANS_B, 30), ARCILLA, -0.6, track=4),
        T(X, 570, "5 reglas de plata", F(SERIF, 112), TINTA, -0.6),
        T(X, 700, "que nadie", F(SERIF, 112), ARCILLA, 0.5),
        T(X, 830, "te enseñó.", F(SERIF, 112), ARCILLA, 0.7),
        T(X, 1000, "Guardalo para tenerlo a mano.", F(SANS, 44), MUTED, 1.5),
    ], head=False)
    bw = XR - X
    r1 = Scene(4.8, PAPEL, [
        eb("REGLA 1 · ALQUILER"),
        Counter(X, 590, 30, 0.2, 0.9, BIG, ARCILLA, suffix="%"),
        T(X, 680, "de tu ingreso, como máximo.", F(SERIF, 64), TINTA, 0.5),
        Bar(X, 740, bw, 100, [(.30, ARCILLA, 1.0, 1.6)], 0.8),
        T(X, 900, "alquiler", F(SANS_B, 32), ARCILLA, 1.5),
        Text(XR, 900, [("todo lo demás", F(SANS_B, 32), MUTED)], 1.7, anchor="r"),
        T(X, 1040, "Si se pasa, todo lo demás", F(SANS, 46), MUTED, 2.3),
        T(X, 1105, "se aprieta.", F(SANS, 46), MUTED, 2.45),
    ], head=False)
    r2 = Scene(4.4, TINTA, [
        eb("REGLA 2 · AHORRO"),
        Counter(X, 590, 10, 0.2, 0.7, BIG, ARCILLA, suffix="%"),
        T(X, 720, "apenas cobrás,", F(SERIF, 84), PAPEL, 0.5),
        T(X, 820, "no lo que sobra.", F(SERIF, 84), PAPEL, 0.7),
        T(X, 990, "¿No llegás? Empezá con 5%.", F(SANS, 46), PMUTED, 1.7),
    ], head=False)
    r3 = Scene(4.8, PAPEL, [
        eb("REGLA 3 · FONDO DE TRANQUILIDAD"),
        T(X, 520, "3 a 6 meses", F(SERIF_B, 130), TINTA, 0.15),
        T(X, 610, "de gastos, guardados aparte.", F(SERIF, 64), TINTA, 0.4),
        Months(690, 140, 0.9, step=0.22),
        T(X, 1030, "Para que un imprevisto", F(SANS, 46), MUTED, 2.6),
        T(X, 1095, "no se vuelva deuda.", F(SANS, 46), MUTED, 2.75),
    ], head=False)
    r4 = Scene(4.8, PAPEL, [
        eb("REGLA 4 · GASTOS HORMIGA"),
        T(X, 520, "Revisalos", F(SERIF, 112), TINTA, 0.15),
        T(X, 645, "todos los meses.", F(SERIF, 112), ARCILLA, 0.35),
        *item(800, "Suscripciones que no usás", 1.1),
        *item(900, "Lo que comprás al paso", 1.5),
        *item(1000, "Envíos y comisiones", 1.9),
        T(X, 1140, "Solos no pesan. Juntos, sí.", F(SANS_B, 46), ARCILLA, 2.7),
    ], head=False)
    r5 = Scene(4.6, TINTA, [
        eb("REGLA 5 · TARJETA"),
        T(X, 560, "Pagá el total,", F(SERIF, 112), PAPEL, 0.15),
        T(X, 690, "nunca el mínimo.", F(SERIF, 112), ARCILLA, 0.5),
        T(X, 860, "Con el mínimo, el resto", F(SANS, 46), PMUTED, 1.4),
        T(X, 925, "se financia a una de las", F(SANS, 46), PMUTED, 1.55),
        T(X, 990, "tasas más caras.", F(SANS_B, 46), PAPEL, 1.7),
    ], head=False)
    e = Scene(4.6, PAPEL, [
        T(W / 2, 430, "¿Cuántas cumplís?", F(SERIF, 76), TINTA, 0.05, anchor="m"),
        wordmark(W / 2, 640, 180, 0.35),
        Text(W / 2, 730, [("Tu plata, con calma.", F(SANS, 48), MUTED)], 0.55, anchor="m"),
        Pill(W / 2, 890, [("Escribinos ", F(SANS, 48), PAPEL), ("CALMA", F(SANS_B, 48), ARCILLA_CL), (" por DM", F(SANS, 48), PAPEL)], 0.9),
        T(W / 2, 1035, "Camil y Lautaro", F(SANS, 40), MUTED, 1.25, anchor="m"),
    ], head=False, fade_out=False)
    return [a, r1, r2, r3, r4, r5, e]


# ---------------- 8. Ideas de libros de finanzas personales ----------------
class BookCard:
    def __init__(self, y, title_lines, author, t0, card, fg, muted):
        self.y, self.lines, self.author, self.t0 = y, title_lines, author, t0
        self.card, self.fg, self.muted = card, fg, muted

    def draw(self, c):
        p = ease((c.t - self.t0) / FADE)
        a = p * c.out
        if a <= .001:
            return
        w = XR - X
        h = 44 + len(self.lines) * 64 + 62
        y = int(self.y + (1 - p) * 24)
        mask = sprite(("book", w, h), (w, h), lambda d, k: d.rounded_rectangle([0, 0, w * k - 1, h * k - 1], 22 * k, fill=255), ss=3)
        paste_color(c.img, self.card, mask, (X, y), a)
        c.d.rectangle([X + 28, y + 30, X + 36, y + h - 30], fill=lerp(c.bg, ARCILLA, a))
        under = lerp(c.bg, self.card, a)
        tx = X + 66
        for i, ln in enumerate(self.lines):
            c.d.text((tx, y + 92 + i * 64), ln, font=F(SERIF, 54), fill=lerp(under, self.fg, a), anchor="ls")
            if tx + F(SERIF, 54).getlength(ln) > XR - 20:
                WARN.append("book overflow " + ln)
        c.d.text((tx, y + 92 + (len(self.lines) - 1) * 64 + 58), self.author, font=F(SANS, 32), fill=lerp(under, self.muted, a), anchor="ls")


def v8():
    books = [
        (["El hombre más rico", "de Babilonia"], "George S. Clason",
         ["Guardá al menos", "1 de cada 10 pesos."], ["Antes de gastar en", "cualquier otra cosa."]),
        (["Padre Rico, Padre Pobre"], "Robert Kiyosaki",
         ["Un activo te pone plata", "en el bolsillo."], ["Un pasivo te la saca.", "Antes de comprar, fijate cuál es."]),
        (["La bolsa o la vida"], "Vicki Robin y Joe Dominguez",
         ["Cada gasto cuesta", "horas de tu vida."], ["¿Cuántas horas trabajaste", "para pagar eso?"]),
        (["El millonario de la", "puerta de al lado"], "Thomas J. Stanley y William D. Danko",
         ["Ganar mucho no es", "lo mismo que tener."], ["Muchos que tienen patrimonio", "viven por debajo de sus posibilidades."]),
        (["La psicología del dinero"], "Morgan Housel",
         ["La riqueza es", "lo que no ves."], ["Es la plata que", "elegiste no gastar."]),
    ]
    scenes = [Scene(3.4, PAPEL, [
        T(X, 400, "BIBLIOTECA CALA", F(SANS_B, 30), ARCILLA, -0.6, track=4),
        T(X, 570, "5 libros de plata,", F(SERIF, 112), TINTA, -0.6),
        T(X, 700, "una idea", F(SERIF, 112), ARCILLA, 0.5),
        T(X, 830, "de cada uno.", F(SERIF, 112), ARCILLA, 0.7),
        T(X, 1000, "Guardalo para leerlos después.", F(SANS, 44), MUTED, 1.5),
    ], head=False)]
    for i, (title, author, idea, expl) in enumerate(books):
        dark = i % 2 == 1
        bg = TINTA if dark else PAPEL
        fg = PAPEL if dark else TINTA
        mu = PMUTED if dark else MUTED
        card = TINTA2 if dark else HUESO
        scenes.append(Scene(5.4, bg, [
            T(X, 345, f"LIBRO {i + 1}/5", F(SANS_B, 28), ARCILLA, 0.05, track=4),
            BookCard(380, title, author, 0.15, card, fg, mu),
            T(X, 790, idea[0], F(SERIF, 84), fg, 1.0),
            T(X, 890, idea[1], F(SERIF, 84), ARCILLA, 1.2),
            T(X, 1040, expl[0], F(SANS, 44), mu, 2.2),
            T(X, 1102, expl[1], F(SANS, 44), mu, 2.35),
        ], head=False))
    scenes.append(Scene(4.6, PAPEL, [
        T(W / 2, 430, "¿Cuál ya leíste?", F(SERIF, 76), TINTA, 0.05, anchor="m"),
        wordmark(W / 2, 640, 180, 0.35),
        Text(W / 2, 730, [("Tu plata, con calma.", F(SANS, 48), MUTED)], 0.55, anchor="m"),
        Pill(W / 2, 890, [("Escribinos ", F(SANS, 48), PAPEL), ("CALMA", F(SANS_B, 48), ARCILLA_CL), (" por DM", F(SANS, 48), PAPEL)], 0.9),
        T(W / 2, 1035, "Camil y Lautaro", F(SANS, 40), MUTED, 1.25, anchor="m"),
    ], head=False, fade_out=False))
    return scenes


# ---------------- 9. Servicios y planes ----------------
def v9():
    def plan(n, bg, name, price, intro, bullets, badge=False, foot=None, dur=5.8):
        dark = bg == TINTA
        fg, mu = (PAPEL, PMUTED) if dark else (TINTA, MUTED)
        els = [
            T(X, 345, f"PLAN {n} DE 3", F(SANS_B, 28), ARCILLA, 0.05, track=4),
            T(X, 475, name, F(SERIF, 96), fg, 0.1),
            Text(X, 625, [(price, F(SERIF_B, 120), ARCILLA), ("  /mes", F(SANS, 44), mu)], 0.35),
            Strike(X, XR, 690, 0.7, dur=0.6, th=2, color=TINTA2 if dark else TRACK),
        ]
        if badge:
            els.append(Pill(XR - 128, 588, [("MÁS ELEGIDO", F(SANS_B, 28), PAPEL)], 0.5, pad_x=30, h=62, bg=ARCILLA))
        y = 775
        if intro:
            els.append(T(X, y, intro, F(SANS_B, 40), fg, 0.9))
            y += 95
        for i, b in enumerate(bullets):
            els += item(y + i * 97, b, 1.2 + i * 0.4, F(SANS, 42), "check", fg)
        if foot:
            els.append(T(X, y + len(bullets) * 97 + 15, foot, F(SANS, 38), mu, 1.4 + len(bullets) * 0.4))
        return Scene(dur, bg, els, head=False)

    a = Scene(3.6, PAPEL, [
        T(X, 560, "¿Cuánto cuesta", F(SERIF, 112), TINTA, -0.6),
        T(X, 690, "ordenar tu plata?", F(SERIF, 112), TINTA, -0.6),
        T(X, 870, "Desde US$ 25", F(SERIF_B, 104), ARCILLA, 0.8),
        T(X, 960, "por mes.", F(SANS, 52), MUTED, 1.1),
    ], head=False)
    b = Scene(4.8, TINTA, [
        T(X, 520, "CÓMO TRABAJAMOS", F(SANS_B, 28), ARCILLA, 0.05, track=4),
        T(X, 660, "Coaching primero.", F(SERIF, 100), PAPEL, 0.15),
        T(X, 785, "Productos después.", F(SERIF, 100), ARCILLA, 0.6),
        T(X, 950, "Diagnóstico, plan y un asesor", F(SANS, 46), PMUTED, 1.5),
        T(X, 1015, "de cabecera que te acompaña.", F(SANS, 46), PMUTED, 1.65),
    ], head=False)
    c = plan(1, PAPEL, "Esencial", "US$ 25", None,
             ["Diagnóstico y plan personalizado", "Dashboard de seguimiento", "Informe de situación mensual",
              "Opciones de inversión: vos elegís"], dur=5.6)
    d = plan(2, PAPEL, "Acompañamiento", "US$ 50", "Todo lo de Esencial, más:",
             ["1 sesión 1 a 1 por mes", "Soporte por chat de 9 a 18 h", "La economía, explicada simple",
              "Comunidad y desafíos mensuales"], badge=True, dur=6.2)
    e = plan(3, TINTA, "Patrimonial", "US$ 100", "Todo lo de Acompañamiento, más:",
             ["2 sesiones por mes", "Monitoreo semanal de tu cartera", "Revisión mensual en profundidad"],
             foot="Para patrimonios desde US$ 50.000.", dur=5.8)
    f = Scene(5.0, PAPEL, [
        Text(W / 2, 430, [("La primera charla es ", F(SERIF, 70), TINTA), ("gratis", F(SERIF, 70), ARCILLA), (".", F(SERIF, 70), TINTA)], 0.05, anchor="m"),
        wordmark(W / 2, 640, 180, 0.35),
        Text(W / 2, 730, [("Tu plata, con calma.", F(SANS, 48), MUTED)], 0.55, anchor="m"),
        Pill(W / 2, 890, [("Escribinos ", F(SANS, 48), PAPEL), ("CALMA", F(SANS_B, 48), ARCILLA_CL), (" por DM", F(SANS, 48), PAPEL)], 0.9),
        T(W / 2, 1035, "Sin compromiso. Cancelás cuando quieras.", F(SANS, 38), MUTED, 1.3, anchor="m"),
    ], head=False, fade_out=False)
    return [a, b, c, d, e, f]


def cierre(pregunta, sub="Camil y Lautaro", dur=3.6):
    return Scene(dur, PAPEL, [
        T(W / 2, 430, pregunta, F(SERIF, 72), TINTA, 0.05, anchor="m"),
        wordmark(W / 2, 640, 180, 0.2),
        Text(W / 2, 730, [("Tu plata, con calma.", F(SANS, 48), MUTED)], 0.35, anchor="m"),
        Pill(W / 2, 890, [("Escribinos ", F(SANS, 48), PAPEL), ("CALMA", F(SANS_B, 48), ARCILLA_CL), (" por DM", F(SANS, 48), PAPEL)], 0.55),
        T(W / 2, 1035, sub, F(SANS, 38), MUTED, 0.8, anchor="m"),
    ], head=False, fade_out=False)


# ---------------- 10. Devolucion del 30% (enero 2027) ----------------
def v10():
    a = Scene(3.2, TINTA, [
        T(X, 470, "¿Pagaste algo", F(SERIF, 116), PAPEL, -0.6),
        T(X, 600, "en dólares con", F(SERIF, 116), PAPEL, -0.6),
        T(X, 730, "la tarjeta?", F(SERIF, 116), PAPEL, -0.6),
        T(X, 930, "Puede haber plata tuya", F(SANS_B, 54), PAPEL, 0.7),
        T(X, 1005, "para recuperar.", F(SANS_B, 54), PAPEL, 0.8),
    ], head=False)
    b = Scene(4.4, PAPEL, [
        T(X, 370, "EL RECARGO", F(SANS_B, 28), ARCILLA, 0.0, track=4),
        Counter(X, 610, 30, 0.1, 0.8, F(SERIF_B, 250), ARCILLA, suffix="%"),
        T(X, 750, "Te lo cobran de más en", F(SERIF, 76), TINTA, 0.5),
        T(X, 840, "cada consumo del exterior.", F(SERIF, 76), TINTA, 0.6),
        T(X, 1000, "Si lo pagaste en pesos, es un", F(SANS, 46), MUTED, 1.6),
        T(X, 1064, "adelanto de impuestos: se puede pedir.", F(SANS, 46), MUTED, 1.7),
    ], head=False)
    rows = [("Suscripciones", "US$ 50 / mes", "row"), ("Recargo del 30%", "US$ 15 / mes", "row"), ("En todo 2026", "US$ 180", "total")]
    c = Scene(4.4, PAPEL, [
        T(X, 370, "UN EJEMPLO", F(SANS_B, 28), ARCILLA, 0.0, track=4),
        T(X, 490, "Chiquito, pero suma.", F(SERIF, 88), TINTA, 0.05),
        Sheet(580, rows, 0.2, step=0.65, rh=110, heads=("CONCEPTO", "EQUIVALE A")),
        T(X, 1110, "La devolución es en pesos.", F(SANS, 42), MUTED, 2.6),
    ], head=False)
    d = Scene(5.6, TINTA, [
        T(X, 370, "SI NO PAGÁS GANANCIAS", F(SANS_B, 28), ARCILLA, 0.0, track=4),
        T(X, 500, "Desde el 1° de enero", F(SERIF, 88), PAPEL, 0.05),
        T(X, 600, "lo pedís en ARCA.", F(SERIF, 88), PAPEL, 0.15),
        *item(770, "Entrá con tu clave fiscal", 0.9, F(SANS, 46), "check", PAPEL),
        *item(880, "“Devolución de percepciones”", 1.6, F(SANS, 46), "check", PAPEL),
        *item(990, "Un pedido por cada mes", 2.3, F(SANS, 46), "check", PAPEL),
        T(X, 1130, "¿Te retienen Ganancias? Va por", F(SANS, 38), PMUTED, 3.1),
        T(X, 1184, "SiRADIG, hasta el 31 de marzo.", F(SANS, 38), PMUTED, 3.2),
    ], head=False)
    e = Scene(3.4, PAPEL, [
        T(X, 640, "Mandáselo a alguien", F(SERIF, 100), TINTA, 0.0),
        T(X, 755, "que viajó este año.", F(SERIF, 100), TINTA, 0.1),
        T(X, 920, "Y guardalo para enero.", F(SANS, 50), MUTED, 0.8),
    ], head=False)
    return [a, b, c, d, e, cierre("¿Ordenamos tu plata?", "Información general. Consultá tu caso.")]


# ---------------- 11. Cuantas horas cuesta ----------------
def v11():
    a = Scene(3.4, PAPEL, [
        T(X, 470, "Estas zapatillas", F(SERIF, 112), TINTA, -0.6),
        T(X, 600, "no cuestan", F(SERIF, 112), TINTA, -0.6),
        T(X, 790, "$180.000", F(SERIF_B, 170), TINTA, -0.6),
        Strike(X - 6, X + int(F(SERIF_B, 170).getlength("$180.000")) + 8, 735, 0.9),
    ], head=False)
    b = Scene(3.2, TINTA, [
        T(X, 560, "Cuestan", F(SERIF, 112), PAPEL, 0.0),
        T(X, 790, "3 días", F(SERIF_B, 230), PAPEL, 0.25),
        T(X, 930, "de tu trabajo.", F(SERIF, 112), PAPEL, 0.5),
    ], head=False)
    c = Scene(5.2, PAPEL, [
        T(X, 370, "LA CUENTA", F(SANS_B, 28), ARCILLA, 0.0, track=4),
        T(X, 490, "¿Cuánto vale tu hora?", F(SERIF, 88), TINTA, 0.05),
        Sheet(580, [("Sueldo del mes", "$1.200.000", "row"), ("Horas trabajadas", "160", "row"), ("Tu hora vale", "$7.500", "total")], 0.2, step=0.75, rh=110, heads=("EJEMPLO", "")),
        T(X, 1110, "Sueldo dividido horas. Hacé la tuya.", F(SANS, 42), MUTED, 3.0),
    ], head=False)
    d = Scene(5.4, PAPEL, [
        T(X, 370, "AHORA MIRÁ LOS PRECIOS ASÍ", F(SANS_B, 28), ARCILLA, 0.0, track=4),
        Sheet(430, [("Zapatillas, $180.000", "24 horas", "row"), ("Delivery, $30.000", "4 horas", "row"), ("Entrada, $90.000", "12 horas", "row"), ("Café, $6.000", "48 minutos", "row")], 0.1, step=0.6, rh=125, heads=("PRECIO DE EJEMPLO", "TU TIEMPO")),
    ], head=False)
    e = Scene(4.0, TINTA, [
        T(X, 600, "No es para dejar", F(SERIF, 108), PAPEL, 0.0),
        T(X, 725, "de comprar.", F(SERIF, 108), PAPEL, 0.1),
        T(X, 900, "Es para elegir", F(SERIF, 108), PAPEL, 1.0),
        T(X, 1025, "en qué vale la pena.", F(SERIF, 98), PAPEL, 1.1),
    ], head=False)
    return [a, b, c, d, e, cierre("¿Cuánto vale tu hora?")]


# ---------------- 12. Tres preguntas en pareja ----------------
def v12():
    def q(n, bg, l, sub, dur=4.6):
        fg, mu = (PAPEL, PMUTED) if bg == TINTA else (TINTA, MUTED)
        els = [T(X, 520, n, F(SERIF, 170), ARCILLA, 0.0)]
        els += [T(X, 690 + i * 112, s, F(SERIF, 96), fg, 0.15 + i * .12) for i, s in enumerate(l)]
        y = 690 + len(l) * 112 + 40
        els += [T(X, y + i * 64, s, F(SANS, 46), mu, 1.6 + i * .1) for i, s in enumerate(sub)]
        return Scene(dur, bg, els, head=False)
    a = Scene(3.4, PAPEL, [
        T(X, 520, "3 preguntas de plata", F(SERIF, 98), TINTA, -0.6),
        T(X, 640, "para hacerle", F(SERIF, 98), TINTA, -0.6),
        T(X, 760, "a tu pareja.", F(SERIF, 98), TINTA, -0.6),
        T(X, 930, "La segunda es la que", F(SANS_B, 52), TINTA, 0.8),
        T(X, 1000, "casi nadie hace.", F(SANS_B, 52), TINTA, 0.9),
    ], head=False)
    return [a,
        q("01", TINTA, ["¿Cuánto entra y", "cuánto sale en casa?"], ["Los dos tienen que saber el número.", "No solo el que paga las cuentas."]),
        q("02", PAPEL, ["¿Hay alguna deuda", "que yo no sepa?"], ["Sin reproches. Lo que se sabe,", "se puede ordenar."]),
        q("03", TINTA, ["¿Para qué estamos", "ahorrando?"], ["Si cada uno piensa en algo distinto,", "nunca alcanza."]),
        Scene(3.6, PAPEL, [
            T(X, 640, "Mandáselo.", F(SERIF, 150), TINTA, 0.0),
            T(X, 800, "Y háblenlo con un mate,", F(SANS, 52), MUTED, 0.7),
            T(X, 872, "no el día que llega la tarjeta.", F(SANS, 52), MUTED, 0.8),
        ], head=False),
        cierre("¿Lo ordenamos juntos?")]


# ---------------- 13. Tres señales ----------------
def v13():
    def s(n, bg, l, sub):
        fg, mu = (PAPEL, PMUTED) if bg == TINTA else (TINTA, MUTED)
        els = [T(X, 500, n, F(SERIF, 170), ARCILLA, 0.0)]
        els += [T(X, 670 + i * 108, t, F(SERIF, 92), fg, 0.15 + i * .12) for i, t in enumerate(l)]
        y = 670 + len(l) * 108 + 40
        els += [T(X, y + i * 64, t, F(SANS, 46), mu, 1.4 + i * .1) for i, t in enumerate(sub)]
        return Scene(4.2, bg, els, head=False)
    a = Scene(3.0, PAPEL, [
        T(X, 560, "3 señales de que", F(SERIF, 108), TINTA, -0.6),
        T(X, 685, "tu plata se escapa.", F(SERIF, 100), TINTA, -0.6),
        T(X, 850, "¿Cuántas te pasan?", F(SANS_B, 54), TINTA, 0.7),
    ], head=False)
    return [a,
        s("01", TINTA, ["Llegás al 20 y no", "sabés en qué se fue."], ["No es que gastes mal.", "Es que nadie lo está anotando."]),
        s("02", PAPEL, ["Pagás el mínimo", "“solo por este mes”."], ["Y el mes que viene, la deuda", "arranca más grande."]),
        s("03", TINTA, ["Un imprevisto va", "directo a la tarjeta."], ["Falta un colchón. Se arma", "de a poco, empezando por un mes."]),
        Scene(4.2, PAPEL, [
            T(X, 520, "¿Te pasan dos?", F(SERIF, 116), TINTA, 0.0),
            T(X, 690, "Anotá todo lo que gastás", F(SANS, 52), MUTED, 0.7),
            T(X, 762, "durante 7 días. Nada más.", F(SANS, 52), MUTED, 0.8),
            T(X, 930, "Con eso ya ves por dónde", F(SANS_B, 52), TINTA, 1.6),
            T(X, 1002, "empezar.", F(SANS_B, 52), TINTA, 1.7),
        ], head=False),
        cierre("¿Lo vemos juntos?")]


# ---------------- 14. "Es poquito" por año ----------------
def v14():
    a = Scene(3.0, PAPEL, [
        T(X, 560, "“Es poquito,", F(SERIF, 136), TINTA, -0.6),
        T(X, 710, "ya fue.”", F(SERIF, 136), TINTA, -0.6),
        T(X, 880, "¿Y cuánto es en un año?", F(SANS_B, 54), TINTA, 0.8),
    ], head=False)
    b = Scene(6.6, PAPEL, [
        T(X, 370, "POR VEZ Y POR AÑO", F(SANS_B, 28), ARCILLA, 0.0, track=4),
        Sheet(430, [("Una suscripción, $9.000", "$108.000", "row"), ("2 cafés por semana, $6.000", "$624.000", "row"), ("Salida semanal, $30.000", "$1.560.000", "row"), ("Todo junto", "$2.292.000", "total")], 0.1, step=0.95, rh=128, heads=("EJEMPLO", "EN UN AÑO")),
        T(X, 1130, "Montos de ejemplo.", F(SANS, 38), MUTED, 4.4),
    ], head=False)
    c = Scene(4.4, TINTA, [
        T(X, 560, "No es para", F(SERIF, 120), PAPEL, 0.0),
        T(X, 695, "sacarlo.", F(SERIF, 120), PAPEL, 0.1),
        T(X, 880, "Es para saberlo.", F(SERIF, 112), PAPEL, 1.0),
    ], head=False)
    d = Scene(5.0, PAPEL, [
        T(X, 400, "Elegí uno y preguntate:", F(SERIF, 80), TINTA, 0.0),
        *item(600, "¿Lo disfruto?", 0.6),
        *item(730, "¿Lo elegiría de nuevo?", 1.2),
        *item(860, "¿O es costumbre?", 1.8),
        T(X, 1040, "Si es costumbre, probá un mes sin.", F(SANS_B, 46), TINTA, 2.7),
    ], head=False)
    return [a, b, c, d, cierre("¿Hacemos la cuenta?")]


VIDEOS = {"1": (v1, "cala_01_gastos_hormiga"), "2": (v2, "cala_02_pagate_primero"), "3": (v3, "cala_03_anuncio"), "4": (v4, "cala_04_anuncio_fondo_emergencia"), "5": (v5, "cala_05_caso_sofi"), "6": (v6, "cala_06_aguinaldo"), "7": (v7, "cala_07_cinco_reglas"), "8": (v8, "cala_08_libros"), "9": (v9, "cala_09_planes"),
          "10": (v10, "cala_10_devolucion_30"), "11": (v11, "cala_11_tu_hora"), "12": (v12, "cala_12_pareja"),
          "13": (v13, "cala_13_tres_senales"), "14": (v14, "cala_14_es_poquito")}

if __name__ == "__main__":
    import os
    for d in ("prev", "out", "work"):
        os.makedirs(d, exist_ok=True)
    which, mode = sys.argv[1], sys.argv[2]
    fn, name = VIDEOS[which]
    scenes = fn()
    if mode == "preview":
        times = [float(x) for x in sys.argv[3:]]
        outs, total = preview(scenes, times, f"prev/{name}")
        print("total", round(total, 2), outs)
    else:
        render(scenes, f"out/{name}.mp4", f"work/{name}")
        print("done", name)
    for w in sorted(set(WARN)):
        print("WARN", w)
