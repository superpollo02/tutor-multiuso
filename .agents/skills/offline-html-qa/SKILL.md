---
name: offline-html-qa
description: >
  Control de calidad automático para presentaciones HTML5 offline (Zero-CDN) y
  exportaciones desde PPT/PPTX. Usar antes de entregar cualquier archivo HTML
  generado o modificado para verificar paridad audio/diapositiva, ausencia de
  dependencias externas, sintaxis JS, narraciones completas y peso apto para Moodle.
---

# Offline HTML QA (Zero-CDN)

Lista de verificación automática obligatoria antes de entregar cualquier presentación HTML5 en `tutor-multiuso`.

## Cuándo ejecutarla
- Al finalizar la compilación de cualquier `presentacion-*.html` (nueva, narrada o convertida desde `.ppt`/`.pptx`).
- Antes de subir cambios a GitHub o entregar el archivo al usuario.

## Controles obligatorios
1. **Paridad `section` vs. audio**: En versiones narradas, confirmar que la cantidad de `<section>` coincide exactamente con la cantidad de pistas `data:audio/mpeg;base64,`.
2. **Zero-CDN (100% offline)**: Confirmar que no existan `<script src="http...">`, `<link href="http...">` ni `@import url(http...)`.
3. **Imágenes embebidas**: Confirmar que las etiquetas `<img src="...">` usen `data:image/...;base64,` (sin rutas absolutas locales ni `assets/` rotos si es archivo único).
4. **Narraciones válidas**: Verificar que ningún texto de narración sea genérico o vacío (ej. `"Diapositiva X de la presentación."`), ni contenga acotaciones internas de orador (ej. `"El orador"`, `"Contenido visual:"`, `"Lo que va en este paso:"`, `"planteo de origen:"`) ni lea títulos/encabezados internos de las notas al inicio de la locución. Revisar que en `.pptx` se haya leído `"content"` y `"notes"`.
5. **Sintaxis JavaScript**: Comprobar que los bloques `<script>` inline no tengan errores de sintaxis (`node --check` sobre un archivo temporal o validación en Python/JS).
6. **Peso para Moodle y optimización de imágenes (regla obligatoria)**: Redimensionar y comprimir automáticamente las imágenes extraídas de `.pptx` antes de embeberlas en Base64 (máx. `1600 px` en el lado mayor, JPEG calidad `78–82`, preservando PNG solo para capturas pequeñas o logos con transparencia si no inflan el peso). Alertar si el HTML final supera **10 MB**.

## Script rápido de verificación (PowerShell / Python)
```powershell
python -c "import re, pathlib; p=pathlib.Path('<archivo.html>'); t=p.read_text(encoding='utf-8'); mb=round(p.stat().st_size/1024/1024,2); print('MB:', mb, '| sections:', len(re.findall(r'<section\b', t)), '| audio:', t.count('data:audio/mpeg;base64,'), '| img:', t.count('<img '), '| data_img:', t.count('data:image/'), '| http_refs:', len(re.findall(r'(?:src|href)=[\"'\'']https?://', t)))"
```

## Criterios de aprobación
- `http_refs == 0`
- `img == data_img`
- En versiones narradas: `sections == audio`
- Si `MB > 10`: informar explícitamente al usuario y ofrecer versión optimizada antes de subir a Moodle.
