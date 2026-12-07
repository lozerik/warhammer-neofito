/**
 * plan-pdf.js — PDF temático del plan del asistente "Cómo empezar".
 *
 * Pergamino envejecido con marco ornamental, títulos en Cinzel, texto en Inter
 * (ambas incrustadas para que salgan tildes, eñes, € y rayas) y un sello de lacre
 * con cintas al final. Cambia de ambientación según el universo del plan:
 *   - 40K: decreto del Administratum, con fecha imperial (p. ej. 0 934 026.M3).
 *   - AoS: juramento de los archivos de Azyrheim.
 * Los encabezados "de ambientación" llevan al lado su significado llano, para que
 * la información práctica se entienda igual que en la web.
 *
 * Expone window.PlanPDF = { crear, descargar }. crear() no toca el DOM, así que
 * también puede ejecutarse fuera del navegador para revisar el diseño.
 * descargar() trae jsPDF (alojado en static/js/vendor/) y las fuentes solo cuando
 * alguien pide el PDF: quien no lo descarga no paga esos ~530 KB.
 */
(function (global) {
  'use strict';

  // ---------- geometría (mm, A4 vertical) ----------
  const PAG = { ancho: 210, alto: 297 };
  const CENTRO = PAG.ancho / 2;
  const X0 = 24, X1 = 186, ANCHO = X1 - X0;
  const SANGRIA = 11;                 // texto alineado con el título de la sección
  const ABAJO = 270;                  // límite inferior del contenido (luego va el pie)
  const MM_POR_PT = 0.3528;

  const COLOR = {
    pergamino: '#f4ead5', orilla: '#d9bf8c', tinta: '#2b1d12', suave: '#6e5638',
    cinta: '#efe2c2', cintaBorde: '#b89a5e',
  };

  const SIGNIFICADO = ['tu primer paso esta semana', 'tu primera compra',
    'libro, videojuego y audiovisual', 'tu ruta de 30 días', 'tu facción y formato'];
  const ROMANOS = ['I', 'II', 'III', 'IV', 'V'];

  const TEMAS = {
    '40k': {
      acento: '#7a1414', oro: '#9c7a2a', lacre: '#7d1616', brillo: '#e3c36f',
      cabecera: 'Adeptus Administratum · Expediente de iniciación',
      titulo: 'Decreto de Iniciación',
      subtitulo: 'Plan personal del neófito para empezar en Warhammer 40,000',
      fecha: d => 'Fecha imperial ' + fechaImperial(d),
      secciones: ['Primer mandato', 'Requisición', 'Archivos y vox-transmisiones',
        'Las cuatro semanas de prueba', 'Destino asignado'],
      lema: 'Que el Emperador guíe tu pincel.',
      firma: d => 'Registrado por el Administratum el ' + fechaLarga(d),
      archivo: 'plan-del-neofito-40k.pdf',
    },
    aos: {
      acento: '#1d4370', oro: '#a07c2c', lacre: '#1d4370', brillo: '#e8cd85',
      cabecera: 'Archivos de Azyrheim · Pergamino de iniciación',
      titulo: 'Juramento del Neófito',
      subtitulo: 'Plan personal para empezar en Age of Sigmar',
      fecha: d => 'Sellado el ' + fechaLarga(d),
      secciones: ['La primera senda', 'Pertrechos', 'Crónicas y leyendas',
        'Treinta días de forja', 'Tu hueste'],
      lema: 'Que la tormenta de Sigmar guíe tu pincel.',
      firma: d => 'Custodiado en los archivos de Azyrheim desde el ' + fechaLarga(d),
      archivo: 'plan-del-neofito-aos.pdf',
    },
  };

  // ---------- fechas ----------
  // Formato imperial: comprobación (0 = registrado en Terra), fracción del año en
  // milésimas, año dentro del milenio y milenio. 7 de diciembre de 2026 -> 0 932 026.M3
  function fechaImperial(d) {
    const anio = d.getFullYear();
    const inicio = new Date(anio, 0, 1), fin = new Date(anio + 1, 0, 1);
    const fraccion = Math.min(999, Math.floor((d - inicio) / (fin - inicio) * 1000));
    const enMilenio = ((anio - 1) % 1000) + 1;
    const milenio = Math.floor((anio - 1) / 1000) + 1;
    return `0 ${String(fraccion).padStart(3, '0')} ${String(enMilenio).padStart(3, '0')}.M${milenio}`;
  }
  function fechaLarga(d) {
    return d.toLocaleDateString('es-ES', { day: 'numeric', month: 'long', year: 'numeric' });
  }

  // ---------- color ----------
  function mezclar(a, b, t) {
    const pa = [1, 3, 5].map(i => parseInt(a.substr(i, 2), 16));
    const pb = [1, 3, 5].map(i => parseInt(b.substr(i, 2), 16));
    return '#' + pa.map((v, i) => Math.round(v + (pb[i] - v) * t).toString(16).padStart(2, '0')).join('');
  }

  // Precio orientativo con una sola tilde, venga o no en el dato ("~90 €" o "8 €").
  function aprox(v) { return String(v).startsWith('~') ? String(v) : '~' + v; }

  // Sin las fuentes incrustadas jsPDF solo admite Latin-1: se cambian los signos que faltan.
  function aLatin1(s) {
    return String(s).replace(/[—–]/g, '-').replace(/…/g, '...').replace(/€/g, 'EUR')
      .replace(/[‘’]/g, "'").replace(/[“”]/g, '"').replace(/[^\x00-\xff]/g, '');
  }

  function registrarFuentes(doc, f) {
    if (!f || !f.cinzel || !f.inter || !f.interNegrita) return false;
    try {
      doc.addFileToVFS('cinzel-bold.ttf', f.cinzel);
      doc.addFont('cinzel-bold.ttf', 'Cinzel', 'bold');
      doc.addFileToVFS('inter-regular.ttf', f.inter);
      doc.addFont('inter-regular.ttf', 'Inter', 'normal');
      doc.addFileToVFS('inter-bold.ttf', f.interNegrita);
      doc.addFont('inter-bold.ttf', 'Inter', 'bold');
      return true;
    } catch (e) {
      return false;
    }
  }

  /**
   * Construye el documento. r es el resultado del asistente (formato, media, plan,
   * faccionSlug, nota, uni, fecha). op: { fuentes, origen, nombres, ahora }.
   */
  function crear(JsPDF, r, op) {
    op = op || {};
    const tema = TEMAS[r.uni] || TEMAS['40k'];
    const ahora = op.ahora || new Date(r.fecha || Date.now());
    const enlace = ruta => (op.origen || '') + ruta;
    const doc = new JsPDF({ unit: 'mm', format: 'a4' });
    const incrustadas = registrarFuentes(doc, op.fuentes);
    const FUENTE = incrustadas
      ? { titulo: ['Cinzel', 'bold'], texto: ['Inter', 'normal'], negrita: ['Inter', 'bold'] }
      : { titulo: ['times', 'bold'], texto: ['helvetica', 'normal'], negrita: ['helvetica', 'bold'] };
    const T = incrustadas ? s => String(s ?? '') : s => aLatin1(s ?? '');
    let y = 0;

    function fuente(tipo, tam, color) {
      doc.setFont(FUENTE[tipo][0], FUENTE[tipo][1]);
      doc.setFontSize(tam);
      doc.setTextColor(color || COLOR.tinta);
    }
    const interlinea = tam => tam * MM_POR_PT * 1.45;

    function rombo(cx, cy, r2, color) {
      doc.setFillColor(color);
      doc.lines([[r2, r2], [-r2, r2], [-r2, -r2]], cx, cy - r2, [1, 1], 'F', true);
    }

    // Texto centrado con espaciado entre letras (jsPDF no lo tiene en cuenta al centrar).
    function espaciado(texto, cx, yy, cs) {
      const t = T(texto);
      const w = doc.getTextWidth(t) + cs * (t.length - 1);
      doc.text(t, cx - w / 2, yy, { charSpace: cs });
    }

    // ---------- fondo de cada página ----------
    function fondo() {
      // Bordes tostados que se aclaran hacia el centro, como un pergamino viejo.
      const pasos = 9;
      for (let i = 0; i <= pasos; i++) {
        const m = i * 1.1;
        doc.setFillColor(mezclar(COLOR.orilla, COLOR.pergamino, i / pasos));
        doc.rect(m, m, PAG.ancho - 2 * m, PAG.alto - 2 * m, 'F');
      }
      // Marco doble con rombos en las esquinas y en el centro de los lados largos.
      doc.setDrawColor(tema.acento); doc.setLineWidth(0.7);
      doc.rect(11, 11, PAG.ancho - 22, PAG.alto - 22, 'S');
      doc.setDrawColor(tema.oro); doc.setLineWidth(0.25);
      doc.rect(13, 13, PAG.ancho - 26, PAG.alto - 26, 'S');
      [[11, 11], [PAG.ancho - 11, 11], [11, PAG.alto - 11], [PAG.ancho - 11, PAG.alto - 11]].forEach(([cx, cy]) => {
        rombo(cx, cy, 2.8, tema.acento);
        doc.setFillColor(COLOR.pergamino); doc.circle(cx, cy, 0.8, 'F');
      });
      [[CENTRO, 11], [CENTRO, PAG.alto - 11]].forEach(([cx, cy]) => rombo(cx, cy, 1.9, tema.oro));
    }

    function separador(yy) {
      doc.setDrawColor(tema.oro); doc.setLineWidth(0.35);
      doc.line(X0 + 22, yy, CENTRO - 6, yy);
      doc.line(CENTRO + 6, yy, X1 - 22, yy);
      rombo(CENTRO, yy, 2.3, tema.acento);
      doc.setFillColor(tema.oro);
      doc.circle(CENTRO - 9, yy, 0.7, 'F');
      doc.circle(CENTRO + 9, yy, 0.7, 'F');
    }

    function nuevaPagina() {
      doc.addPage();
      fondo();
      fuente('titulo', 7.5, tema.oro);
      espaciado(tema.cabecera.toUpperCase(), CENTRO, 21, 0.9);
      y = 32;
    }
    function necesito(alto) { if (y + alto > ABAJO) nuevaPagina(); }

    // ---------- bloques de contenido ----------
    function seccion(i) {
      if (i > 0) y += 4;
      necesito(26);  // el título nunca se queda solo al final de la página
      const cy = y - 1.6;
      doc.setFillColor(tema.acento); doc.circle(X0 + 4, cy, 4, 'F');
      doc.setDrawColor(tema.brillo); doc.setLineWidth(0.3); doc.circle(X0 + 4, cy, 3.2, 'S');
      fuente('titulo', 7, COLOR.pergamino);
      doc.text(ROMANOS[i], X0 + 4, cy + 0.9, { align: 'center' });
      fuente('titulo', 13, tema.acento);
      const titulo = T(tema.secciones[i]);
      doc.text(titulo, X0 + SANGRIA, y);
      const w = doc.getTextWidth(titulo);
      fuente('texto', 8.5, COLOR.suave);
      doc.text(T('· ' + SIGNIFICADO[i]), X0 + SANGRIA + w + 2.5, y);
      y += 2.8;
      doc.setDrawColor(tema.oro); doc.setLineWidth(0.2);
      doc.line(X0 + SANGRIA, y, X1, y);
      y += 6.5;
    }

    function parrafo(texto) {
      fuente('texto', 10);
      const alto = interlinea(10);
      doc.splitTextToSize(T(texto), ANCHO - SANGRIA).forEach(linea => {
        necesito(alto);
        fuente('texto', 10);
        doc.text(linea, X0 + SANGRIA, y);
        y += alto;
      });
      y += 1.5;
    }

    // "Etiqueta: valor" con sangría francesa; si hay url, el valor es un enlace.
    function campo(etiqueta, valor, url) {
      const e = T(etiqueta);
      fuente('negrita', 10);
      const we = doc.getTextWidth(e) + 1.8;
      fuente('texto', 10);
      const lineas = doc.splitTextToSize(T(valor), ANCHO - SANGRIA - we);
      const alto = interlinea(10);
      lineas.forEach((linea, i) => {
        necesito(alto);
        if (i === 0) { fuente('negrita', 10); doc.text(e, X0 + SANGRIA, y); }
        fuente('texto', 10, url ? tema.acento : COLOR.tinta);
        const x = X0 + SANGRIA + we;
        doc.text(linea, x, y);
        if (url) {
          const wl = doc.getTextWidth(linea);
          doc.setDrawColor(tema.acento); doc.setLineWidth(0.15);
          doc.line(x, y + 0.8, x + wl, y + 0.8);
          doc.link(x, y - 3.2, wl, 4.4, { url });
        }
        y += alto;
      });
      y += 1.2;
    }

    function vineta(texto) {
      const alto = interlinea(10);
      fuente('texto', 10);
      doc.splitTextToSize(T(texto), ANCHO - SANGRIA - 6).forEach((linea, i) => {
        necesito(alto);
        if (i === 0) rombo(X0 + SANGRIA + 2, y - 1.25, 0.95, tema.oro);
        fuente('texto', 10);
        doc.text(linea, X0 + SANGRIA + 6, y);
        y += alto;
      });
      y += 0.6;
    }

    function cinta(x, arriba, desvio) {
      // Tira de pergamino con muesca en V, como las de los sellos de pureza.
      const w = 6, largo = 26;
      doc.setFillColor(COLOR.cinta); doc.setDrawColor(COLOR.cintaBorde); doc.setLineWidth(0.25);
      doc.lines([[w, 0], [desvio, largo], [-w / 2, -3], [-w / 2, 3], [-desvio, -largo]], x, arriba, [1, 1], 'FD', true);
      doc.setLineWidth(0.15);
      for (let k = 0; k < 3; k++) {
        const t = 7 + k * 5, d = desvio * t / largo;
        doc.line(x + d + 1.2, arriba + t, x + d + w - 1.2, arriba + t);
      }
    }

    function sello(cx, cy) {
      cinta(cx - 6.5, cy + 5, -4);
      cinta(cx + 0.5, cy + 5, 3.5);
      // Lacre de borde irregular: un círculo rodeado de gotas.
      doc.setFillColor(tema.lacre);
      for (let i = 0; i < 20; i++) {
        const a = i / 20 * Math.PI * 2, rr = 12 + (i % 3 === 0 ? 0.9 : 0);
        doc.circle(cx + Math.cos(a) * rr, cy + Math.sin(a) * rr, 2.3, 'F');
      }
      doc.circle(cx, cy, 12.4, 'F');
      doc.setDrawColor(tema.brillo);
      doc.setLineWidth(0.55); doc.circle(cx, cy, 9, 'S');
      doc.setLineWidth(0.2); doc.circle(cx, cy, 7.7, 'S');
      fuente('titulo', 15, tema.brillo);
      doc.text('N', cx, cy + 2.7, { align: 'center' });
    }

    function cierre() {
      necesito(56);
      y += 4;
      separador(y);
      y += 16;
      fuente('titulo', 12.5, tema.acento);
      doc.text(T(tema.lema), X0 + SANGRIA, y);
      fuente('texto', 8.5, COLOR.suave);
      doc.text(T(tema.firma(ahora)), X0 + SANGRIA, y + 6);
      sello(X1 - 20, y + 1);
    }

    function pies() {
      const total = doc.getNumberOfPages();
      for (let p = 1; p <= total; p++) {
        doc.setPage(p);
        doc.setDrawColor(tema.oro); doc.setLineWidth(0.2);
        doc.line(X0, 277, X1, 277);
        fuente('texto', 6.8, COLOR.suave);
        doc.text(T('Guía del Neófito · Proyecto fan no oficial, sin relación con Games Workshop'), X0, 281.5);
        fuente('titulo', 7, COLOR.suave);
        doc.text(T(`Folio ${p} de ${total}`), X1, 281.5, { align: 'right' });
      }
    }

    // ---------- documento ----------
    doc.setProperties({
      title: `${tema.titulo} — Guía del Neófito`,
      subject: 'Plan personalizado para empezar en Warhammer',
      creator: 'Guía del Neófito',
    });
    fondo();
    fuente('titulo', 7.5, tema.oro);
    espaciado(tema.cabecera.toUpperCase(), CENTRO, 26, 0.9);
    fuente('titulo', 25, tema.acento);
    doc.text(T(tema.titulo), CENTRO, 38, { align: 'center' });
    fuente('texto', 10, COLOR.suave);
    doc.text(T(tema.subtitulo), CENTRO, 45, { align: 'center' });
    fuente('titulo', 8, COLOR.suave);
    espaciado(tema.fecha(ahora), CENTRO, 51.5, 0.4);
    separador(57.5);
    y = 70;

    const f = r.formato, m = r.media;
    seccion(0);
    parrafo(r.nota || 'Empieza sin prisa: lo importante es dar el primer paso esta misma semana.');
    campo('Formato recomendado:', `${f.nombre}. ${f.descripcion}`);

    seccion(1);
    campo('Producto:', `${f.producto} (${f.coste})`);
    campo('Alternativa más barata:', `${f.alt} (${aprox(f.coste_alt)})`);
    campo('En la mesa:', `${f.minis} miniaturas · ${f.espacio} · ${f.tiempo}`);
    campo(`${f.etiqueta}:`, enlace(f.url), enlace(f.url));

    seccion(2);
    campo('Libro:', m.libro, m.libro_slug ? enlace('/libros/' + m.libro_slug) : null);
    campo('Videojuego:', m.vj);
    campo('Audiovisual:', m.av);

    seccion(3);
    (r.plan || []).forEach(semana => {
      necesito(16);
      fuente('negrita', 10.5, tema.acento);
      doc.text(T(semana.titulo), X0 + SANGRIA, y);
      y += 5.4;
      semana.hitos.forEach(vineta);
      y += 1.6;
    });

    seccion(4);
    const nombre = (op.nombres || {})[r.faccionSlug] || r.faccionSlug;
    campo('Facción sugerida:', nombre, enlace('/facciones/' + r.faccionSlug));
    campo('Formato:', f.nombre);
    parrafo(r.formatoId === 'killteam'
      ? 'Consulta la guía de Kill Team de la web para preparar tu comando.'
      : r.uni === 'aos'  // Kill Team es de 40K: en AoS el siguiente paso es ampliar
        ? 'Cuando domines la caja, amplía tu ejército con una segunda caja de tu facción.'
        : 'Cuando domines la caja, da el salto a Kill Team o amplía tu ejército.');
    campo('Afina tu elección con el quiz:', enlace('/quiz/'), enlace('/quiz/'));

    cierre();
    pies();
    return doc;
  }

  // ---------- navegador: carga de fuentes y descarga ----------
  function aBase64(buffer) {
    const bytes = new Uint8Array(buffer);
    let s = '';
    for (let i = 0; i < bytes.length; i += 0x8000) s += String.fromCharCode.apply(null, bytes.subarray(i, i + 0x8000));
    return global.btoa(s);
  }

  let fuentesEnCurso = null;
  function cargarFuentes(ruta) {
    // Solo se descargan al pedir el PDF, y una sola vez por visita.
    if (!fuentesEnCurso) {
      const archivos = { cinzel: 'cinzel-bold.ttf', inter: 'inter-regular.ttf', interNegrita: 'inter-bold.ttf' };
      fuentesEnCurso = Promise.all(Object.entries(archivos).map(([clave, archivo]) =>
        global.fetch(ruta + archivo).then(resp => {
          if (!resp.ok) throw new Error(archivo + ': ' + resp.status);
          return resp.arrayBuffer();
        }).then(buf => [clave, aBase64(buf)])
      )).then(Object.fromEntries).catch(err => { fuentesEnCurso = null; throw err; });
    }
    return fuentesEnCurso;
  }

  let jspdfEnCurso = null;
  function cargarJsPDF(src) {
    if (global.jspdf && global.jspdf.jsPDF) return Promise.resolve(global.jspdf.jsPDF);
    if (!jspdfEnCurso) {
      jspdfEnCurso = new Promise((resolver, fallar) => {
        const script = global.document.createElement('script');
        script.src = src;
        script.async = true;
        script.onload = () => (global.jspdf && global.jspdf.jsPDF
          ? resolver(global.jspdf.jsPDF) : fallar(new Error('jsPDF no se inicializó')));
        script.onerror = () => fallar(new Error('No se pudo cargar ' + src));
        global.document.head.appendChild(script);
      }).catch(err => { jspdfEnCurso = null; throw err; });
    }
    return jspdfEnCurso;
  }

  async function descargar(r, op) {
    op = op || {};
    const [JsPDF, fuentes] = await Promise.all([
      cargarJsPDF(op.rutaJsPDF || '/static/js/vendor/jspdf.umd.min.js'),
      // Sin las fuentes el PDF sale igual, con la tipografía básica de jsPDF.
      cargarFuentes(op.rutaFuentes || '/static/fonts/pdf/').catch(() => null),
    ]);
    const doc = crear(JsPDF, r, { nombres: op.nombres, fuentes, origen: global.location ? global.location.origin : '' });
    doc.save((TEMAS[r.uni] || TEMAS['40k']).archivo);
  }

  global.PlanPDF = { crear, descargar, fechaImperial, aprox };
})(typeof window !== 'undefined' ? window : globalThis);
