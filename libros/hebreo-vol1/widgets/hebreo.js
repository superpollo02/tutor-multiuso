// Widgets del libro de hebreo: alefbet (explorador + práctica de sílabas) y conjugador.
(function () {
  function speakHe(text) {
    try {
      if (!('speechSynthesis' in window)) return false;
      const v = speechSynthesis.getVoices().find(x => /^he|^iw/i.test(x.lang));
      if (!v) return false;
      const u = new SpeechSynthesisUtterance(text); u.voice = v; u.lang = v.lang; u.rate = 0.8;
      speechSynthesis.cancel(); speechSynthesis.speak(u); return true;
    } catch (e) { return false; }
  }
  const HE = 'font-family:"Noto Sans Hebrew","Arial Hebrew","David",serif;direction:rtl;unicode-bidi:isolate;';

  StudyBook.widget('alefbet', {
    mount(el, props, api) {
      const letters = props.letters || [];
      const vowels = props.vowels || [];
      const box = api.h('div', {class: 'wbox'}); el.append(box);
      const tabs = api.h('div', {class: 'row'});
      const body = api.h('div', {});
      box.append(tabs, body);
      let mode = 'ver';
      const bVer = api.button('Explorar letras', () => { mode = 'ver'; draw(); }, true);
      const bPra = api.button('Practicar sílabas', () => { mode = 'pra'; draw(); });
      tabs.append(bVer, bPra);

      function grid() {
        body.innerHTML = '';
        const info = api.h('p', {class: 'stp-msg', html: 'Tocá una letra.'});
        const g = api.h('div', {style: 'display:grid;grid-template-columns:repeat(auto-fill,minmax(52px,1fr));gap:6px;direction:rtl;margin:8px 0'});
        letters.forEach(L => {
          const b = api.h('button', {class: 'btn', style: HE + 'font-size:26px;min-height:52px;padding:4px'});
          b.textContent = L.l;
          b.onclick = () => {
            const fin = L.fin ? ` · al final de palabra: <span style='${HE}font-size:22px'>${L.fin}</span>` : '';
            info.innerHTML = `<span style='${HE}font-size:34px'>${L.l}</span> &nbsp;<b>${L.name}</b> · suena: <b>${L.snd}</b>${fin}${L.note ? '<br>' + L.note : ''}`;
            speakHe(L.say || L.l);
          };
          g.append(b);
        });
        body.append(g, info);
      }

      let cur = null, score = 0, total = 0;
      function practice() {
        body.innerHTML = '';
        const pool = letters.filter(L => L.cv);
        const L = pool[Math.floor(Math.random() * pool.length)];
        const V = vowels[Math.floor(Math.random() * vowels.length)];
        const right = (L.cv + V.v).replace(/^'/, '');
        const opts = new Set([right]);
        let guard = 0;
        while (opts.size < 4 && guard++ < 50) {
          const L2 = pool[Math.floor(Math.random() * pool.length)];
          const V2 = vowels[Math.floor(Math.random() * vowels.length)];
          opts.add((Math.random() < .5 ? L.cv + V2.v : L2.cv + V.v).replace(/^'/, ''));
        }
        const arr = [...opts].sort(() => Math.random() - .5);
        const syl = api.h('div', {style: HE + 'font-size:64px;text-align:center;line-height:1.4'});
        syl.textContent = V.mk.replace('◌', L.l);
        const msg = api.h('p', {class: 'stp-msg', html: `¿Cómo se lee? &nbsp; Aciertos: <b>${score}/${total}</b>`});
        const row = api.h('div', {class: 'row'});
        arr.forEach(o => {
          const b = api.button(o, () => {
            total++;
            if (o === right) { score++; msg.innerHTML = `✔ Correcto: <b>${right}</b> (${L.name} + ${V.name}). Aciertos: <b>${score}/${total}</b>`; }
            else { msg.innerHTML = `✘ Es <b>${right}</b>: ${L.name} (${L.snd}) + ${V.name} (${V.v}). Aciertos: <b>${score}/${total}</b>`; }
            [...row.children].forEach(c => c.disabled = true);
          });
          row.append(b);
        });
        const next = api.button('Otra sílaba ▶', practice, true);
        body.append(syl, msg, row, api.h('div', {class: 'row', style: 'margin-top:8px'}, next));
      }
      function draw() {
        bVer.className = 'btn' + (mode === 'ver' ? ' pri' : '');
        bPra.className = 'btn' + (mode === 'pra' ? ' pri' : '');
        mode === 'ver' ? grid() : practice();
      }
      draw();
    }
  });

  StudyBook.widget('conjugador', {
    mount(el, props, api) {
      const verbs = props.verbs || [];
      const P = [['ms', 'él · yo/tú (m.)', 'הוּא'], ['fs', 'ella · yo/tú (f.)', 'הִיא'], ['mp', 'ellos · nosotros/vosotros (m.)', 'הֵם'], ['fp', 'ellas · nosotras/vosotras (f.)', 'הֵן']];
      const box = api.h('div', {class: 'wbox'}); el.append(box);
      const sel = api.h('select', {class: 'btn', style: 'min-height:40px;max-width:100%'});
      verbs.forEach((v, i) => { const o = api.h('option', {}); o.value = i; o.textContent = `${v.es} · ${v.infT}`; sel.append(o); });
      const head = api.h('p', {});
      const tbl = api.h('div', {style: 'display:grid;grid-template-columns:1fr 1fr;gap:6px;margin:8px 0'});
      const quiz = api.h('div', {});
      box.append(sel, head, tbl, quiz);
      function show() {
        const v = verbs[+sel.value];
        head.innerHTML = `Infinitivo: <span style='${HE}font-size:22px'>${v.inf}</span> <i>${v.infT}</i> = ${v.es}`;
        tbl.innerHTML = '';
        P.forEach((p, i) => {
          const c = api.h('div', {class: 'chip', style: 'display:block;padding:8px;text-align:center'});
          c.innerHTML = `<div style='font-size:12px;color:var(--soft)'>${p[1]}</div><div style='${HE}font-size:26px'>${v.f[i][0]}</div><div><i>${v.f[i][1]}</i></div>`;
          c.style.cursor = 'pointer'; c.onclick = () => speakHe(v.f[i][0]);
          tbl.append(c);
        });
        ask();
      }
      function ask() {
        const v = verbs[+sel.value];
        const k = Math.floor(Math.random() * 4);
        quiz.innerHTML = '';
        const q = api.h('p', {class: 'stp-msg'});
        q.innerHTML = `Practicá: ¿qué forma va con <span style='${HE}font-size:20px'>${P[k][2]}</span>?`;
        const row = api.h('div', {class: 'row'});
        [0, 1, 2, 3].sort(() => Math.random() - .5).forEach(j => {
          const b = api.button(v.f[j][1], () => {
            q.innerHTML = j === k ? `✔ Sí: <b>${v.f[k][1]}</b>.` : `✘ Con ${P[k][2]} va <b>${v.f[k][1]}</b>; <i>${v.f[j][1]}</i> es la forma de ${P[j][1]}.`;
            [...row.children].forEach(c => c.disabled = true);
          });
          row.append(b);
        });
        quiz.append(q, row, api.h('div', {class: 'row', style: 'margin-top:6px'}, api.button('Otra pregunta ▶', ask, true)));
      }
      sel.onchange = show; show();
    }
  });
})();
