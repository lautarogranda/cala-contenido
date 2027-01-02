"""Versiones cortas de los reels: el gancho completo en el primer cuadro, algo se mueve antes del
primer segundo y lo util llega antes del segundo 3. Cortes secos, sin pantallas vacias entre escenas.
Uso: python3 cortos.py <n> render"""
import sys, os
import engine
engine.FADE = 0.22
from videos import *
import videos
videos.FADE = 0.22

N = -1.0   # ya visible en el primer cuadro de la escena
def E(dur, bg, els): return Scene(dur, bg, els, head=False, fade_out=False)
def eb(y, s, x=X): return T(x, y, s, F(SANS_B, 32), ARCILLA, N, track=4)
def fin(preg, sub=None, dur=2.6):
    return E(dur, PAPEL, [
        T(W / 2, 450, preg, F(SERIF, 80), TINTA, N, anchor="m"),
        wordmark(W / 2, 680, 200, N),
        Pill(W / 2, 880, [("Escribinos ", F(SANS, 52), PAPEL), ("CALMA", F(SANS_B, 52), ARCILLA_CL), (" por DM", F(SANS, 52), PAPEL)], 0.15, h=136),
        *([T(W / 2, 1050, sub, F(SANS, 36), MUTED, N, anchor="m")] if sub else [])])

def c11():
    return [E(1.7, PAPEL, [
        T(X, 470, "Estas zapatillas", F(SERIF, 116), TINTA, N), T(X, 605, "no cuestan", F(SERIF, 116), TINTA, N),
        T(X, 820, "$180.000", F(SERIF_B, 190), TINTA, N),
        Strike(X - 6, X + int(F(SERIF_B, 190).getlength("$180.000")) + 8, 757, 0.45, dur=.35, th=12)]),
      E(2.4, TINTA, [
        T(X, 500, "Cuestan", F(SERIF, 124), PAPEL, N), T(X, 760, "3 días", F(SERIF_B, 270), PAPEL, N),
        T(X, 920, "de tu trabajo.", F(SERIF, 124), PAPEL, N),
        T(X, 1070, "Con un sueldo de ejemplo de $1.200.000.", F(SANS, 42), PMUTED, 0.5)]),
      E(3.6, PAPEL, [
        T(X, 460, "¿Cuánto vale tu hora?", F(SERIF, 90), TINTA, N),
        Sheet(550, [("Sueldo del mes", "$1.200.000", "row"), ("Horas trabajadas", "160", "row"), ("Tu hora vale", "$7.500", "total")], N, step=0.6, rh=125, heads=("EJEMPLO", "")),
        T(X, 1130, "Dividí tu sueldo por tus horas.", F(SANS_B, 50), TINTA, 1.6)]),
      E(4.0, PAPEL, [
        eb(350, "AHORA MIRÁ LOS PRECIOS ASÍ"),
        Sheet(410, [("Zapatillas, $180.000", "24 horas", "row"), ("Delivery, $30.000", "4 horas", "row"), ("Entrada, $90.000", "12 horas", "row"), ("Café, $6.000", "48 minutos", "row")], -.4, step=0.4, rh=125, heads=("PRECIO DE EJEMPLO", "TU TIEMPO")),
        T(X, 1110, "No es para dejar de comprar.", F(SANS_B, 50), TINTA, 1.7), T(X, 1180, "Es para elegir.", F(SANS_B, 50), TINTA, 1.8)]),
      fin("¿Cuánto vale tu hora?")]

def c14():
    return [E(1.7, PAPEL, [
        T(X, 520, "“Es poquito,", F(SERIF, 150), TINTA, N), T(X, 690, "ya fue.”", F(SERIF, 150), TINTA, N),
        T(X, 900, "$30.000 por semana", F(SERIF_B, 92), TINTA, 0.4)]),
      E(2.4, TINTA, [
        T(X, 500, "En un año son", F(SERIF, 116), PAPEL, N),
        T(X, 720, "$1.560.000", F(SERIF_B, 168), PAPEL, N),
        T(X, 880, "Una salida por semana. Montos de ejemplo.", F(SANS, 42), PMUTED, 0.5)]),
      E(3.8, PAPEL, [
        eb(350, "LOS OTROS “ES POQUITO”"),
        Sheet(410, [("Una suscripción, $9.000", "$108.000", "row"), ("2 cafés por semana, $6.000", "$624.000", "row"), ("Salida semanal, $30.000", "$1.560.000", "row"), ("Todo junto", "$2.292.000", "total")], -.4, step=0.45, rh=132, heads=("EJEMPLO", "EN UN AÑO"))]),
      E(3.2, TINTA, [
        T(X, 520, "No es para", F(SERIF, 124), PAPEL, N), T(X, 660, "sacarlo.", F(SERIF, 124), PAPEL, N),
        T(X, 850, "¿Lo disfrutás", F(SERIF, 104), PAPEL, 0.7), T(X, 970, "o es costumbre?", F(SERIF, 104), PAPEL, 0.7)]),
      fin("¿Hacemos la cuenta?")]

def c02():
    S = F(SERIF, 150); bw = XR - X
    return [E(1.9, PAPEL, [
        T(X, 460, "¿Ahorrás", S, TINTA, N), T(X, 630, "lo que sobra?", S, TINTA, N),
        T(X, 850, "Casi nunca sobra.", F(SERIF_B, 100), TINTA, 0.5)]),
      E(3.2, TINTA, [
        T(X, 430, "Probá al revés.", F(SERIF, 130), PAPEL, N),
        Bar(X, 540, bw, 170, [(.12, ARCILLA, .15, .5), (.30, TINTA2, .8, 1.05), (.22, TINTA3, 1.05, 1.3), (.18, TINTA4, 1.3, 1.5), (.18, PMUTED, 1.5, 1.7)], N),
        T(X, 780, "ahorro", F(SANS_B, 42), PAPEL, .3), Text(XR, 780, [("gastos", F(SANS_B, 42), PMUTED)], 1.1, anchor="r"),
        T(X, 960, "Primero separás.", F(SERIF, 100), PAPEL, .4), T(X, 1080, "Después gastás.", F(SERIF, 100), PAPEL, 1.1)]),
      E(4.2, PAPEL, [
        T(X, 460, "El día que cobrás:", F(SERIF, 104), TINTA, N),
        *item(640, "Separá aunque sea un 5%", 0.1, F(SANS, 56), "check"),
        *item(770, "Mandalo a otra cuenta", 0.7, F(SANS, 56), "check"),
        *item(900, "Viví con el resto", 1.3, F(SANS, 56), "check"),
        T(X, 1080, "¿Hoy no te alcanza? No es culpa tuya:", F(SANS, 44), MUTED, 2.0), T(X, 1142, "primero va lo básico.", F(SANS, 44), MUTED, 2.0)]),
      fin("¿Cuánto podés separar?")]

def c04():
    return [E(2.0, PAPEL, [
        T(X, 440, "Si mañana", F(SERIF, 124), TINTA, N), T(X, 580, "dejás de cobrar,", F(SERIF, 124), TINTA, N),
        T(X, 790, "¿cuántos meses", F(SERIF_B, 116), TINTA, N), T(X, 925, "aguantás?", F(SERIF_B, 116), TINTA, N),
        Months(1010, 140, 0.35, step=0.2)]),
      E(3.2, TINTA, [
        T(X, 430, "Lo recomendable:", F(SANS, 56), PMUTED, N), T(X, 610, "3 a 6 meses", F(SERIF_B, 160), PAPEL, N),
        T(X, 740, "de gastos guardados.", F(SERIF, 96), PAPEL, N),
        T(X, 960, "¿Parece mucho?", F(SERIF, 100), PAPEL, 1.0), T(X, 1080, "Empezá por uno.", F(SERIF_B, 100), PAPEL, 1.2)]),
      E(4.0, PAPEL, [
        T(X, 430, "Un mes es la suma de:", F(SERIF, 92), TINTA, N),
        *item(600, "Alquiler o expensas", -.3, F(SANS, 56), "check"), *item(715, "Comida", .1, F(SANS, 56), "check"),
        *item(830, "Servicios", .5, F(SANS, 56), "check"), *item(945, "Transporte y salud", .9, F(SANS, 56), "check"),
        T(X, 1110, "Los gustos no entran en esta cuenta.", F(SANS, 46), MUTED, 1.5)]),
      fin("¿Lo armamos juntos?")]

def c12():
    def q(d, bg, l, sub):
        fg, mu = (PAPEL, PMUTED) if bg == TINTA else (TINTA, MUTED)
        return E(d, bg, [eb(400, "PREGUNTÁSELO A TU PAREJA")] + [T(X, 570 + i * 135, s, F(SERIF, 118), fg, N) for i, s in enumerate(l)]
                 + [T(X, 570 + len(l) * 135 + 50 + i * 66, s, F(SANS, 48), mu, .5) for i, s in enumerate(sub)])
    return [q(2.6, PAPEL, ["¿Hay alguna", "deuda que yo", "no sepa?"], ["Lo que se sabe, se puede ordenar."]),
      q(2.6, TINTA, ["¿Cuánto entra", "y cuánto sale", "en casa?"], ["Los dos tienen que saber el número."]),
      q(2.6, PAPEL, ["¿Para qué", "estamos", "ahorrando?"], ["Si cada uno piensa en algo distinto,", "nunca alcanza."]),
      E(2.8, TINTA, [T(X, 600, "Mandáselo.", F(SERIF, 170), PAPEL, N), T(X, 770, "Y háblenlo con un mate,", F(SANS, 56), PMUTED, .3), T(X, 850, "no el día que llega la tarjeta.", F(SANS, 56), PMUTED, .3)]),
      fin("¿Lo ordenamos juntos?")]

def c13():
    def s(d, n, bg, l, sub):
        fg, mu = (PAPEL, PMUTED) if bg == TINTA else (TINTA, MUTED)
        return E(d, bg, [eb(400, f"TU PLATA SE ESCAPA · SEÑAL {n}")] + [T(X, 570 + i * 135, t, F(SERIF, 118), fg, N) for i, t in enumerate(l)]
                 + [T(X, 570 + len(l) * 135 + 50 + i * 66, t, F(SANS, 48), mu, .5) for i, t in enumerate(sub)])
    return [s(2.6, 1, PAPEL, ["Llegás al 20", "y no sabés", "en qué se fue."], ["No es que gastes mal: nadie lo anota."]),
      s(2.6, 2, TINTA, ["Pagás el", "mínimo “solo", "por este mes”."], ["El mes que viene, la deuda crece."]),
      s(2.6, 3, PAPEL, ["Un imprevisto", "va directo a", "la tarjeta."], ["Falta un colchón. Se arma de a poco."]),
      E(3.4, TINTA, [T(X, 520, "¿Te pasan dos?", F(SERIF, 124), PAPEL, N), T(X, 720, "Anotá todo", F(SERIF_B, 124), PAPEL, .4), T(X, 860, "durante 7 días.", F(SERIF_B, 124), PAPEL, .4),
        T(X, 1020, "Con eso ya ves por dónde empezar.", F(SANS, 50), PMUTED, 1.1)]),
      fin("¿Lo vemos juntos?")]

def c05():
    rows = [("Alquiler", 540000, "row"), ("Súper", 330000, "row"), ("Servicios", 120000, "row"), ("Transporte", 90000, "row"), ("Salidas y eventos", 280000, "row"),
            ("Suscripciones", 45000, "row"), ("Varios", 130000, "row"), ("Total gastos", 1535000, "total"), ("Debería quedarle", 265000, "save")]
    return [E(2.0, PAPEL, [
        eb(380, "CASO FICTICIO"), T(X, 540, "Sofi cobra", F(SERIF, 124), TINTA, N), T(X, 700, "$1.800.000", F(SERIF_B, 150), TINTA, N),
        T(X, 880, "y no sabe", F(SERIF, 124), TINTA, .3), T(X, 1015, "en qué se le va.", F(SERIF, 124), TINTA, .3)]),
      E(4.4, PAPEL, [T(X, 400, "Anotamos todo.", F(SERIF, 90), TINTA, N), Sheet(440, rows, -.3, step=0.28)]),
      E(3.2, TINTA, [
        T(X, 460, "Ajustamos,", F(SERIF, 124), PAPEL, N), T(X, 600, "no prohibimos.", F(SERIF, 124), PAPEL, N),
        T(X, 730, "Sigue saliendo, con un tope por mes.", F(SANS, 46), PMUTED, .4),
        T(X, 930, "+$140.000", F(SERIF_B, 160), PAPEL, .9), T(X, 1020, "por mes para su objetivo.", F(SANS, 52), PMUTED, .9)]),
      E(3.4, PAPEL, [
        T(W / 2, 370, "6 MESES DESPUÉS", F(SANS_B, 32), ARCILLA, N, anchor="m", track=4),
        Ring(W / 2, 620, 175, 28, 74, 0.1, dur=1.0, num_size=150, num_dy=46, lab_dy=96, start=50, label="Índice CALA"),
        GoalCard(870, "Irse de vacaciones", .7, 1.0, 1.0),
        T(W / 2, 1210, "Caso ficticio", F(SANS, 30), MUTED, N, anchor="m")]),
      fin("¿Y el tuyo?", "Caso ficticio con fines ilustrativos.")]

def c01():
    return [E(2.4, PAPEL, [
        T(X, 440, "¿A dónde", F(SERIF, 160), TINTA, N), T(X, 610, "se va tu", F(SERIF, 160), TINTA, N), T(X, 780, "sueldo?", F(SERIF, 160), TINTA, N),
        Cycler(X, 980, ["Un café al paso", "El delivery del jueves", "La app que no usás"], F(SERIF_B, 84), TINTA, 0.25, 0.65)]),
      E(2.4, TINTA, [T(X, 480, "Solos,", F(SERIF, 150), PAPEL, N), T(X, 640, "no pesan.", F(SERIF, 150), PAPEL, N), T(X, 860, "Juntos, sí.", F(SERIF_B, 160), PAPEL, .5),
        T(X, 1010, "Se llaman gastos hormiga.", F(SANS, 50), PMUTED, .9)]),
      E(3.6, PAPEL, [eb(400, "PROBÁ ESTO"), T(X, 560, "30 días:", F(SERIF_B, 150), TINTA, N), T(X, 720, "anotá todo.", F(SERIF, 140), TINTA, N),
        T(X, 850, "Hasta lo más chico.", F(SERIF, 96), TINTA, .5),
        T(X, 1040, "Lo que no se mide,", F(SANS, 54), MUTED, 1.3), T(X, 1112, "no se puede ordenar.", F(SANS, 54), MUTED, 1.3)]),
      fin("¿Lo vemos juntos?")]

def c08():
    B = [(["El hombre más rico", "de Babilonia"], "George S. Clason", ["Guardá al menos", "1 de cada 10 pesos."]),
         (["Padre Rico, Padre Pobre"], "Robert Kiyosaki", ["Antes de comprar:", "¿te da plata o te saca?"]),
         (["La bolsa o la vida"], "Vicki Robin y Joe Dominguez", ["Cada gasto cuesta", "horas de tu vida."]),
         (["El millonario de la", "puerta de al lado"], "Thomas J. Stanley y William D. Danko", ["Ganar mucho no es", "lo mismo que tener."]),
         (["La psicología del dinero"], "Morgan Housel", ["La riqueza es", "lo que no ves."])]
    s = [E(1.6, PAPEL, [T(X, 480, "5 libros", F(SERIF_B, 190), TINTA, N), T(X, 640, "de plata,", F(SERIF, 130), TINTA, N),
         T(X, 800, "una idea", F(SERIF, 130), TINTA, .35), T(X, 945, "de cada uno.", F(SERIF, 130), TINTA, .35)])]
    for i, (t, a, idea) in enumerate(B):
        d = i % 2 == 0
        s.append(E(2.6, TINTA if d else PAPEL, [BookCard(380, t, a, N, TINTA2 if d else HUESO, PAPEL if d else TINTA, PMUTED if d else MUTED),
            T(X, 840, idea[0], F(SERIF, 96), PAPEL if d else TINTA, .15), T(X, 960, idea[1], F(SERIF, 88), PAPEL if d else TINTA, .15)]))
    return s + [fin("¿Cuál ya leíste?")]

def c03():
    S = F(SERIF, 140)
    return [E(2.0, PAPEL, [T(X, 440, "Cobrás.", S, TINTA, N), T(X, 600, "Pagás.", S, TINTA, N), T(X, 760, "Gastás.", S, TINTA, N),
        T(X, 980, "¿En qué se fue?", F(SERIF_B, 118), TINTA, .4)]),
      E(3.0, TINTA, [T(X, 470, "A veces", S, PAPEL, N), T(X, 620, "no alcanza.", S, PAPEL, N), T(X, 820, "A veces", S, PAPEL, .5), T(X, 970, "falta orden.", S, PAPEL, .5),
        T(X, 1110, "En los dos casos, lo miramos sin culpa.", F(SANS, 46), PMUTED, 1.1)]),
      E(3.2, PAPEL, [T(X, 440, "Somos", F(SERIF, 116), TINTA, N), T(X, 570, "Camil y Lautaro.", F(SERIF, 116), TINTA, N),
        *item(750, "Ordenamos ingresos y gastos", .1, F(SANS, 52), "check"), *item(870, "Armamos un plan de ahorro", .5, F(SANS, 52), "check"), *item(990, "Medimos tu avance mes a mes", .9, F(SANS, 52), "check")]),
      E(3.0, PAPEL, [T(W / 2, 370, "ÍNDICE CALA", F(SANS_B, 32), ARCILLA, N, anchor="m", track=5),
        Ring(W / 2, 640, 200, 30, 78, 0.1, dur=1.0, num_size=180, num_dy=56, lab_dy=112),
        T(W / 2, 990, "De 0 a 100, ¿qué número", F(SERIF, 76), TINTA, .4, anchor="m"), T(W / 2, 1085, "te darías hoy?", F(SERIF, 76), TINTA, .4, anchor="m")]),
      fin("La primera charla, gratis.")]

def c15():
    return [E(2.0, TINTA, [
        T(X, 460, "3:14 a. m.", F(SERIF_B, 170), PAPEL, N),
        T(X, 660, "Y vos, haciendo", F(SERIF, 116), PAPEL, N), T(X, 795, "cuentas en", F(SERIF, 116), PAPEL, N), T(X, 930, "la cabeza.", F(SERIF, 116), PAPEL, N),
        T(X, 1080, "¿Te pasa?", F(SERIF_B, 100), PAPEL, .5)]),
      E(2.4, PAPEL, [
        T(X, 500, "Pasalas", F(SERIF, 150), TINTA, N), T(X, 660, "a un papel.", F(SERIF_B, 150), TINTA, N),
        T(X, 860, "Son tres números.", F(SERIF, 100), TINTA, .5)]),
      E(4.6, PAPEL, [
        eb(400, "ANOTÁ"),
        *item(560, "Cuánta plata tenés hoy", N, F(SANS, 56), "check"),
        *item(700, "Qué vence esta semana", .6, F(SANS, 56), "check"),
        *item(840, "Cuánto falta o cuánto queda", 1.2, F(SANS, 56), "check"),
        T(X, 1030, "El resto del mes", F(SERIF, 80), TINTA, 2.1), T(X, 1135, "puede esperar a mañana.", F(SERIF, 80), TINTA, 2.1)]),
      E(3.0, TINTA, [
        T(X, 500, "No hace aparecer", F(SERIF, 104), PAPEL, N), T(X, 625, "la plata.", F(SERIF, 104), PAPEL, N),
        T(X, 840, "Te dice por dónde", F(SERIF_B, 104), PAPEL, .5), T(X, 965, "empezar.", F(SERIF_B, 104), PAPEL, .5)]),
      fin("¿Lo miramos juntos?")]

CORTOS = {"15": (c15, "tres_de_la_manana"), "11": (c11, "tu_hora"), "14": (c14, "es_poquito"), "2": (c02, "pagate_primero"), "4": (c04, "fondo_tranquilidad"), "12": (c12, "pareja"), "13": (c13, "tres_senales"),
          "5": (c05, "caso_sofi"), "1": (c01, "gastos_hormiga"), "8": (c08, "libros"), "3": (c03, "presentacion")}
if __name__ == "__main__":
    for d in ("prev", "out", "work"): os.makedirs(d, exist_ok=True)
    fn, name = CORTOS[sys.argv[1]]; name = f"corto_{int(sys.argv[1]):02d}_{name}"
    sc = fn(); render(sc, f"out/{name}.mp4", f"work/{name}")
    print(name, round(sum(s.dur for s in sc), 1), *sorted(set(WARN)))
