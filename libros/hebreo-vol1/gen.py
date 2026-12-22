# -*- coding: utf-8 -*-
"""Genera book.json y topics/*.json del libro 'Hebreo desde cero · Volumen 1'."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(D, 'topics'), exist_ok=True)

def T(simple=None, detailed=None, eli5=None, text=None):
    b = {"type": "text"}
    if text: b["text"] = text
    if simple: b["simple"] = simple
    if detailed: b["detailed"] = detailed
    if eli5: b["eli5"] = eli5
    return b
def H(t): return {"type": "heading", "text": t}
def TAB(head, rows, caption=None):
    b = {"type": "table", "head": head, "rows": rows}
    if caption: b["caption"] = caption
    return b
def C(kind, title, text, **kw): return dict({"type": "callout", "kind": kind, "title": title, "text": text}, **kw)
def S(text, why=None, uses=None):
    s = {"text": text}
    if why: s["why"] = why
    if uses: s["uses"] = uses
    return s
def EX(title, diff, problem, steps, answer, uses=None):
    e = {"title": title, "difficulty": diff, "problem": problem, "steps": steps, "answer": answer}
    if uses: e["uses"] = uses
    return e
def MCQ(q, opts, ans, why, wrong, diff="easy"):
    return {"type": "mcq", "q": q, "options": opts, "answer": ans, "why": why, "wrong": wrong, "difficulty": diff}
def TF(q, ans, why, diff="easy"): return {"type": "truefalse", "q": q, "answer": ans, "why": why, "difficulty": diff}
def SH(q, model, points, diff="medium"): return {"type": "short", "q": q, "model": model, "points": points, "difficulty": diff}
def CARD(f, b): return {"front": f, "back": b}

topics = []

# ---------------------------------------------------------------- 1
LET = [
 ("א","Álef","muda (toma el sonido de la vocal)",None,"'"),("בּ","Bet","B",None,"b"),("ב","Vet","V",None,"v"),
 ("ג","Guímel","G (siempre como en *gato*)",None,"g"),("ד","Dálet","D",None,"d"),("ה","He","H aspirada (muda al final)",None,"h"),
 ("ו","Vav","V (y también O / U)",None,"v"),("ז","Záin","Z (zumbido, como un moscardón)",None,"z"),("ח","Jet","J aspirada",None,"j"),
 ("ט","Tet","T",None,"t"),("י","Yod","Y / I",None,"i"),("כּ","Kaf","K",None,"k"),("כ","Jaf","J","ך","j"),
 ("ל","Lámed","L",None,"l"),("מ","Mem","M","ם","m"),("נ","Nun","N","ן","n"),("ס","Sámej","S",None,"s"),
 ("ע","Ain","muda (toma el sonido de la vocal)",None,"'"),("פּ","Pe","P",None,"p"),("פ","Fe","F","ף","f"),
 ("צ","Tsadi","TS","ץ","ts"),("ק","Kof","K",None,"k"),("ר","Resh","R",None,"r"),("שׁ","Shin","SH",None,"sh"),
 ("שׂ","Sin","S",None,"s"),("ת","Tav","T",None,"t")]
letters = []
for l, n, s, fin, cv in LET:
    d = {"l": l, "name": n, "snd": s, "cv": cv}
    if fin: d["fin"] = fin
    letters.append(d)
vowels = [
 {"mk": "◌ַ", "name": "Pataj", "v": "a"}, {"mk": "◌ָ", "name": "Camáts", "v": "a"},
 {"mk": "◌ֵ", "name": "Tseré", "v": "e"}, {"mk": "◌ֶ", "name": "Segol", "v": "e"},
 {"mk": "◌ִ", "name": "Jiric", "v": "i"}, {"mk": "◌ֹ", "name": "Jolam", "v": "o"},
 {"mk": "◌ֻ", "name": "Cubúts", "v": "u"}]

topics.append({
 "id": "alefbet", "title": "El alfabeto hebreo y las vocales", "minutes": 30,
 "summary": "22 letras, todas consonantes, que se leen de derecha a izquierda; las vocales son puntos y rayitas.",
 "goals": ["Reconocer las 22 letras y sus 5 formas finales", "Leer una sílaba con letra + vocal", "Saber qué letras cambian de sonido con un punto adentro"],
 "blocks": [
  T(simple="El hebreo se escribe y se lee **de derecha a izquierda**. Su alfabeto tiene **22 letras**, y 5 de ellas cambian de forma cuando caen al final de una palabra, aunque suenan igual [^libro:p. 11].",
    detailed="El hebreo se escribe y se lee **de derecha a izquierda**. Su alfabeto tiene **22 letras**, y 5 de ellas (כ מ נ פ צ) tienen una forma distinta al final de palabra (ך ם ן ף ץ), con el mismo sonido [^libro:p. 11].\n\nNo hay mayúsculas. Hay dos tipos de letra: la **de imprenta** (libros, diarios, carteles) y la **cursiva** (cartas, notas, todo lo escrito a mano).",
    eli5="Imaginá que abrís un libro desde la última página y leés cada renglón empezando por la derecha. Así funciona el hebreo. Tiene 22 letras, y cinco de ellas se ponen un \"disfraz\" cuando quedan últimas en la palabra."),
  T(simple="Todas las letras son **consonantes**. Las vocales se marcan con **puntos y rayitas** debajo, encima o al lado de la letra. En la vida diaria (diarios, subtítulos, carteles) casi nunca se escriben: se lee por contexto [^libro:p. 11].",
    detailed="Todas las letras son **consonantes**, aunque algunas (א ה ו י) a veces sirven de apoyo para vocales. Las vocales se marcan con un sistema de signos (*nikud*) debajo, encima y al lado de las letras. Aparecen en textos sagrados, poesía, libros infantiles y materiales para aprender; en diarios, libros comunes y subtítulos **no se escriben**, así que para leer hay que conocer la palabra o deducirla del contexto [^libro:p. 11]. El libro (y este resumen) usa vocales para facilitar la lectura.",
    eli5="Es como si escribiéramos \"cs\" y todos entendieran \"casa\" porque ya conocen la palabra. Los puntitos son una ayuda para principiantes, como las rueditas de una bici."),
  H("Las letras"),
  {"type": "widget", "widget": "alefbet", "title": "Explorá el alef-bet", "props": {"letters": letters, "vowels": vowels},
   "caption": "Tocá cada letra para ver su nombre, su sonido y su forma final. Después pasá a *Practicar sílabas*: leé la sílaba (letra + vocal) y elegí cómo suena. Si tu navegador tiene voz en hebreo, también la vas a escuchar."},
  TAB(["Letra", "Nombre", "Sonido", "Final"],
      [[f"**{l}**", n, s, fin or "—"] for l, n, s, fin, cv in LET], "Las letras de imprenta, en el orden del alfabeto [^libro:p. 12-14]."),
  C("key", "Un punto que cambia el sonido", "Tres letras suenan distinto según tengan o no un punto adentro: **בּ** = B, **ב** = V · **כּ** = K, **כ** = J · **פּ** = P, **פ** = F [^libro:p. 12]. Al comienzo de palabra llevan siempre el punto: si oís \"j\" al principio, es **ח** (*jajam*, *jadash*); si oís \"v\", es **ו** (*vav*, *vatic*) [^libro:p. 22]."),
  H("Las vocales"),
  TAB(["Sonido", "Signo (sobre א)", "Nombre"],
      [["A (*pan*)", "אַ · אָ · אֲ", "Pataj · Camáts · Jataf-Pataj"],
       ["E (*ser*)", "אֵ · אֶ · אֱ", "Tseré · Segol · Jataf-Segol"],
       ["I (*fin*)", "אִ", "Jiric"],
       ["O (*sol*)", "אֹ · וֹ · אֳ", "Jolam · Jolam con vav · Jataf-Camáts"],
       ["U (*sur*)", "אֻ · וּ", "Cubúts · Shuruc"],
       ["muda", "אְ", "Shvá"]], "Las vocales hebreas, agrupadas por sonido [^libro:p. 15]."),
  T(simple="El **Shvá** (dos puntitos verticales) casi siempre es mudo y marca el final de una sílaba: en *ulpán* (אוּלְפָּן), la ל lleva shvá [^libro:p. 15].",
    detailed="El **Shvá** (dos puntitos verticales) casi siempre es mudo y marca el final de una sílaba: en *ulpán* (אוּלְפָּן), la ל lleva shvá y no suena ninguna vocal después de ella [^libro:p. 15]. Las 4 letras **guturales** (א ה ח ע) no pueden llevar shvá; en su lugar reciben una vocal \"corta\" (*jataf*): Jataf-Pataj (a), Jataf-Segol (e) o Jataf-Camáts (o) [^libro:p. 16]."),
  C("tip", "La vav y la yod hacen doble trabajo", "**ו** es V, pero con un punto arriba (**וֹ**) es O y con un punto en el medio (**וּ**) es U. **י** es Y, y después de una letra con *jiric* alarga la I (**מִי** = *mi*) [^libro:p. 12-13]."),
  C("note", "La conjunción \"y\"", "\"Y\" en hebreo es la letra **ו** pegada a la palabra siguiente: *aní veatá* (אֲנִי וְאַתָּה) = yo y tú [^libro:p. 22]."),
  C("eli5", "Para recordar", "Las letras son el esqueleto de la palabra; las vocales son la ropa. Un lector experto reconoce a sus amigos aunque estén sin ropa."),
 ],
 "examples": [
  EX("Leer una sílaba", "basic", "¿Cómo se lee **שָׁ**?",
     [S("Identificá la letra: tiene un punto arriba a la **derecha**, así que es **Shin** (SH).", "Con el punto a la izquierda sería Sin (S)."),
      S("Identificá la vocal: la rayita con un palito debajo es **Camáts**, que suena A.")], "*sha*"),
  EX("Leer una palabra", "standard", "Leé de derecha a izquierda: **שָׁלוֹם**",
     [S("**שָׁ** = *sha* (Shin + Camáts)."), S("**לוֹ** = *lo* (Lámed + vav con punto arriba = O).", "La וֹ con punto arriba funciona como vocal O, no como consonante."),
      S("**ם** es Mem en forma final = M.", "Es la forma que toma מ al final de palabra.")], "*shalom* (paz, hola)"),
  EX("Detectar la letra por el sonido", "exam", "Escuchás una palabra que empieza con el sonido \"j\" y otra que empieza con \"v\". ¿Con qué letras se escriben?",
     [S("Al comienzo de palabra, כ lleva siempre el punto (כּ = K), así que un \"j\" inicial no puede ser כ.", "Por eso el \"j\" inicial es **ח** (Jet).", ["alefbet"]),
      S("Del mismo modo, ב al comienzo lleva punto (בּ = B), así que un \"v\" inicial es **ו** (Vav).")], "\"j\" inicial → **ח**; \"v\" inicial → **ו**"),
 ],
 "quiz": [
  MCQ("¿En qué dirección se lee el hebreo?", ["De derecha a izquierda", "De izquierda a derecha", "De arriba abajo", "Depende del texto"], 0,
      "El hebreo siempre se escribe y se lee de derecha a izquierda.", [None, "Así se lee el español.", "Así se escribían tradicionalmente el chino y el japonés.", "Es siempre igual, en cualquier texto."]),
  MCQ("¿Cuántas letras tiene el alfabeto hebreo?", ["22", "27", "26", "5"], 0,
      "22 letras; 5 tienen además una forma final.", [None, "27 sale de sumar las 5 formas finales, que no son letras nuevas.", "Son las letras del alfabeto latino.", "5 son solo las letras con forma final."]),
  MCQ("¿Qué sonido tiene **פ** (sin punto)?", ["F", "P", "B", "V"], 0,
      "Sin punto es Fe (F); con punto, פּ, es Pe (P).", [None, "P es la misma letra **con** punto: פּ.", "B es בּ (Bet).", "V es ב (Vet) o ו (Vav)."]),
  TF("En los diarios israelíes, las vocales normalmente **no** se escriben.", True, "Las vocales aparecen en textos sagrados, poesía, libros infantiles y para aprender; en la vida diaria se omiten."),
  MCQ("¿Cuál de estas es una forma **final**?", ["ם", "מ", "ס", "ט"], 0, "ם es la Mem al final de palabra.",
      [None, "מ es la Mem normal, de comienzo o mitad de palabra.", "ס es Sámej, que no tiene forma final.", "ט es Tet, que no tiene forma final."]),
 ],
 "flashcards": [CARD("בּ / ב", "Bet (B) / Vet (V)"), CARD("כּ / כ / ך", "Kaf (K) / Jaf (J) / Jaf final"), CARD("פּ / פ / ף", "Pe (P) / Fe (F) / Fe final"),
                CARD("שׁ / שׂ", "Shin (SH, punto a la derecha) / Sin (S, punto a la izquierda)"), CARD("וֹ · וּ", "O (Jolam) · U (Shuruc)")],
 "keyPoints": ["Se lee de derecha a izquierda; 22 letras, todas consonantes.", "Cinco letras tienen forma final: ך ם ן ף ץ.", "בּ/ב, כּ/כ, פּ/פ cambian de sonido según tengan punto.", "Las vocales son signos; en la vida diaria no se escriben.", "\"Y\" es la letra ו pegada a la palabra siguiente."],
})

# ---------------------------------------------------------------- 2
topics.append({
 "id": "pronombres", "title": "Los pronombres", "minutes": 15, "uses": ["alefbet"],
 "summary": "Yo, tú, él… en hebreo, y la gran sorpresa: en presente no existe el verbo *ser* ni *estar*.",
 "goals": ["Decir los 10 pronombres personales", "Distinguir *tú* masculino y femenino", "Armar frases sin verbo ser/estar"],
 "blocks": [
  T(simple="El hebreo tiene **10 pronombres personales**. Distingue masculino y femenino también en *tú*, *vosotros* y *ellos* [^libro:p. 29].",
    eli5="En español, a una amiga y a un amigo les decís igual: \"tú\". En hebreo no: hay un \"tú\" para chicos y otro para chicas."),
  TAB(["Español", "Masculino", "Femenino"],
      [["yo", "אֲנִי *aní*", "אֲנִי *aní*"], ["tú", "אַתָּה *atá*", "אַתְּ *at*"], ["él / ella", "הוּא *hu*", "הִיא *hi*"],
       ["nosotros/as", "אֲנַחְנוּ *anajnu*", "אֲנַחְנוּ *anajnu*"], ["vosotros/as", "אַתֶּם *atem*", "אַתֶּן *atén*"], ["ellos / ellas", "הֵם *hem*", "הֵן *hen*"]],
      "Los pronombres personales [^libro:p. 29]."),
  C("key", "Sin verbo ser ni estar", "En presente, el hebreo **no usa** el verbo *ser* ni *estar*: *Aní Dan* = yo (soy) Dan; *Hen sham* = ellas (están) allá [^libro:p. 30]."),
  T(simple="Con eso ya podés armar diálogos: *—Mi atá? —Aní Dan.* (¿Quién sos? Soy Dan.) · *—Gam hen po? —Lo, hen sham.* (¿Ellas también están acá? No, están allá.) [^libro:p. 29-30]",
    detailed="Con eso ya podés armar diálogos completos. La pregunta se marca solo con la entonación (y el signo ?):\n\n- *—Mi atá? —Aní Dan.* (¿Quién sos? Soy Dan.)\n- *—Mi hem? —Hem Dan veRuti.* (¿Quiénes son? Son Dan y Ruti.)\n- *—Gam hen po? —Lo, hen sham.* (¿Ellas también están acá? No, están allá.)\n- *—Mi at? At Ruti? —Lo, aní lo Ruti, aní Rajel.* (¿Quién sos? ¿Sos Ruti? No, no soy Ruti, soy Raquel.) [^libro:p. 29-30]\n\nFijate que la negación es simplemente **לֹא** *lo* delante de lo que se niega."),
  TAB(["Hebreo", "Español"], [["מִי *mi*", "quién"], ["כֵּן *ken*", "sí"], ["לֹא *lo*", "no"], ["גַּם *gam*", "también"], ["פֹּה *po*", "acá"], ["שָׁם *sham*", "allá"], ["וְ־ *ve-*", "y"]], "Pequeño diccionario [^libro:p. 31-32]."),
  C("mistake", "*Atá* o *at*", "A una mujer se le dice **at** (אַתְּ), no *atá*. *Atá* es solo para un hombre."),
 ],
 "examples": [
  EX("Presentarse", "basic", "Traducí: *Yo soy Dan.*",
     [S("\"Yo\" = **אֲנִי** *aní*."), S("\"Soy\" no se dice en presente.", "El hebreo omite *ser/estar* en presente.", ["pronombres"]), S("Agregá el nombre: *Dan*.")], "אֲנִי דָּן · *Aní Dan.*"),
  EX("Elegir el género", "standard", "Traducí, hablándole a una mujer: *¿Tú eres Ruti?*",
     [S("\"Tú\" a una mujer = **אַתְּ** *at*.", "*Atá* sería para un hombre."), S("Sin verbo *ser*; la pregunta se marca con el signo ?.")], "אַתְּ רוּתִי? · *At Ruti?*"),
  EX("Negar y corregir", "exam", "Traducí: *—¿Vosotros sois Dan y Uri? —No, nosotros somos Iosi y Gadi.*",
     [S("\"Vosotros\" (hombres) = **אַתֶּם** *atem*; \"y\" = **וְ** pegada: *veUri*."), S("\"No\" = **לֹא** *lo*."), S("\"Nosotros\" = **אֲנַחְנוּ** *anajnu*; de nuevo sin verbo.")],
     "—אַתֶּם דָּן וְאוּרִי? —לֹא, אֲנַחְנוּ יוֹסִי וְגָדִי. · *—Atem Dan veUri? —Lo, anajnu Iosi veGadi.*"),
 ],
 "quiz": [
  MCQ("¿Cómo le decís *tú* a una mujer?", ["at", "atá", "atén", "hi"], 0, "**אַתְּ** *at* es *tú* femenino.",
      [None, "*Atá* es *tú* masculino.", "*Atén* es *vosotras*.", "*Hi* es *ella*."]),
  MCQ("*Hem* significa…", ["ellos", "ellas", "nosotros", "él"], 0, "**הֵם** *hem* = ellos; **הֵן** *hen* = ellas.",
      [None, "*Ellas* es *hen*.", "*Nosotros* es *anajnu*.", "*Él* es *hu*."]),
  TF("*Aní Ruti* es una frase completa y correcta.", True, "En presente no hace falta el verbo *ser*: *Aní Ruti* = Soy Ruti."),
  MCQ("¿Qué significa *Lo, hen sham*?", ["No, ellas están allá.", "No, ellos están acá.", "Sí, ellas están allá.", "No, él está allá."], 0,
      "*lo* = no; *hen* = ellas; *sham* = allá.", [None, "*Hen* es femenino y *sham* es allá, no acá.", "*Lo* es no, no sí.", "*Él* sería *hu*."]),
 ],
 "flashcards": [CARD("אֲנִי · אַתָּה · אַתְּ", "yo · tú (m.) · tú (f.)"), CARD("הוּא · הִיא", "él · ella"), CARD("אֲנַחְנוּ", "nosotros / nosotras"),
                CARD("אַתֶּם · אַתֶּן", "vosotros · vosotras"), CARD("הֵם · הֵן", "ellos · ellas")],
 "keyPoints": ["10 pronombres; *tú*, *vosotros* y *ellos* distinguen género.", "En presente no hay verbo *ser/estar*.", "*Lo* niega; *ken* afirma; *gam* = también."],
})

# ---------------------------------------------------------------- 3
topics.append({
 "id": "sustantivos", "title": "Sustantivos, demostrativos y el artículo", "minutes": 25, "uses": ["pronombres"],
 "summary": "Masculino o femenino, singular o plural; *ze, zot, éle*; el artículo *ha-* y la pregunta *¿de quién?*",
 "goals": ["Formar el femenino y el plural de un sustantivo", "Usar *ze / zot / éle*", "Agregar el artículo *ha-* y decir *de quién* es algo"],
 "blocks": [
  T(simple="Cada sustantivo es **masculino o femenino**, **singular o plural**. Muy a menudo el femenino termina en **־ָה** (*-á*) o en **ת**; el plural masculino en **־ִים** (*-im*) y el femenino en **־וֹת** (*-ot*) [^libro:p. 33].",
    detailed="Cada sustantivo es **masculino o femenino**, **singular o plural**. Las pistas más comunes: el femenino singular suele terminar en **־ָה** (*-á*) o en **ת**; el plural masculino termina en **־ִים** (*-im*) y el femenino en **־וֹת** (*-ot*). Ojo: hay muchas excepciones, que aparecen más adelante [^libro:p. 33].",
    eli5="Las palabras hebreas tienen \"colitas\": *-á* para una chica, *-im* para muchos chicos, *-ot* para muchas chicas."),
  TAB(["", "Singular", "Plural"],
      [["alumno", "תַּלְמִיד *talmid*", "תַּלְמִידִים *talmidim*"], ["alumna", "תַּלְמִידָה *talmidá*", "תַּלְמִידוֹת *talmidot*"],
       ["maestro", "מוֹרֶה *moré*", "מוֹרִים *morim*"], ["maestra", "מוֹרָה *morá*", "מוֹרוֹת *morot*"],
       ["amigo", "חָבֵר *javer*", "חֲבֵרִים *javerim*"], ["amiga", "חֲבֵרָה *javerá*", "חֲבֵרוֹת *javerot*"]],
      "Género y número [^libro:p. 33, 37]."),
  H("Este, esta, estos"),
  T(simple="**זֶה** *ze* = este/esto · **זֹאת** *zot* = esta · **אֵלֶּה** *éle* = estos/estas. Como no hay verbo *ser*, *Ze moré* ya significa \"Este es un maestro\" [^libro:p. 34-35]."),
  H("El artículo ha-"),
  T(simple="\"El, la, los, las\" es uno solo: **הַ־** *ha-*, pegado a la palabra: *hamorá* (la maestra), *hatalmidim* (los alumnos). No va delante de nombres propios [^libro:p. 35, 44].",
    detailed="\"El, la, los, las\" es uno solo para todos los géneros y números: **הַ־** *ha-*, pegado a la palabra: *hamits* (el jugo), *hamorá* (la maestra), *hatalmidim* (los alumnos). En hebreo no hay palabras de una sola letra: el artículo, la conjunción ו y las preposiciones de una letra **siempre se pegan** a la palabra que sigue [^libro:p. 35]. Los nombres propios no llevan artículo [^libro:p. 44]."),
  C("key", "*Shel*: de quién", "**שֶׁל** *shel* = de (pertenencia): *aba shel Ruti* = el papá de Ruti. Para preguntar: **שֶׁל מִי?** *Shel mi haséfer?* = ¿De quién es el libro? [^libro:p. 35, 39]"),
  TAB(["Hebreo", "Español"], [["אִישׁ / אֲנָשִׁים *ish / anashim*", "hombre / personas"], ["אִשָּׁה / נָשִׁים *ishá / nashim*", "mujer / mujeres"],
       ["יֶלֶד / יְלָדִים *iéled / ieladim*", "niño / niños"], ["יַלְדָּה / יְלָדוֹת *ialdá / ieladot*", "niña / niñas"], ["סֵפֶר / סְפָרִים *séfer / sfarim*", "libro / libros"], ["מָתַי? *matay?*", "¿cuándo?"]],
      "Pequeño diccionario: fijate que varios plurales son irregulares [^libro:p. 39-40]."),
  C("mistake", "Plurales que no siguen la regla", "*Ish* → *anashim* e *ishá* → *nashim* no siguen el patrón *-im / -ot*. Aprendelos de a pares."),
 ],
 "examples": [
  EX("Del singular al plural", "basic", "Pasá a plural: *talmidá tová*… mejor empecemos simple: *talmidá* (alumna).",
     [S("Es femenino (termina en *-á*), así que el plural lleva **־וֹת** *-ot*."), S("Sacá la *-á* y agregá *-ot*: *talmid* + *ot*.")], "תַּלְמִידוֹת · *talmidot*"),
  EX("Demostrativo + artículo + shel", "standard", "Traducí: *Esta es la maestra de los alumnos.*",
     [S("\"Esta es\" = **זֹאת** *zot* (sin verbo).", "*Zot* es la forma femenina; *morá* es femenino."),
      S("\"la maestra\" = *ha* + *morá* = **הַמּוֹרָה**."), S("\"de los alumnos\" = **שֶׁל הַתַּלְמִידִים** *shel hatalmidim*.")],
     "זֹאת הַמּוֹרָה שֶׁל הַתַּלְמִידִים · *Zot hamorá shel hatalmidim.*"),
  EX("Todo en plural", "exam", "Pasá a plural: *Ze hamoré shel hatalmid.* (Este es el maestro del alumno.)",
     [S("*Ze* (este) → **אֵלֶּה** *éle* (estos).", None, ["sustantivos"]), S("*hamoré* → *hamorim* (masculino: *-im*)."), S("*hatalmid* → *hatalmidim*."), S("*Shel* no cambia.")],
     "אֵלֶּה הַמּוֹרִים שֶׁל הַתַּלְמִידִים · *Éle hamorim shel hatalmidim.*"),
 ],
 "quiz": [
  MCQ("¿Cuál es el plural de *moré* (maestro)?", ["morim", "morot", "morá", "moreim"], 0, "Masculino plural: *-im* → *morim*.",
      [None, "*Morot* es *maestras*.", "*Morá* es *maestra*.", "La terminación es *-im*, pegada a la raíz: *morim*."]),
  MCQ("¿Cómo se dice *la alumna*?", ["hatalmidá", "ha talmidá (separado)", "talmidá ha", "shel talmidá"], 0,
      "El artículo **הַ־** se pega delante: *hatalmidá*.", [None, "En hebreo no hay palabras de una sola letra: *ha-* va pegado.", "El artículo va antes, no después.", "*Shel* significa *de*."]),
  MCQ("*Shel mi hasfarim?* significa…", ["¿De quién son los libros?", "¿Quién tiene libros?", "¿Dónde están los libros?", "¿Cuándo son los libros?"], 0,
      "*shel mi* = de quién; *hasfarim* = los libros.", [None, "*Tener* se ve más adelante, con otra estructura.", "*Dónde* es *eifo*.", "*Cuándo* es *matay*."]),
  TF("*Zot* se usa con sustantivos femeninos singulares.", True, "*Ze* masculino, *zot* femenino, *éle* plural."),
  MCQ("¿Cuál es el plural de *ishá* (mujer)?", ["nashim", "ishot", "ishim", "anashim"], 0, "Es irregular: *ishá* → *nashim*.",
      [None, "Sería la regla, pero *ishá* es irregular.", "*-im* es masculino, y además es irregular.", "*Anashim* es el plural de *ish* (personas)."], "medium"),
 ],
 "flashcards": [CARD("זֶה · זֹאת · אֵלֶּה", "este · esta · estos/estas"), CARD("הַ־", "el, la, los, las (pegado)"), CARD("שֶׁל מִי?", "¿de quién?"),
                CARD("אִישׁ → אֲנָשִׁים", "hombre → personas (irregular)"), CARD("אִשָּׁה → נָשִׁים", "mujer → mujeres (irregular)")],
 "keyPoints": ["Femenino: *-á* o *-t*; plural: *-im* (m.) / *-ot* (f.), con excepciones.", "*Ze / zot / éle* = este / esta / estos.", "*Ha-* es el único artículo y va pegado.", "*Shel* = de (pertenencia)."],
})

# ---------------------------------------------------------------- 4
topics.append({
 "id": "donde", "title": "¿De dónde? ¿Dónde?", "minutes": 20, "uses": ["sustantivos"],
 "summary": "*Meáin?* (¿de dónde?) con *mi-/me-*, y *Eifo?* (¿dónde?) con *be-/ba-*.",
 "goals": ["Preguntar y decir de dónde es alguien", "Elegir entre *mi-* y *me-*", "Decir dónde está algo con *be-* o *ba-*"],
 "blocks": [
  T(simple="**מֵאַיִן?** *Meáin?* = ¿De dónde? Se responde con **מִ־** *mi-* pegado al lugar: *Aní miLondon* = Soy de Londres [^libro:p. 41].",
    eli5="*Mi-* es como una flechita que sale de un lugar: *miParis* = viene de París."),
  C("pattern", "¿*Mi-* o *me-*?", "Se usa **מִ־** *mi-* delante de casi todas las letras, pero **מֵ־** *me-* delante de 5: **א ה ח ע ר**. Ejemplos: *miLondon*, pero *meAmérica*, *meHungaria*, *meJadera*, *meRusia* [^libro:p. 42].",
    glance="*mi-* en general; *me-* delante de א ה ח ע ר."),
  H("¿Dónde? En…"),
  T(simple="**אֵיפֹה?** *Eifo?* = ¿Dónde? Se responde con **בְּ־** *be-* (en): *Aní beLondon* = Estoy en Londres [^libro:p. 45].",
    detailed="**אֵיפֹה?** *Eifo?* = ¿Dónde? Se responde con **בְּ־** *be-* (en), pegado: *Aní beLondon* = Estoy en Londres. Cuando *be-* se junta con el artículo *ha-*, los dos se contraen en una sola letra: **בַּ־** *ba-*. Así, *be* + *habáit* = **בַּבַּיִת** *babáit* (en la casa) [^libro:p. 44].\n\nLos nombres propios no llevan artículo, así que dicen *be-*: *beTel-Aviv*, *beItalia*. Excepción: la Galilea y el Néguev sí llevan artículo, así que se dice *baGalil*, *baNégev* [^libro:p. 44, 49]."),
  TAB(["Preposición", "Sin artículo", "Con artículo"], [["en", "בְּ *be-*: *beTel-Aviv*", "בַּ *ba-*: *babáit*, *baotobús*"]], "La contracción *be* + *ha* = *ba* [^libro:p. 44]."),
  TAB(["Hebreo", "Español"], [["בַּיִת / בָּתִּים *báit / batim*", "casa / casas"], ["אוֹטוֹבּוּס *otobús*", "autobús"], ["טִיּוּל *tiul*", "paseo, excursión"],
       ["עַכְשָׁיו *ajshav*", "ahora"], ["עִם *im*", "con"], ["אוּנִיבֶרְסִיטָה *universita*", "universidad"]], "Pequeño diccionario [^libro:p. 44-45]."),
  C("note", "Siempre pegadas", "Las preposiciones de una letra (*mi-*, *be-*) se escriben pegadas al nombre que sigue [^libro:p. 42]."),
 ],
 "examples": [
  EX("¿Mi- o me-?", "basic", "Completá: *Hen ___Ostralia* (Ellas son de Australia).",
     [S("*Ostralia* empieza con **א**.", "En hebreo: אוֹסְטְרַלְיָה."), S("Delante de א se usa **מֵ־** *me-*.", None, ["donde"])], "*Hen meOstralia.*"),
  EX("Be- o ba-", "standard", "Traducí: *Ellos están en la casa con amigos.*",
     [S("\"Ellos\" = *hem*; sin verbo *estar*."), S("\"en la casa\" = *be* + *ha* + *báit* → contracción **בַּבַּיִת** *babáit*.", "*Be* + artículo se funde en *ba-*."),
      S("\"con amigos\" = *im javerim*.")], "הֵם בַּבַּיִת עִם חֲבֵרִים · *Hem babáit im javerim.*"),
  EX("Diálogo completo", "exam", "Traducí: *—¿De dónde eres tú (f.)? —Yo soy de Tel-Aviv, pero ahora estoy en Haifa.*",
     [S("\"¿De dónde eres tú (f.)?\" = *Meáin at?*"), S("\"de Tel-Aviv\": ת no está entre א ה ח ע ר → *miTel-Aviv*."),
      S("\"pero\" = *aval*; \"ahora\" = *ajshav*."), S("\"en Haifa\" (nombre propio, sin artículo) = *beJeifa*.")],
     "*—Meáin at? —Aní miTel-Aviv, aval ajshav aní beJeifa.*"),
 ],
 "quiz": [
  MCQ("¿Cómo se dice *de Rusia*?", ["meRusia", "miRusia", "beRusia", "baRusia"], 0, "Rusia empieza con ר, una de las 5 letras que piden *me-*.",
      [None, "Delante de ר va *me-*, no *mi-*.", "*Be-* significa *en*.", "*Ba-* es *en el/la*."], "medium"),
  MCQ("*Babáit* significa…", ["en la casa", "de la casa", "a la casa", "la casa"], 0, "*be* + *ha* + *báit* = *babáit*.",
      [None, "*De* sería *mi-/me-*.", "*A* se ve en el capítulo de verbos (*la-*).", "*La casa* es *habáit*."]),
  TF("Se dice *baTel-Aviv*.", False, "Los nombres propios no llevan artículo: *beTel-Aviv*."),
  MCQ("¿Qué pregunta se responde con *Aní miParis*?", ["Meáin atá?", "Eifo atá?", "Mi atá?", "Matay?"], 0, "*Mi-* responde a *¿de dónde?* (*meáin*).",
      [None, "*Eifo* pregunta dónde estás; se responde con *be-*.", "*Mi atá* pregunta quién sos.", "*Matay* pregunta cuándo."]),
 ],
 "flashcards": [CARD("מֵאַיִן?", "¿de dónde?"), CARD("אֵיפֹה?", "¿dónde?"), CARD("מִ־ / מֵ־", "de; *me-* delante de א ה ח ע ר"), CARD("בְּ־ / בַּ־", "en / en el, en la")],
 "keyPoints": ["*Meáin?* → *mi-* / *me-* (delante de א ה ח ע ר).", "*Eifo?* → *be-*; con artículo, *ba-*.", "Nombres propios sin artículo, salvo *haGalil* y *haNégev*."],
})

# ---------------------------------------------------------------- 5
topics.append({
 "id": "hay", "title": "Hay · No hay", "minutes": 15, "uses": ["donde"],
 "summary": "*Iesh* (hay) y *ein* (no hay): dos palabras que no cambian nunca.",
 "goals": ["Decir qué hay y qué no hay en un lugar", "Combinar *iesh / ein* con *be- / ba-*"],
 "blocks": [
  T(simple="**יֵשׁ** *iesh* = hay · **אֵין** *ein* = no hay. Se usan en presente y **no cambian** con el género ni el número [^libro:p. 47].",
    eli5="*Iesh* es un pulgar arriba (¡hay!) y *ein* un pulgar abajo (no hay). Sirven para todo, sin cambiar nunca."),
  TAB(["Hebreo", "Español"], [["יֵשׁ גְּלִידָה בַּבַּיִת *Iesh glida babáit.*", "Hay helado en la casa."], ["יֵשׁ אֲנָשִׁים בָּאוֹטוֹבּוּס *Iesh anashim baotobús.*", "Hay gente en el autobús."],
       ["אֵין טֶלֶוִיזְיָה בַּבַּיִת *Ein televizia babáit.*", "No hay televisión en la casa."], ["אֵין יְלָדִים בָּאוֹטוֹבּוּס *Ein ieladim baotobús.*", "No hay niños en el autobús."]], "Afirmativo y negativo [^libro:p. 47]."),
  C("tip", "*Babáit* = en casa", "*Babáit* también quiere decir \"en casa\", la casa donde vivimos [^libro:p. 47]."),
  T(simple="Para preguntar qué más hay: **מָה עוֹד יֵשׁ?** *Ma od iesh?* · *Iesh harbé sfarim babáit* = Hay muchos libros en la casa [^libro:p. 47].",
    detailed="Para preguntar, se usa la misma frase con signo de pregunta (*Iesh léjem babáit?* = ¿Hay pan en casa?) o con *ma*: **מָה עוֹד יֵשׁ?** *Ma od iesh babáit?* = ¿Qué más hay en la casa? Para contrastar se usa **אֲבָל** *aval* (pero): *Ein léjem babáit, aval iesh léjem basupermarket* = No hay pan en casa, pero hay en el supermercado [^libro:p. 47-48]."),
  TAB(["Hebreo", "Español"], [["הַרְבֵּה *harbé*", "mucho"], ["אֲבָל *aval*", "pero"], ["סֻכָּר *sucar*", "azúcar"], ["חָלָב *jalav*", "leche"], ["לֶחֶם *léjem*", "pan"], ["עוֹד *od*", "más, todavía"]], "Pequeño diccionario [^libro:p. 44-45]."),
 ],
 "examples": [
  EX("Afirmar", "basic", "Traducí: *Hay azúcar en el café.*", [S("\"Hay\" = **יֵשׁ** *iesh*."), S("\"en el café\" = *ba* + *café* = *bacafé*.", None, ["donde"])], "*Iesh sucar bacafé.*"),
  EX("Negar y contrastar", "standard", "Traducí: *No hay pan en casa, pero hay pan en el supermercado.*",
     [S("\"No hay\" = **אֵין** *ein*."), S("\"en casa\" = *babáit*."), S("\"pero\" = *aval*; \"en el supermercado\" = *basupermarket*.")], "*Ein léjem babáit, aval iesh léjem basupermarket.*"),
  EX("Contar tu casa", "exam", "Traducí: *En la casa hay muchos libros, pero no hay teléfono y no hay televisión.*",
     [S("Empezá por el lugar: *Babáit*."), S("\"hay muchos libros\" = *iesh harbé sfarim*.", "*Harbé* va delante del sustantivo."),
      S("\"pero no hay teléfono\" = *aval ein telefón*."), S("\"y no hay televisión\" = *veein televizia* (ו pegada).")],
     "*Babáit iesh harbé sfarim, aval ein telefón veein televizia.*"),
 ],
 "quiz": [
  MCQ("*Ein glida bacafeteria* significa…", ["No hay helado en la cafetería.", "Hay helado en la cafetería.", "¿Hay helado en la cafetería?", "El helado es de la cafetería."], 0,
      "*Ein* = no hay.", [None, "*Hay* sería *iesh*.", "La frase no tiene signo de pregunta.", "*De* sería *shel* o *mi-*."]),
  TF("*Iesh* cambia a *ieshá* con sustantivos femeninos.", False, "*Iesh* y *ein* no cambian nunca."),
  MCQ("¿Cómo se dice *¿Qué más hay?*", ["Ma od iesh?", "Mi od iesh?", "Eifo iesh?", "Ma ein?"], 0, "*Ma* = qué; *od* = más.",
      [None, "*Mi* significa *quién*.", "*Eifo* significa *dónde*.", "*Ein* es *no hay*."]),
 ],
 "flashcards": [CARD("יֵשׁ", "hay"), CARD("אֵין", "no hay"), CARD("מָה עוֹד יֵשׁ?", "¿qué más hay?"), CARD("אֲבָל", "pero")],
 "keyPoints": ["*Iesh* = hay; *ein* = no hay; no cambian.", "Se combinan con *be-/ba-* para decir dónde.", "*Aval* = pero; *harbé* = mucho."],
})

# ---------------------------------------------------------------- 6
ADJ = [("bueno", "טוֹב טוֹבָה טוֹבִים טוֹבוֹת", "tov, tová, tovim, tovot"), ("lindo", "יָפֶה יָפָה יָפִים יָפוֹת", "iafé, iafá, iafim, iafot"),
       ("grande", "גָּדוֹל גְּדוֹלָה גְּדוֹלִים גְּדוֹלוֹת", "gadol, gdolá, gdolim, gdolot"), ("pequeño", "קָטָן קְטַנָּה קְטַנִּים קְטַנּוֹת", "catán, ctaná, ctanim, ctanot"),
       ("frío", "קַר קָרָה קָרִים קָרוֹת", "car, cará, carim, carot"), ("caliente", "חַם חַמָּה חַמִּים חַמּוֹת", "jam, jamá, jamim, jamot"),
       ("nuevo", "חָדָשׁ חֲדָשָׁה חֲדָשִׁים חֲדָשׁוֹת", "jadash, jadashá, jadashim, jadashot"), ("viejo (cosa)", "יָשָׁן יְשָׁנָה יְשָׁנִים יְשָׁנוֹת", "iashán, ieshaná, ieshanim, ieshanot"),
       ("joven", "צָעִיר צְעִירָה צְעִירִים צְעִירוֹת", "tsair, tseirá, tseirim, tseirot"), ("anciano", "זָקֵן זְקֵנָה זְקֵנִים זְקֵנוֹת", "zakén, zkená, zkenim, zkenot"),
       ("simpático", "נֶחְמָד נֶחְמָדָה נֶחְמָדִים נֶחְמָדוֹת", "nejmad, nejmadá, nejmadim, nejmadot"), ("importante", "חָשׁוּב חֲשׁוּבָה חֲשׁוּבִים חֲשׁוּבוֹת", "jashuv, jashuvá, jashuvim, jashuvot"),
       ("interesante", "מְעַנְיֵן מְעַנְיֶנֶת מְעַנְיְנִים מְעַנְיְנוֹת", "meanién, meaniénet, meanienim, meanienot"), ("especial", "מְיֻחָד מְיֻחֶדֶת מְיֻחָדִים מְיֻחָדוֹת", "meiujad, meiujédet, meiujadim, meiujadot")]
topics.append({
 "id": "adjetivos", "title": "Los adjetivos", "minutes": 25, "uses": ["sustantivos"],
 "summary": "El adjetivo va después del sustantivo, concuerda en género y número, y a veces lleva su propio *ha-*.",
 "goals": ["Concordar un adjetivo en sus 4 formas", "Distinguir *talmid tov* (un alumno bueno) de *hatalmid hatov* (el alumno bueno) y *hatalmid tov* (el alumno es bueno)"],
 "blocks": [
  T(simple="El adjetivo **concuerda** con el sustantivo en género y número, igual que en español, y va **siempre después** de él: *talmid tov, talmidá tová, talmidim tovim, talmidot tovot* [^libro:p. 52].",
    eli5="El adjetivo es como la sombra del sustantivo: lo sigue siempre por detrás y se viste igual (chico o chica, uno o muchos)."),
  TAB(["Español", "Hebreo (m. · f. · m. pl. · f. pl.)", "Pronunciación"], [[a, h, t] for a, h, t in ADJ], "Los adjetivos del capítulo en sus 4 formas [^libro:p. 51-55]."),
  C("pattern", "Adjetivos en *-et*", "Algunos femeninos terminan en **־ֶת** *-et* en vez de *-á*: *meanién → meaniénet*, *meiujad → meiujédet* [^libro:p. 55]."),
  C("key", "Concordancia con plurales raros", "Si un sustantivo tiene un plural irregular, el adjetivo igual sigue la regla de su género: *rejov catán → rejovot ctanim* (calle es masculino), *ishá iafá → nashim iafot* (mujer es femenino) [^libro:p. 56-57]."),
  H("Tres frases que se parecen"),
  T(simple="- *talmid tov* = un alumno bueno\n- *hatalmid tov* = **el alumno es bueno** (el adjetivo es el predicado, sin *ha-*)\n- *hatalmid hatov* = **el alumno bueno** (el adjetivo lleva *ha-* también) [^libro:p. 57-58]",
    detailed="La presencia o ausencia de *ha-* en el adjetivo cambia todo:\n\n- *talmid tov* = un alumno bueno (frase nominal indefinida).\n- *hatalmid tov* = **el alumno es bueno**. Como no hay verbo *ser*, el adjetivo sin artículo después de un sustantivo definido funciona como predicado.\n- *hatalmid hatov* = **el alumno bueno**. Cuando el adjetivo describe a un sustantivo definido, lleva **también** el artículo: *habáit hacatán iafé* = la casa pequeña es linda (literalmente \"la casa la pequeña linda\") [^libro:p. 57-58].\n\nCon pronombres o nombres propios: *Hu iéled tov* = Él es un niño bueno; *Janá morá tová* = Ana es una buena maestra [^libro:p. 52]."),
  C("mistake", "El artículo en el adjetivo", "*Haiéled tov* no es \"el niño bueno\" sino \"el niño **es** bueno\". Para \"el niño bueno\" decí *haiéled hatov*."),
 ],
 "examples": [
  EX("Concordar", "basic", "Traducí: *niñas simpáticas*.", [S("*niñas* = *ieladot* (femenino plural)."), S("El adjetivo va detrás, en femenino plural: *nejmadot*.")], "*ieladot nejmadot*"),
  EX("Predicado o atributo", "standard", "Traducí: *La vivienda nueva es linda.*",
     [S("\"La vivienda\" = *hadirá*."), S("\"nueva\" describe a un sustantivo definido → lleva *ha-*: *hajadashá*.", None, ["adjetivos"]),
      S("\"es linda\" = predicado, sin artículo ni verbo: *iafá*.")], "*Hadirá hajadashá iafá.*"),
  EX("Plural irregular", "exam", "Pasá a plural: *rejov catán* (calle pequeña) y *milá tová* (palabra buena).",
     [S("*rejov* → *rejovot* (plural en *-ot*, pero sigue siendo masculino).", None, ["sustantivos"]), S("El adjetivo usa la regla masculina: *ctanim*."),
      S("*milá* → *milim* (plural en *-im*, pero femenino); el adjetivo usa *-ot*: *tovot*.")], "*rejovot ctanim* · *milim tovot*"),
 ],
 "quiz": [
  MCQ("¿Cuál es correcto para *alumnas buenas*?", ["talmidot tovot", "tovot talmidot", "talmidot tovim", "talmidot tová"], 0, "Va detrás y concuerda: femenino plural *tovot*.",
      [None, "El adjetivo va **después** del sustantivo.", "*Tovim* es masculino plural.", "*Tová* es singular."]),
  MCQ("*Hasefer hajadash* significa…", ["el libro nuevo", "el libro es nuevo", "un libro nuevo", "los libros nuevos"], 0, "Los dos llevan *ha-*: es atributo, no predicado.",
      [None, "Para *es nuevo* el adjetivo iría sin *ha-*: *haséfer jadash*.", "*Un libro nuevo* sería *séfer jadash*.", "Está en singular."], "medium"),
  MCQ("Femenino de *meanién* (interesante):", ["meaniénet", "meaniená", "meanienot", "meanienim"], 0, "Es de los adjetivos en *-et*.",
      [None, "Este adjetivo forma el femenino en *-et*, no en *-á*.", "*Meanienot* es plural femenino.", "*Meanienim* es plural masculino."]),
  MCQ("Plural de *ishá iafá*:", ["nashim iafot", "nashim iafim", "ishot iafot", "anashim iafim"], 0, "*Nashim* es femenino aunque termine en *-im*; el adjetivo va en *-ot*.",
      [None, "El adjetivo sigue el género (femenino), no la terminación.", "El plural de *ishá* es *nashim*.", "*Anashim* es personas/hombres."], "hard"),
 ],
 "flashcards": [CARD("טוֹב · טוֹבָה", "bueno · buena"), CARD("גָּדוֹל · קָטָן", "grande · pequeño"), CARD("חָדָשׁ · יָשָׁן", "nuevo · viejo"),
                CARD("הַתַּלְמִיד טוֹב", "el alumno **es** bueno"), CARD("הַתַּלְמִיד הַטּוֹב", "el alumno bueno")],
 "keyPoints": ["El adjetivo va detrás y concuerda en género y número.", "Con sustantivo definido, el adjetivo atributo también lleva *ha-*.", "Sin *ha-*, el adjetivo es el predicado (\"es…\").", "Los plurales irregulares no cambian el género del adjetivo."],
})

# ---------------------------------------------------------------- verbos
def V(es, inf, infT, f): return {"es": es, "inf": inf, "infT": infT, "f": f}
G1 = [V("vivir", "לָגוּר", "lagur", [["גָּר", "gar"], ["גָּרָה", "gará"], ["גָּרִים", "garim"], ["גָּרוֹת", "garot"]]),
      V("venir", "לָבוֹא", "lavó", [["בָּא", "ba"], ["בָּאָה", "baá"], ["בָּאִים", "baim"], ["בָּאוֹת", "baot"]]),
      V("levantarse", "לָקוּם", "lacum", [["קָם", "cam"], ["קָמָה", "camá"], ["קָמִים", "camim"], ["קָמוֹת", "camot"]]),
      V("correr", "לָרוּץ", "larúts", [["רָץ", "rats"], ["רָצָה", "ratsá"], ["רָצִים", "ratsim"], ["רָצוֹת", "ratsot"]]),
      V("cantar", "לָשִׁיר", "lashir", [["שָׁר", "shar"], ["שָׁרָה", "shará"], ["שָׁרִים", "sharim"], ["שָׁרוֹת", "sharot"]]),
      V("poner", "לָשִׂים", "lasim", [["שָׂם", "sam"], ["שָׂמָה", "samá"], ["שָׂמִים", "samim"], ["שָׂמוֹת", "samot"]])]
G2 = [V("caminar, ir", "לָלֶכֶת", "laléjet", [["הוֹלֵךְ", "holej"], ["הוֹלֶכֶת", "holéjet"], ["הוֹלְכִים", "holjim"], ["הוֹלְכוֹת", "holjot"]]),
      V("escribir", "לִכְתֹּב", "lijtov", [["כּוֹתֵב", "cotev"], ["כּוֹתֶבֶת", "cotévet"], ["כּוֹתְבִים", "cotvim"], ["כּוֹתְבוֹת", "cotvot"]]),
      V("estudiar", "לִלְמֹד", "lilmod", [["לוֹמֵד", "lomed"], ["לוֹמֶדֶת", "lomédet"], ["לוֹמְדִים", "lomdim"], ["לוֹמְדוֹת", "lomdot"]]),
      V("trabajar", "לַעֲבֹד", "laavod", [["עוֹבֵד", "oved"], ["עוֹבֶדֶת", "ovédet"], ["עוֹבְדִים", "ovdim"], ["עוֹבְדוֹת", "ovdot"]]),
      V("decir", "לוֹמַר", "lomar", [["אוֹמֵר", "omer"], ["אוֹמֶרֶת", "oméret"], ["אוֹמְרִים", "omrim"], ["אוֹמְרוֹת", "omrot"]]),
      V("comer", "לֶאֱכֹל", "leejol", [["אוֹכֵל", "ojel"], ["אוֹכֶלֶת", "ojélet"], ["אוֹכְלִים", "ojlim"], ["אוֹכְלוֹת", "ojlot"]]),
      V("leer", "לִקְרֹא", "licró", [["קוֹרֵא", "coré"], ["קוֹרֵאת", "coret"], ["קוֹרְאִים", "cor'im"], ["קוֹרְאוֹת", "cor'ot"]]),
      V("amar, gustar", "לֶאֱהֹב", "leehov", [["אוֹהֵב", "ohev"], ["אוֹהֶבֶת", "ohévet"], ["אוֹהֲבִים", "ohavim"], ["אוֹהֲבוֹת", "ohavot"]]),
      V("escuchar", "לִשְׁמֹעַ", "lishmóa", [["שׁוֹמֵעַ", "shoméa"], ["שׁוֹמַעַת", "shomáat"], ["שׁוֹמְעִים", "shom'im"], ["שׁוֹמְעוֹת", "shom'ot"]]),
      V("saber", "לָדַעַת", "ladáat", [["יוֹדֵעַ", "iodéa"], ["יוֹדַעַת", "iodáat"], ["יוֹדְעִים", "iod'im"], ["יוֹדְעוֹת", "iod'ot"]])]
G3 = [V("querer", "לִרְצוֹת", "lirtsot", [["רוֹצֶה", "rotsé"], ["רוֹצָה", "rotsá"], ["רוֹצִים", "rotsim"], ["רוֹצוֹת", "rotsot"]]),
      V("beber", "לִשְׁתּוֹת", "lishtot", [["שׁוֹתֶה", "shoté"], ["שׁוֹתָה", "shotá"], ["שׁוֹתִים", "shotim"], ["שׁוֹתוֹת", "shotot"]]),
      V("comprar", "לִקְנוֹת", "licnot", [["קוֹנֶה", "coné"], ["קוֹנָה", "coná"], ["קוֹנִים", "conim"], ["קוֹנוֹת", "conot"]]),
      V("ver", "לִרְאוֹת", "lir'ot", [["רוֹאֶה", "ro'é"], ["רוֹאָה", "ro'á"], ["רוֹאִים", "ro'im"], ["רוֹאוֹת", "ro'ot"]]),
      V("construir", "לִבְנוֹת", "livnot", [["בּוֹנֶה", "boné"], ["בּוֹנָה", "boná"], ["בּוֹנִים", "bonim"], ["בּוֹנוֹת", "bonot"]]),
      V("hacer", "לַעֲשׂוֹת", "laasot", [["עוֹשֶׂה", "osé"], ["עוֹשָׂה", "osá"], ["עוֹשִׂים", "osim"], ["עוֹשׂוֹת", "osot"]]),
      V("subir", "לַעֲלוֹת", "laalot", [["עוֹלֶה", "olé"], ["עוֹלָה", "olá"], ["עוֹלִים", "olim"], ["עוֹלוֹת", "olot"]]),
      V("responder", "לַעֲנוֹת", "laanot", [["עוֹנֶה", "oné"], ["עוֹנָה", "oná"], ["עוֹנִים", "onim"], ["עוֹנוֹת", "onot"]])]
def vtable(G, cap):
    return TAB(["Verbo", "Infinitivo", "m. sing.", "f. sing.", "m. pl.", "f. pl."],
               [[v["es"], f"{v['inf']} *{v['infT']}*"] + [f"{h} *{t}*" for h, t in v["f"]] for v in G], cap)
def conj(G, title, cap): return {"type": "widget", "widget": "conjugador", "title": title, "props": {"verbs": G}, "caption": cap}

# ---------------------------------------------------------------- 7
topics.append({
 "id": "verbos-1", "title": "El presente: primer grupo de verbos", "minutes": 25, "uses": ["pronombres", "donde"],
 "summary": "La raíz de tres letras, las 4 formas del presente, y los verbos que pierden su letra del medio. Más: *¿A dónde? A…*",
 "goals": ["Explicar qué es la raíz (*shoresh*)", "Conjugar en presente los verbos del primer grupo", "Usar *le-/la-* y *leán?* con verbos de movimiento"],
 "blocks": [
  T(simple="Casi toda palabra hebrea se arma sobre una **raíz** (*shoresh*, שֹׁרֶשׁ) de **tres letras**. Al conjugar, se le agregan prefijos y sufijos [^libro:p. 60].",
    detailed="Casi toda palabra hebrea se arma sobre una **raíz** (*shoresh*, שֹׁרֶשׁ) de **tres letras**; las de cuatro son pocas. Al conjugar se agregan prefijos y sufijos a la raíz. El verbo tiene solo **3 tiempos**: presente, pasado y futuro, sin tiempos compuestos. Los verbos se agrupan según la composición de su raíz [^libro:p. 60].",
    eli5="La raíz es como un juego de tres bloques de Lego. Con los mismos tres bloques armás *alumno*, *estudiar* y *Talmud*: cambian las piezas que les agregás alrededor."),
  C("key", "El presente tiene solo 4 formas", "Masculino singular, femenino singular, masculino plural y femenino plural. La persona la dice el pronombre: *aní gar*, *atá gar*, *hu gar* (yo vivo, tú vives, él vive) [^libro:p. 60]."),
  T(simple="El **primer grupo** tiene **ו** o **י** como letra del medio de la raíz, y en presente **esa letra desaparece**: raíz ג־ו־ר → *gar* (vive) [^libro:p. 60-61].",
    detailed="El **primer grupo** tiene **ו** (vav) o **י** (yod) como letra del medio de la raíz. En presente y pasado **esa letra desaparece**: raíz ג־ו־ר → infinitivo *lagur*, presente *gar, gará, garim, garot*; raíz שׂ־י־ם → *lasim*, presente *sam, samá, samim, samot* [^libro:p. 60-62]. Las terminaciones son las mismas de los sustantivos y adjetivos: nada, *-á*, *-im*, *-ot*."),
  vtable(G1, "Primer grupo en presente [^libro:p. 61-62]."),
  conj(G1, "Conjugador: primer grupo", "Elegí un verbo, tocá cada forma (si tu navegador tiene voz en hebreo, la escuchás) y respondé la práctica de abajo."),
  C("tip", "Expresión", "**לָשִׂים לֵב** *lasim lev* = prestar atención (literalmente, \"poner corazón\") [^libro:p. 62]. Y **!זֶה יוֹם וָלַיְלָה** *Ze iom valaila!* = ¡Es el día y la noche! (¡qué diferencia!) [^libro:p. 65]."),
  H("¿A dónde? A…"),
  T(simple="**לְאָן?** *Leán?* = ¿A dónde? Se responde con **לְ־** *le-* (a), y con artículo **לַ־** *la-*: *Labáit* = a la casa; *Lajaverim* = a los amigos [^libro:p. 66].",
    detailed="**לְאָן?** *Leán?* = ¿A dónde? Se responde con **לְ־** *le-* (a, hacia), y con artículo se contrae en **לַ־** *la-*, igual que *be-* → *ba-*: *Labáit* (a la casa), *Labanc* (al banco), *Launiversita* (a la universidad) [^libro:p. 66].\n\n**Estático o dinámico.** *Be-* (en) es estática y va con verbos como *gar* (vivir). *Mi-* (de) y *le-* (a) son dinámicas y van con verbos de movimiento como *ba* (venir) [^libro:p. 65-66].", ),
  C("pattern", "Elegí la preposición por el verbo", "Verbo quieto (*gar*, vivir) → **be-**. Verbo de movimiento (*ba*, venir; *holej*, ir) → **mi-** (desde) o **le-** (hacia) [^libro:p. 65-66].", glance="Quieto → *be-*; movimiento → *mi-* / *le-*."),
 ],
 "examples": [
  EX("Conjugar", "basic", "Traducí: *Ruti vive en Tel-Aviv.*", [S("Ruti es femenino singular → *gará*.", None, ["verbos-1"]), S("\"en Tel-Aviv\" = *beTel-Aviv*.", None, ["donde"])], "*Ruti gará beTel-Aviv.*"),
  EX("Plural y movimiento", "standard", "Traducí: *Nosotras venimos de Haifa.*",
     [S("\"Nosotras\" = *anajnu*; femenino plural → *baot*."), S("Venir es dinámico; \"de\" = *mi-*: *miJeifa*.", "Haifa en hebreo empieza con ח; mirá el dato abajo.")],
     "*Anajnu baot meJeifa.* (חֵיפָה empieza con ח, así que lleva *me-*)"),
  EX("Elegí todo", "exam", "Traducí: *—¿Dónde vives tú (m.)? —Yo vivo en Israel. —¿Y adónde corres ahora? —Al banco.*",
     [S("*Eifo atá gar?*", "*Gar* es estático: la pregunta es *eifo*."), S("*Aní gar beIsrael.*"), S("*Ulean atá rats ajshav?* (*u-* es \"y\" delante de ל)", "Correr es movimiento: la pregunta es *leán*."),
      S("*Labanc.* (*le* + *ha* + *banc*)")], "*—Eifo atá gar? —Aní gar beIsrael. —Uleán atá rats ajshav? —Labanc.*"),
 ],
 "quiz": [
  MCQ("Forma de *lagur* para *hen* (ellas):", ["garot", "garim", "gará", "gar"], 0, "Femenino plural → *-ot*.",
      [None, "*Garim* es masculino plural.", "*Gará* es femenino singular.", "*Gar* es masculino singular."]),
  MCQ("¿Qué letra desaparece en el presente de *lagur*?", ["ו (la del medio)", "ג (la primera)", "ר (la última)", "Ninguna"], 0, "En el primer grupo se pierde la letra del medio, ו o י.",
      [None, "La primera queda: *gar*.", "La última queda: *gar*.", "Sí se pierde: ג־ו־ר → *gar*."]),
  MCQ("*Leán atem holjim?* pregunta…", ["¿A dónde vais?", "¿Dónde estáis?", "¿De dónde venís?", "¿Cuándo vais?"], 0, "*Leán* = a dónde.",
      [None, "*Dónde* es *eifo*.", "*De dónde* es *meáin*.", "*Cuándo* es *matay*."]),
  TF("El presente hebreo tiene una forma distinta para cada persona (yo, tú, él…).", False, "Tiene 4 formas (género y número); la persona la indica el pronombre."),
 ],
 "flashcards": [CARD("שֹׁרֶשׁ", "raíz (3 letras)"), CARD("גָּר · גָּרָה · גָּרִים · גָּרוֹת", "vivir en presente"), CARD("לְאָן?", "¿a dónde?"), CARD("לָשִׂים לֵב", "prestar atención")],
 "keyPoints": ["Raíz de 3 letras; presente de 4 formas.", "Primer grupo: la ו/י del medio desaparece (*gar*, *sam*).", "*Le-/la-* = a; *leán?* = ¿a dónde?", "Verbos quietos → *be-*; de movimiento → *mi-*/*le-*."],
})

# ---------------------------------------------------------------- 8
topics.append({
 "id": "verbos-2", "title": "El presente: segundo grupo y el relativo *she-*", "minutes": 25, "uses": ["verbos-1"],
 "summary": "El grupo más grande: *holej, cotev, lomed, oved*… con la O después de la primera letra. Más: *she-* (que) y la *-a* de dirección.",
 "goals": ["Conjugar el segundo grupo en presente", "Formar infinitivos con *lee-* y *laa-*", "Unir frases con *she-* (que)"],
 "blocks": [
  T(simple="En el **segundo grupo** aparece una **O** después de la primera letra de la raíz: raíz כ־ת־ב → *cotev*, *cotévet*, *cotvim*, *cotvot* (escribe/n) [^libro:p. 67].",
    eli5="Este grupo tiene una \"o\" que siempre aparece en el mismo lugar, como una marca de familia: *cOtev*, *lOmed*, *Oved*."),
  vtable(G2, "Segundo grupo en presente [^libro:p. 67-68]."),
  conj(G2, "Conjugador: segundo grupo", "Compará la columna masculina y la femenina: casi siempre el femenino singular termina en *-et*."),
  C("key", "Una raíz, muchas palabras", "*Lomed* (estudia), *talmid* (alumno) y *Talmud* salen de la misma raíz ל־מ־ד [^libro:p. 67]. *Mijtav* (carta) sale de כ־ת־ב, como *lijtov* (escribir) [^libro:p. 70]."),
  C("pattern", "Infinitivos con *lee-* y *laa-*", "Si la raíz empieza con **א**, el infinitivo empieza con *lee-*: *leejol*, *leehov*. Si empieza con **ע**, con *laa-*: *laavod* [^libro:p. 68]. *Lomar* (decir) es una excepción [^libro:p. 67].", glance="Raíz con א → *lee-*; con ע → *laa-*."),
  H("El relativo she-"),
  T(simple="**שֶׁ־** *she-* = que, pegado a la palabra siguiente: *Aní iodáat sheajshav bóker* = Sé que ahora es la mañana · *Hu haish sheoved babanc* = Es el hombre que trabaja en el banco [^libro:p. 72].",
    detailed="**שֶׁ־** *she-* = que, pegado a la palabra siguiente, como todas las partículas de una letra:\n\n- *Aní iodáat sheajshav bóker* = Sé que ahora es la mañana.\n- *Hu haish sheoved babanc* = Es el hombre que trabaja en el banco.\n- *Iesh anashim shesharim babáit* = Hay gente que canta en la casa.\n\nCon **מִי** forma *mi she-* = quien, el que: *Mi shegar beEilat holej laiam* = Quien vive en Eilat va al mar; *Mi sheoved beérev shabat ojel beshabat* = El que trabaja en la víspera del sábado come en sábado (expresión tradicional) [^libro:p. 72-73]."),
  C("tip", "La *-a* de dirección", "Una **ה** al final puede indicar hacia dónde, como *le-*: *Aní holej habáita* = Voy a casa [^libro:p. 70]."),
  TAB(["Hebreo", "Español"], [["אוּלַי *ulay*", "quizá"], ["הַבַּיְתָה *habáita*", "a casa"], ["עִיר / עָרִים *ir / arim*", "ciudad / ciudades"], ["הַיּוֹם *haiom*", "hoy"], ["מִכְתָּב *mijtav*", "carta"], ["שָׂפָה *safá*", "idioma"], ["עִבְרִית *ivrit*", "hebreo"], ["סְפָרַדִּית *sefaradit*", "español"]], "Pequeño diccionario [^libro:p. 69-70]."),
 ],
 "examples": [
  EX("Conjugar", "basic", "Traducí: *Ella escribe una carta.*", [S("*Ella* = *hi*; femenino singular de *cotev* → *cotévet*."), S("\"una carta\" = *mijtav* (no hay artículo indefinido).")], "*Hi cotévet mijtav.*"),
  EX("Infinitivo con ע", "standard", "¿Cómo es el infinitivo de la raíz ע־ב־ד (trabajar) y por qué?",
     [S("La raíz empieza con **ע**.", None, ["verbos-2"]), S("Con ע inicial, el infinitivo empieza con *laa-*: *laavod*.")], "*laavod* (לַעֲבֹד)"),
  EX("Unir con she-", "exam", "Traducí: *Él es el alumno que estudia hebreo y que ama leer.*",
     [S("\"Él es el alumno\" = *Hu hatalmid*."), S("\"que estudia hebreo\" = *shelomed ivrit*.", "*She-* se pega al verbo."),
      S("\"y que ama leer\" = *veohev licró*… pero hace falta repetir *she-*: *vesheohev licró*.", "Infinitivo después de *ohev*, como en español.")],
     "*Hu hatalmid shelomed ivrit vesheohev licró.*"),
 ],
 "quiz": [
  MCQ("Femenino singular de *cotev*:", ["cotévet", "cotvá", "cotvot", "cotvim"], 0, "El femenino singular del segundo grupo suele terminar en *-et*.",
      [None, "Este grupo hace el femenino en *-et*, no en *-á*.", "*Cotvot* es femenino plural.", "*Cotvim* es masculino plural."]),
  MCQ("Infinitivo de *ojel* (come):", ["leejol", "laajol", "lijol", "lojel"], 0, "Raíz con **א** → *lee-*.",
      [None, "*Laa-* es para raíces con ע.", "Falta el prefijo *lee-*.", "Mezcla el presente con el infinitivo."], "medium"),
  MCQ("*Mi shegar beEilat holej laiam* significa…", ["Quien vive en Eilat va al mar.", "¿Quién vive en Eilat y va al mar?", "Él vive en Eilat cerca del mar.", "Vivo en Eilat y voy al mar."], 0,
      "*Mi she-* = quien, el que.", [None, "No es una pregunta: *mi she-* es relativo.", "No dice *cerca*.", "No hay *aní*."], "medium"),
  TF("*Habáita* significa \"a casa\".", True, "La *-a* final indica dirección."),
 ],
 "flashcards": [CARD("הוֹלֵךְ · הוֹלֶכֶת", "va, camina (m. · f.)"), CARD("לוֹמֵד", "estudia; misma raíz que *talmid*"), CARD("שֶׁ־", "que (relativo)"), CARD("מִי שֶׁ־", "quien, el que"), CARD("אוּלַי", "quizá")],
 "keyPoints": ["Segundo grupo: O tras la primera letra (*cotev*); femenino en *-et*.", "Raíz con א → *lee-*; con ע → *laa-*.", "*She-* = que; *mi she-* = quien.", "*-a* final indica dirección: *habáita*."],
})

# ---------------------------------------------------------------- 9
topics.append({
 "id": "verbos-3", "title": "El presente: tercer grupo · ¿Por qué? Porque…", "minutes": 20, "uses": ["verbos-2"],
 "summary": "Verbos cuya raíz termina en ה: *rotsé, shoté, coné, roé*… con infinitivo en *-ot*. Más: *lama / madúa* y *ki*.",
 "goals": ["Conjugar el tercer grupo en presente", "Reconocer su infinitivo en *-ot*", "Preguntar y responder *por qué*"],
 "blocks": [
  T(simple="El **tercer grupo** tiene **ה** como tercera letra de la raíz. Su presente termina en *-é, -á, -im, -ot* y su infinitivo siempre en **־וֹת** *-ot*: *lirtsot*, *lishtot* [^libro:p. 75].",
    eli5="Los verbos de este grupo terminan con una ה callada, como un suspiro: *rotsé*, *shoté*. Y su infinitivo siempre termina en *-ot*."),
  vtable(G3, "Tercer grupo en presente [^libro:p. 75-76]."),
  conj(G3, "Conjugador: tercer grupo", "Fijate que el masculino singular termina en *-é* y el femenino en *-á*: solo cambia la vocal."),
  C("key", "Ser o no ser", "**לִהְיוֹת** *lihiot* (ser, estar) también es de este grupo, pero **no se conjuga en presente**. *Lihiot o lo lihiot?* = ¿Ser o no ser? [^libro:p. 76]"),
  H("¿Por qué? Porque…"),
  T(simple="**לָמָּה?** *Lama?* o **מַדּוּעַ?** *Madúa?* = ¿Por qué? Se responde con **כִּי** *ki* = porque [^libro:p. 76].",
    detailed="**לָמָּה?** *Lama?* o **מַדּוּעַ?** *Madúa?* = ¿Por qué? (las dos sirven). Se responde con **כִּי** *ki* = porque:\n\n- *Lama atá lo ba?* — *Ki aní holej habáita.* (¿Por qué no venís? Porque voy a casa.)\n- *Madúa at holéjet ajshav?* — *Ki iesh harbé avodá babáit.* (¿Por qué te vas ahora? Porque hay mucho trabajo en casa.) [^libro:p. 76]"),
  C("note", "*De chocolate*", "Para decir *de qué está hecho* algo se usa la misma *mi-* de procedencia: *ugá mishocolad* = torta de chocolate [^libro:p. 78]."),
  TAB(["Hebreo", "Español"], [["מִלּוֹן *milón*", "diccionario"], ["בְּלִי *bli*", "sin"], ["תֵּה *te*", "té"], ["עוּגָה *ugá*", "torta"], ["חֲנוּת / חֲנוּיוֹת *janut / januiot*", "tienda / tiendas"], ["עִתּוֹן *itón*", "diario"], ["בְּבַקָּשָׁה *bevacashá*", "por favor"], ["מַזָּל *mazal*", "suerte"]], "Pequeño diccionario [^libro:p. 77]."),
 ],
 "examples": [
  EX("Conjugar", "basic", "Traducí: *Ellos quieren comprar libros.*", [S("*Ellos* = *hem*; masculino plural de *rotsé* → *rotsim*."), S("Después de *querer* va infinitivo: *licnot*."), S("*libros* = *sfarim*.")], "*Hem rotsim licnot sfarim.*"),
  EX("En el café", "standard", "Traducí: *Él bebe café con leche, pero sin azúcar.*",
     [S("*shoté* (m. sing.)."), S("\"con leche\" = *im jalav*."), S("\"pero sin azúcar\" = *aval bli sucar*.")], "*Hu shoté café im jalav, aval bli sucar.*"),
  EX("Preguntar el motivo", "exam", "Traducí: *—¿Por qué no bebes (m.) cerveza? —Porque no me gusta beber alcohol.*",
     [S("*Lama atá lo shoté bira?*"), S("\"Porque\" = *ki*."), S("\"no me gusta beber\" se dice \"no amo beber\": *aní lo ohev lishtot*.", "*Ohev* + infinitivo = gustar hacer algo.", ["verbos-2"]), S("*alcohol*.")],
     "*—Lama atá lo shoté bira? —Ki aní lo ohev lishtot alcohol.*"),
 ],
 "quiz": [
  MCQ("¿En qué termina siempre el infinitivo del tercer grupo?", ["-ot", "-im", "-et", "-á"], 0, "*lirtsot, lishtot, licnot…*",
      [None, "*-im* es masculino plural.", "*-et* aparece en femeninos del segundo grupo.", "*-á* es femenino singular."]),
  MCQ("Femenino singular de *rotsé*:", ["rotsá", "rotsévet", "rotsot", "rotsim"], 0, "En el tercer grupo, *-é* → *-á*.",
      [None, "*-et* es típico del segundo grupo, no del tercero.", "*Rotsot* es femenino plural.", "*Rotsim* es masculino plural."]),
  MCQ("¿Con qué se responde *Madúa?*", ["ki", "she-", "lama", "im"], 0, "*Ki* = porque.",
      [None, "*She-* = que (relativo).", "*Lama* también pregunta *por qué*.", "*Im* = con."]),
  TF("*Lihiot* se conjuga en presente: *hoé, hoá…*", False, "*Lihiot* no se usa en presente."),
 ],
 "flashcards": [CARD("רוֹצֶה · רוֹצָה", "quiere (m. · f.)"), CARD("לִשְׁתּוֹת", "beber"), CARD("לָמָּה? / מַדּוּעַ?", "¿por qué?"), CARD("כִּי", "porque"), CARD("בְּלִי", "sin")],
 "keyPoints": ["Tercer grupo: raíz terminada en ה; *-é, -á, -im, -ot*.", "Infinitivo siempre en *-ot*.", "*Lama / madúa?* → *ki*.", "*Lihiot* no tiene presente."],
})

# ---------------------------------------------------------------- 10
NUMF = ["אֶפֶס","אַחַת","שְׁתַּיִם","שָׁלוֹשׁ","אַרְבַּע","חָמֵשׁ","שֵׁשׁ","שֶׁבַע","שְׁמוֹנֶה","תֵּשַׁע","עֶשֶׂר","אַחַת־עֶשְׂרֵה","שְׁתֵּים־עֶשְׂרֵה"]
NUMFT = ["efes","ajat","shtáim","shalosh","arbá","jamesh","shesh","sheva","shmone","tesha","éser","ajat-esré","shteim-esré"]
NUMM = ["אֶפֶס","אֶחָד","שְׁנַיִם","שְׁלוֹשָׁה","אַרְבָּעָה","חֲמִשָּׁה","שִׁשָּׁה","שִׁבְעָה","שְׁמוֹנָה","תִּשְׁעָה","עֲשָׂרָה","אַחַד־עָשָׂר","שְׁנֵים־עָשָׂר"]
NUMMT = ["efes","ejad","shnáim","shloshá","arbaá","jamishá","shishá","shivá","shmoná","tishá","asará","ajad-asar","shneim-asar"]
js = lambda a: "[" + ",".join("'" + x + "'" for x in a) + "]"
topics.append({
 "id": "infinitivo", "title": "El infinitivo, *¿cuál?* y los números", "minutes": 25, "uses": ["verbos-3"],
 "summary": "Cuándo va el infinitivo, *eize / eizo / eilu*, y los números del 0 al 12, que tienen género al revés.",
 "goals": ["Usar el infinitivo después de *querer, saber, gustar*", "Elegir *eize, eizo* o *eilu*", "Contar del 0 al 12 en masculino y femenino"],
 "blocks": [
  T(simple="El **infinitivo** (*shem hapóal*) no cambia. Va después de verbos como *querer, poder, saber, ir, amar/gustar*: *Aní rotsé leejol ugá* = Quiero comer torta; *Hu ohev lishtot iáin* = Le gusta beber vino [^libro:p. 80].",
    detailed="El **infinitivo** (*shem hapóal*, שֵׁם הַפֹּעַל) es invariable. Se usa después de verbos como *querer, poder, saber, ir, amar/gustar*, y nunca después de un pronombre, igual que en español. También aparece en pedidos: *Bevacashá lashir!* = ¡Por favor, cantar! [^libro:p. 80]\n\nCasi todos los infinitivos empiezan con **ל**: *lagur, lijtov, lirtsot*. Es una pista para reconocerlos.",
    eli5="El infinitivo es el verbo \"en su caja\", sin abrir: no dice quién lo hace. Se usa cuando otro verbo ya dijo quién: *quiero* + *comer*."),
  H("¿Cuál?"),
  TAB(["", "Hebreo", "Ejemplo"], [["m. sing.", "אֵיזֶה *eize*", "*Eize iáin atem shotim?* ¿Qué vino bebéis?"], ["f. sing.", "אֵיזוֹ *eizo*", "*Eizo safá at lomédet?* ¿Qué idioma estudias?"], ["plural", "אֵילוּ *eilu*", "*Eilu sfarim atá rotsé licnot?* ¿Qué libros querés comprar?"]],
      "*Eize* también se usa a menudo con plurales [^libro:p. 81-82]."),
  C("tip", "También son exclamaciones", "*Eize iofi!* = ¡Qué belleza! · *Eize mazal!* = ¡Qué suerte! · *Eizo ishá iafá!* = ¡Qué mujer linda! [^libro:p. 82]"),
  H("Los números"),
  {"type": "widget", "widget": "calc", "title": "Contá del 0 al 12",
   "props": {"text": "Mové el número y compará la forma femenina con la masculina.",
             "params": [{"name": "n", "label": "número", "min": 0, "max": 12, "step": 1, "value": 3}],
             "outputs": [{"label": "femenino (para contar y para números de teléfono)", "expr": f"{js(NUMF)}[n] + '  ·  ' + {js(NUMFT)}[n]"},
                         {"label": "masculino", "expr": f"{js(NUMM)}[n] + '  ·  ' + {js(NUMMT)}[n]"}]},
   "caption": "Mirá del 3 al 10: la forma **masculina** es la que termina en *-á*, al revés que los sustantivos."},
  C("key", "Género al revés", "Del 3 al 10, los números **masculinos** terminan en *-á* y parecen femeninos: *shloshá* (m.) / *shalosh* (f.). El cero no tiene género [^libro:p. 83]."),
  T(simple="Para números \"neutros\" (teléfono, línea de autobús, número de casa) se usa la forma **femenina**, que es más corta [^libro:p. 83].",
    detailed="Para números \"neutros\" (teléfono, línea de autobús, número de casa) se usa la forma **femenina**, que es más corta [^libro:p. 83].\n\nAl contar cosas: el **1 va después** del sustantivo (*iéled ejad*, *ialdá ajat*); todos los demás van **antes**. El 2 se acorta delante del sustantivo: **שְׁנֵי** *shnei* (m.) y **שְׁתֵּי** *shtei* (f.): *shtei glidot* = dos helados [^libro:p. 85]. Para preguntar *cuántos*: **כַּמָּה?** *Cama?* [^libro:p. 84]"),
  C("mistake", "El uno va detrás", "Se dice *séfer ejad* (un libro), no *ejad séfer*. Solo el 1 va después del sustantivo [^libro:p. 85]."),
 ],
 "examples": [
  EX("Infinitivo", "basic", "Traducí: *Yo (f.) quiero estudiar hebreo.*", [S("*Aní rotsá* (femenino)."), S("Después de *querer*: infinitivo *lilmod*.", None, ["verbos-2"]), S("*ivrit*.")], "*Aní rotsá lilmod ivrit.*"),
  EX("¿Cuál?", "standard", "Traducí: *¿Qué restaurantes buenos hay en la ciudad?*",
     [S("Plural → *eilu* (o *eize*, también usual)."), S("*misadot tovot*: *misadá* es femenino, el adjetivo en *-ot*.", None, ["adjetivos"]), S("\"hay en la ciudad\" = *iesh bair*.", None, ["hay"])],
     "*Eilu (eize) misadot tovot iesh bair?*"),
  EX("Contar cosas", "exam", "Traducí: *Hay dos niños y tres niñas en la casa.*",
     [S("*niño* es masculino → 2 se acorta: *shnei ieladim*."), S("*niña* es femenino → 3 femenino, el corto: *shalosh ieladot*.", "Las niñas son femeninas, así que va la forma sin *-á*."),
      S("*Iesh … babáit*.")], "*Iesh shnei ieladim veshalosh ieladot babáit.*"),
 ],
 "quiz": [
  MCQ("¿Qué va en *Hu ohev ___ iáin* (le gusta beber vino)?", ["lishtot", "shoté", "shotá", "shotim"], 0, "Después de *ohev* va el infinitivo.",
      [None, "Es presente; tras *ohev* hace falta infinitivo.", "Es femenino presente.", "Es plural presente."]),
  MCQ("*Eizo* se usa con…", ["sustantivos femeninos singulares", "sustantivos masculinos singulares", "solo plurales", "verbos"], 0, "*Eize* m., *eizo* f., *eilu* plural.",
      [None, "Para masculino se usa *eize*.", "Para plural, *eilu* (o *eize*).", "Acompaña sustantivos."]),
  MCQ("¿Cuál es el 3 **masculino**?", ["shloshá", "shalosh", "shlosh", "shalosha-im"], 0, "Del 3 al 10 el masculino termina en *-á*.",
      [None, "*Shalosh* es el femenino.", "No existe así.", "No existe."], "medium"),
  MCQ("¿Cómo se dice *un libro*?", ["séfer ejad", "ejad séfer", "séfer ajat", "ajat séfer"], 0, "El 1 va después y concuerda: *séfer* es masculino.",
      [None, "El 1 va **después** del sustantivo.", "*Ajat* es femenino; *séfer* es masculino.", "Orden y género incorrectos."], "medium"),
  TF("Los números de teléfono se dicen en femenino.", True, "Es la forma más corta y la que se usa para números neutros."),
 ],
 "flashcards": [CARD("שֵׁם הַפֹּעַל", "infinitivo"), CARD("אֵיזֶה · אֵיזוֹ · אֵילוּ", "¿cuál? m. · f. · pl."), CARD("כַּמָּה?", "¿cuántos?"), CARD("3 m. / 3 f.", "*shloshá* / *shalosh*"), CARD("שְׁנֵי · שְׁתֵּי", "dos (delante de sustantivo, m. · f.)")],
 "keyPoints": ["Infinitivo invariable, casi siempre con ל inicial.", "*Eize / eizo / eilu* = cuál.", "Del 3 al 10, el masculino termina en *-á*.", "El 1 va detrás del sustantivo; el 2 se acorta: *shnei / shtei*.", "Teléfonos y números neutros: forma femenina."],
})

# ---------------------------------------------------------------- book.json
book = {
 "meta": {
  "id": "hebreo-vol1", "title": "Hebreo desde cero · Volumen 1",
  "subtitle": "Del alef-bet al infinitivo: los capítulos 1 a 10 del Libro de Apoyo, para aprender solo y a tu ritmo.",
  "subject": "Hebreo moderno", "audience": "Autodidacta hispanohablante", "language": "es", "basedOn": "material",
  "look": "modern", "purpose": "interest", "unitName": "Capítulo", "created": "2026-12-21",
  "intro": "El hebreo tiene fama de difícil: otra escritura, otra dirección, sin vocales. Pero tiene una lógica muy limpia. Con 22 letras y la idea de **raíz de tres letras** se abre un idioma que tiene más de 3000 años y que hoy se habla en las calles de Tel Aviv. Este volumen recorre los primeros 10 capítulos del *Libro de Apoyo*, en su orden y con su transcripción.",
  "disclaimer": "Generado con IA a partir del *Libro de Apoyo* (capítulos 1-10). La transcripción sigue la del libro. Ante cualquier duda, consultá el libro original."
 },
 "features": {"levels": True, "examples": True, "stepByStep": True, "linking": True, "patterns": True, "interactives": True,
              "quizzes": True, "flashcards": True, "test": False, "glance": True, "citations": True, "map": True, "wordsToggle": True},
 "levels": ["simple", "detailed", "eli5"],
 "settings": {"minExamples": 3},
 "order": [t["id"] for t in topics],
 "sources": [{"id": "libro", "title": "Libro de Apoyo: curso de hebreo para hispanohablantes", "note": "PDF provisto por el usuario (Libro de Apoyo_compressed.pdf), 378 págs. Se citan los números de página impresos en el libro."}],
}
json.dump(book, open(os.path.join(D, 'book.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for i, t in enumerate(topics, 1):
    json.dump(t, open(os.path.join(D, 'topics', f'{i:02d}-{t["id"]}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print("ok", len(topics))
