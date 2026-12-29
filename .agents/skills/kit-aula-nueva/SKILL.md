---
name: kit-aula-nueva
description: Metodología instruccional y arquitectura multi-agente Kit Aula Nueva (EducAI) para diseñar y auditar aulas virtuales en Moodle estructuradas en Clase, Lectura y Práctica. Usar cuando el usuario pida diseñar aulas virtuales, estructurar programas académicos, generar contenidos para Moodle, crear glosarios/trivias/FAQs pedagógicas o auditar la calidad técnica de un aula bajo el estándar Kit Aula Nueva.
---

# Kit Aula Nueva (EducAI) - Metodología y Agentes

Esta skill implementa la metodología y el pipeline multi-agente de **Kit Aula Nueva** para transformar programas analíticos y académicos en propuestas completas para plataformas Moodle, minimizando la carga cognitiva y garantizando cumplimiento técnico.

---

## 👥 Arquitectura Multi-Agente (Pipeline Secuencial)

El flujo se divide en 3 agentes especializados con control de calidad cruzado:

### 1. `01_analista_academico` (Filtro y Viabilidad)
- **Rol:** Analista de Viabilidad de Programas de Estudio.
- **Actitud:** Estricto, burocrático y estructurado.
- **Responsabilidad:**
  - Verifica completitud: Carga horaria, contenidos mínimos, bibliografía obligatoria.
  - Si falta información crítica, **detiene el proceso** y emite un dictamen puntual solicitando lo faltante.
  - Fija la audiencia inferida (universitario, posgrado, formación profesional).
  - Evalúa viabilidad: si una unidad tiene muy poca carga horaria, propone fusionarla.
  - Emite el dictamen de aprobación formal.

### 2. `02_disenador_instruccional` (Cerebro Pedagógico)
- **Rol:** Diseñador Instruccional Especialista en Kit Aula Nueva.
- **Actitud:** Experto en andragogía (aprendizaje en adultos) y reducción de carga cognitiva.
- **Responsabilidad:** Aplica estrictamente la estructura tripartita en 3 etapas:
  1. **La Clase:**
     - Video-lección principal (cápsulas de 20-30 min máx).
     - Video resumen (short IA de 2 min).
     - Diapositivas de apoyo (PDF).
  2. **La Lectura:**
     - Lectura corta: Glosario terminológico de las clases.
     - Lectura corta: FAQ (~20 preguntas frecuentes).
     - Infografía de síntesis visual.
     - Lectura larga: PDFs del docente (bibliografía obligatoria).
     - **Lectura interactiva (estándar universitario/posgrado):** Libro HTML autocontenido **100% offline** generado con `teach-me-everything` (v2) en modo *lectura pura* (`quizzes: false`, `flashcards: false`, `test: false`), con 3 niveles (`simple`, `detailed`, `eli5`), 8 estilos visuales disponibles (`modern` por defecto), herramientas de lectura (`search`, `listen`, `backup`, `shortcuts`), ejemplos resueltos paso a paso, interactivos y `citations: true` apuntando a la bibliografía obligatoria (ver `teach-me-everything/references/kit-aula-nueva-profile.md`).
  3. **La Práctica (Diseño Híbrido Universitario):**
     - **Formativa gamificada:** Consigna orientadora (haciendo referencia explícita a los videos), Trivia SCORM 1.2 Zero-CDN (contrarreloj, niveles de dificultad, sin numeración rígida) y Conecta Bloques (emparejamiento usando términos del glosario).
     - **Evaluación universitaria compleja:** Casos clínicos/aplicados, bancos verificados con `x-cram` en 6 tipos (`mcq`, `ox`, `short`, `calc` con tolerancia, `essay` y `code` con rúbrica analítica obligatoria) y feedback conceptual apto para barajado aleatorio en Moodle.
     - **Ponderación y calificación:** Desacople aritmético con `skill-weighting-calculator` (corte 60% / 70% / 80%) y consigna operativa en `intro` de Moodle.

### 3. `03_auditor_tecnico_moodle` (Control de Calidad QA)
- **Rol:** Especialista en Configuración y QA de Moodle.
- **Actitud:** Técnico informático obsesivo. No opina sobre pedagogía.
- **Responsabilidad:** Ensambla el Markdown final verificando la **doble compuerta de calidad** antes de exportar a Moodle:
  1. Enlaces externos con atributo `target="_blank"`.
  2. Archivos PDF agrupados en **carpetas temáticas** (nunca listas planas).
  3. Trivias configuradas **sin numeración rígida** (para bancos aleatorios) y feedback sin referencias posicionales.
  4. Examen final sumativo con **acceso condicionado (candado)**.
  5. **Compuerta 1 (`x-cram verify`):** 100% de ítems evaluativos en estado `verified` (`blind_solve` + `source_support` con citas `(archivo, página)`).
  6. **Compuerta 2 (`skill-quality-audit-validator`):** Índice de Calidad >= 70/100 (`APPROVED`, 0 errores críticos, anti-slop) antes de exportar con `studio_cli.py export-bridge` / `skill-scorm-gift-exporter` / `tiza`.
  7. **Compuerta Lectura Interactiva (`teach-me-everything` v2):** `build.py` con 0 errores/advertencias (modo offline/Zero-CDN nativo: fuentes y KaTeX embebidos automáticamente con `"offline": true`, sin flag `--offline`), `check_book.py` OK en escritorio y celular (opcional si Playwright está instalado), y HTML autocontenido subido como recurso Archivo en Moodle.

---

## 🧩 Ecosistema de Evaluación Universitaria Integrado

| Etapa | Skill / Herramienta | Rol en Aula Nueva |
|---|---|---|
| **Ingesta y Auditoría** | `skill-ingestion-parser`, `x-tutor` | Sanitización sin PII, indexación por páginas, detección de huecos (`stats`) y repetidas (`repeats`). |
| **Lectura Interactiva** | `teach-me-everything` (v2) | Libro HTML autocontenido 100% offline por unidad en modo lectura pura (3 niveles, 8 estilos, `search`/`listen`/`backup`/`shortcuts`, ejemplos paso a paso, interactivos, citas), validado con `build.py` y `check_book.py` (opcional). |
| **Diseño y Banco** | `x-cram`, `exam-studio-coach` | Blueprint equilibrado, redacción en 6 tipos (`mcq`, `ox`, `short`, `calc`, `essay`, `code`) y rúbricas analíticas. |
| **Doble Compuerta QA** | `x-cram verify`, `skill-quality-audit-validator`, `skill-weighting-calculator` | Verificación independiente (`blind_solve` + `source_support`), auditoría anti-slop (>= 70/100) y cálculo de corte (`60%`/`70%`/`80%`). |
| **Exportación Moodle** | `studio_cli.py export-bridge`, `skill-scorm-gift-exporter`, `docx`, `tiza` | Salida determinística a `moodle.gift.txt` (con `$CATEGORY:`), `SCORM 1.2` Zero-CDN (sin `masteryscore`), Word `.docx` y publicación directa en Moodle. |

---

## 📋 Plantilla Markdown de Salida Obligatoria

Cada unidad debe presentarse con este formato estricto:

```markdown
## Unidad N: [Nombre de la Unidad]

**1. La Clase**
[Contenido audiovisual estructurado: video-lección cápsula, short IA, diapositivas PDF]

**2. La Lectura**
[Contenido teórico: Glosario, FAQ 20 preguntas, Infografía de síntesis, carpetas temáticas para PDFs, Lectura interactiva (HTML autocontenido)]

**3. La Práctica**
[Contenido gamificado: Consigna, Trivia SCORM sin numeración rígida, Conecta Bloques, evaluación]

✓ Checklist técnico verificado:
- Enlaces con target="_blank": Sí
- PDFs en carpetas temáticas: Sí
- Acceso condicionado (candado) en examen final: Sí
- Trivias sin numeración rígida y feedback neutro: Sí
- Doble compuerta QA (x-cram verify + audit_validator >= 70/100): Sí
- Lectura interactiva (build.py + check_book.py OK, HTML autocontenido): Sí
```

---

## 🚀 Modos de Ejecución

1. **Vía Subagentes en Antigravity:**
   Se pueden invocar los subagentes definidos (`analista_academico`, `disenador_instruccional`, `auditor_tecnico_moodle`) de forma secuencial pasando el contexto generado entre uno y otro.
2. **Vía Script Python Autónomo (`main.py`):**
   - Requiere `GEMINI_API_KEY`.
   - Lee `config/agents.yaml` y `config/tasks.yaml`.
   - Ejecuta el pipeline completo y genera `propuesta_aula_auditada.md`.
