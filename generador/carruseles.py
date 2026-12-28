"""Carruseles de Instagram (1080x1080, exportados a 2160). Uso: python3 carruseles.py [clave]"""
import sys, os, pathlib
from playwright.sync_api import sync_playwright
D = pathlib.Path(__file__).resolve().parent
CSS = "".join(f"@font-face{{font-family:{f};font-weight:{w};src:url(file://{D}/fonts/{n}.ttf)}}" for f, w, n in
  [("Fr", 400, "Fraunces-400"), ("Fr", 600, "Fraunces-600"), ("Ja", 400, "Jakarta-400"), ("Ja", 500, "Jakarta-500"), ("Ja", 700, "Jakarta-700")]) + """
*{box-sizing:border-box;margin:0}body{width:1080px;height:1080px}
.p{width:1080px;height:1080px;padding:104px 140px 92px;background:#f4f1ea;color:#383f45;font:400 37px/1.45 Ja;display:flex;flex-direction:column}
.p.d{background:#2b3137;color:#f4f1ea}.top,.bot{display:flex;justify-content:space-between;align-items:baseline}
.wm{font:400 46px/1 Fr}.wm i,.x{color:#b58b73;font-style:normal}.eb{font:700 20px/1 Ja;letter-spacing:.2em;color:#b58b73}
.m{flex:1;display:flex;flex-direction:column;justify-content:center;gap:34px}h1,h2,p,li{text-wrap:balance}h1{font:400 92px/1.06 Fr;letter-spacing:-.01em}h2{font:400 68px/1.1 Fr}
.n{font:400 120px/1 Fr;color:#b58b73}.bot{font:500 24px/1 Ja;opacity:.8}.big{font:400 170px/1 Fr}
table{width:100%;border-collapse:collapse;background:#fbfaf6;border-radius:22px;overflow:hidden;color:#383f45}td{padding:24px 32px;font:500 34px/1.3 Ja;border-top:1px solid #d8d1c4}tr:first-child td{border:0}td:last-child{text-align:right;font-weight:700;white-space:nowrap}tr.t td{border-top:3px solid #383f45;font-weight:700}
ul{list-style:none;padding:0;display:grid;gap:22px}li{padding-left:40px;position:relative}li:before{content:"";position:absolute;left:0;top:20px;width:14px;height:14px;border-radius:9px;background:#b58b73}
.pill{align-self:flex-start;background:#383f45;color:#f4f1ea;border-radius:99px;padding:28px 48px;font:500 36px/1 Ja}.d .pill{background:#f4f1ea;color:#383f45}small{font:400 25px/1.4 Ja;opacity:.85}
"""
def tab(*r): return "<table>" + "".join(f"<tr class='{'t' if len(x) > 2 else ''}'><td>{x[0]}</td><td>{x[1]}</td></tr>" for x in r) + "</table>"
def ul(*r): return "<ul>" + "".join(f"<li>{x}</li>" for x in r) + "</ul>"
def q(n, t, s): return f"<div class=n>{n}</div><h2>{t}</h2><p>{s}</p>"
def fin(t, s, extra=""): return ("d", f"<h1>{t}</h1><p>{s}</p><div class=pill>Escribinos <b>CALMA</b> por DM</div>{extra}")
C = {
"c01_cierre_2026": [
 ("d", "<h1>Cerrá tu 2026 con 5 preguntas.</h1><p>Diez minutos, un papel y sin culpa.</p>"),
 ("", q("01", "¿Cuánta plata entró en todo el año?", "Sueldo, aguinaldo, changas, todo. Casi nadie sabe ese número.")),
 ("", q("02", "¿En qué tres cosas se fue más?", "Mirá los resúmenes de la tarjeta. Suele haber una sorpresa.")),
 ("", q("03", "¿Qué gasto volverías a hacer sin dudar?", "Ese no se toca. Ordenar también es cuidar lo que te gusta.")),
 ("", q("04", "¿Qué gasto no te sumó nada?", "Con uno alcanza. Es el primero que soltás en enero.")),
 ("", q("05", "¿Para qué querés que alcance en 2027?", "Ponele nombre, monto y fecha. Ahí deja de ser un deseo.")),
 fin("Mandáselas a quien comparte los gastos con vos.", "¿Querés que las veamos juntos?")],
"c02_devolucion_30": [
 ("d", "<h1>Cómo pedir la devolución del 30%.</h1><p>Paso a paso, por lo que pagaste en dólares con tarjeta en 2026.</p>"),
 ("", q("01", "Buscá el recargo en tus resúmenes.", "Figura en un renglón aparte, como percepción del 30%. Anotá en qué meses te lo cobraron.")),
 ("", "<div class=n>02</div><h2>Fijate cuál es tu caso.</h2>" + ul("<b>No te retienen Ganancias:</b> lo pedís directo en ARCA.", "<b>Te retienen del sueldo:</b> lo cargás en SiRADIG hasta el 31 de marzo.", "<b>Estás inscripto en Ganancias:</b> va en tu declaración jurada.")),
 ("", "<div class=n>03</div><h2>Tené tres cosas a mano.</h2>" + ul("Tu clave fiscal.", "Una CBU a tu nombre, declarada en ARCA.", "El Domicilio Fiscal Electrónico activo.")),
 ("", q("04", "Hacé un pedido por cada mes.", "En ARCA, servicio “Devolución de percepciones”. Enero a noviembre, desde el 1° de enero. Diciembre, desde mediados de enero.")),
 ("", q("05", "Y ahora, paciencia.", "ARCA revisa cada pedido y puede demorar. Cuando llegue, dale un destino antes de gastarla.")),
 fin("Guardalo y mandáselo a quien viajó.", "¿Querés ordenar el resto?", "<small>Información general a diciembre de 2026. Ante dudas, consultá a tu contador.</small>")],
"c03_gastos_verano": [
 ("d", "<h1>Los gastos de enero a marzo que nadie anota.</h1><p>Todos los años llegan. Todos los años sorprenden.</p>"),
 ("", "<h2>Enero</h2>" + ul("Las cuotas de las fiestas y los regalos.", "Las vacaciones, y lo que gastás estando ahí.", "La luz, con el aire prendido.")),
 ("", "<h2>Febrero</h2>" + ul("Matrícula del cole o de la facu.", "Uniforme, útiles y zapatillas.", "La patente y los impuestos anuales, según dónde vivas.")),
 ("", "<h2>Marzo</h2>" + ul("La cuota nueva del cole.", "Clubes, idiomas y actividades que arrancan.", "La tarjeta con todo lo de febrero.")),
 ("", "<h2>La cuenta que te calma</h2>" + tab(("Matrícula y útiles", "$450.000"), ("Patente y seguro", "$270.000"), ("Cuotas de las fiestas", "$180.000"), ("Total", "$900.000", 1), ("Por mes, en tres meses", "$300.000")) + "<small>Montos de ejemplo. Poné los tuyos.</small>"),
 fin("Anotarlos hoy es la mitad del trabajo.", "La otra mitad la armamos con vos.")],
"c04_fondo_tranquilidad": [
 ("d", "<h1>¿Cuánto necesitás para dormir tranquilo?</h1><p>Se llama fondo de tranquilidad. Y no es el mismo número para todos.</p>"),
 ("", "<h2>Si tenés sueldo fijo y nadie depende de vos</h2><div class=big>3 meses</div><p>de tus gastos indispensables.</p>"),
 ("", "<h2>Si tenés hijos o en casa entra un solo ingreso</h2><div class=big>6 meses</div><p>Hay más para cuidar y menos margen.</p>"),
 ("", "<h2>Si trabajás por tu cuenta</h2><div class=big>6 o más</div><p>Porque hay meses buenos y meses flojos.</p>"),
 ("", "<h2>Cómo se calcula</h2>" + tab(("Alquiler, comida, servicios, transporte y salud", "$900.000"), ("Meses que elegís", "× 3"), ("Tu fondo", "$2.700.000", 1)) + "<small>Montos de ejemplo. Los gustos no entran en esta cuenta.</small>"),
 ("", "<h2>¿Parece mucho? Empezá por un mes.</h2><p>El primer mes es el que más cambia cómo dormís. En somoscala.lat tenés una calculadora gratis para saber en cuánto tiempo llegás.</p>"),
 fin("¿Para cuántos meses te alcanza hoy?", "Si no lo sabés, empecemos por ahí.")],
"c05_resumen_tarjeta": [
 ("d", "<h1>5 cosas para mirar en el resumen de la tarjeta.</h1><p>Lleva cinco minutos y casi nadie lo hace.</p>"),
 ("", q("01", "El total, no el mínimo.", "El mínimo parece un alivio, pero lo que queda se financia y crece.")),
 ("", q("02", "Los cargos que no reconocés.", "Si algo no te suena, preguntá en el banco cuanto antes: los reclamos tienen plazo.")),
 ("", q("03", "Las suscripciones.", "Las que usás, las que olvidaste y la prueba gratis que ya no es gratis.")),
 ("", q("04", "Las cuotas que faltan.", "Sumalas. Esa plata de los próximos meses ya está gastada.")),
 ("", q("05", "La fecha de cierre.", "Lo que comprás después del cierre entra en el resumen siguiente. Sirve para organizarte.")),
 fin("Guardalo para el próximo resumen.", "¿Querés que lo miremos juntos?")],
"c06_vacaciones": [
 ("d", "<h1>Vacaciones que no se pagan hasta junio.</h1><p>Cuatro pasos antes de armar el bolso.</p>"),
 ("", q("01", "Poné un total antes de elegir destino.", "Primero cuánto, después dónde. Al revés, siempre se estira.")),
 ("", q("02", "Separá lo fijo.", "Pasajes o nafta, alojamiento y peajes. Eso ya lo sabés antes de salir.")),
 ("", "<div class=n style=font-size:84px>03</div><h2 style=font-size:56px>Lo que queda, dividilo por día.</h2>" + tab(("Total", "$1.500.000"), ("Pasajes y alojamiento", "$800.000"), ("Queda para 7 días", "$700.000"), ("Por día", "$100.000", 1)) + "<small>Montos de ejemplo. Poné los tuyos.</small>"),
 ("", q("04", "Si un día gastás menos, pasa al siguiente.", "Ese margen es el que paga la cena linda, sin culpa.")),
 fin("Mandáselo a quien viaja con vos.", "¿Armamos el presupuesto del viaje?")],
"c07_presupuesto_15": [
 ("d", "<h1>Tu presupuesto en 15 minutos.</h1><p>Sin planillas raras. Con papel alcanza.</p>"),
 ("", q("01", "Anotá lo que entra.", "Lo que cobrás en mano. Si varía, usá el mes más bajo de los últimos tres.")),
 ("", q("02", "Restá lo que no se negocia.", "Alquiler o expensas, comida, servicios, transporte, salud y cuotas.")),
 ("", q("03", "Separá tu ahorro.", "Aunque sea un 5%. Va acá, antes de los gustos, no al final.")),
 ("", q("04", "Lo que queda es para vivir.", "Dividilo por cuatro y tenés tu número de la semana.")),
 ("", "<h2>Un ejemplo</h2>" + tab(("Entra", "$1.500.000"), ("Lo que no se negocia", "$1.025.000"), ("Ahorro, 5%", "$75.000"), ("Queda", "$400.000", 1), ("Por semana", "$100.000")) + "<small>Montos de ejemplo.</small>"),
 fin("Hacelo hoy, que recién arranca el mes.", "¿No te cierran los números? Los vemos juntos.")],
}
def html(i, n, cls, body):
    nav = "Deslizá" if i == 0 else f"{i + 1} de {n}"
    return f"<!DOCTYPE html><meta charset=utf-8><style>{CSS}</style><div class='p {cls}'><div class=top><span class=wm>cala<i>.</i></span><span class=eb>APRENDÉ CON CALA</span></div><div class=m>{body}</div><div class=bot><span>somoscala.lat</span><span>{nav}</span></div></div>"
if __name__ == "__main__":
    out = D.parent / "placas"; out.mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1080}, device_scale_factor=2)
        for k, s in C.items():
            if len(sys.argv) > 1 and sys.argv[1] != k: continue
            for i, (cls, body) in enumerate(s):
                f = out / f"{k}_{i + 1}.html"; f.write_text(html(i, len(s), cls, body)); pg.goto(f"file://{f}"); pg.evaluate("document.fonts.ready")
                over = pg.evaluate("(()=>{const m=document.querySelector('.m'),a=m.getBoundingClientRect(),c=[...m.children].map(e=>e.getBoundingClientRect());return Math.min(...c.map(r=>r.top))<a.top+10||Math.max(...c.map(r=>r.bottom))>a.bottom-10||m.scrollWidth>m.clientWidth})()")
                if over: print("DESBORDA", f.name)
                pg.screenshot(path=str(f.with_suffix(".jpg")), type="jpeg", quality=92); f.unlink()
        b.close()
