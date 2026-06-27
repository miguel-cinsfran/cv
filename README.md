# CV — Miguel Ángel Insfrán

Currículum en **HTML + CSS** que se genera como **PDF accesible (etiquetado / PDF-UA)**
usando Chrome en modo headless. El mismo archivo sirve además como CV web.

## Por qué este enfoque

- **El PDF queda etiquetado y accesible** (encabezados, orden de lectura, idioma).
  Coherente con un perfil de accesibilidad — y a diferencia de ReportLab, que en su
  versión libre no puede generar PDFs etiquetados.
- **Editar es simple y navegable con lector de pantalla**: el contenido vive en HTML
  semántico (`<h1>`, `<h2>`, `<section>`, `<ul>`), no enterrado en código.
- **Control total del diseño** vía CSS, y reutilizable como página web.

## Estructura

```
cv.html                 ← CONTENIDO (lo que editás normalmente)
assets/cv.css           ← Diseño: paleta, tipografía, layout
assets/fonts/           ← Fraunces (display) + Public Sans (texto)
foto_carnet_2026.jpeg   ← Foto del encabezado (opcional)
build.py                ← Genera el PDF con Chrome/Edge headless
CV_Miguel_Angel_Insfran_2026.pdf  ← Salida
```

## Generar el PDF

```bash
uv run build.py          # genera el PDF
uv run build.py --open   # genera y lo abre
```

No requiere dependencias de Python: solo Chrome o Edge instalado.

## Editar

- **Texto, experiencia, skills:** editá `cv.html`.
- **Foto:** reemplazá `foto_carnet_2026.jpeg`. Si no existe, aparece un monograma.
- **Colores / tipografía / tamaños:** `assets/cv.css` (bloque `:root` al inicio).
- **Tamaño de hoja:** por defecto **oficio (216 × 330 mm)**. Para A4, cambiá
  `--page-w/--page-h` en `:root` y el `size` de la regla `@page` a `210mm 297mm`.

## Verificar accesibilidad del PDF

```bash
# debe listar StructElem, StructTreeRoot, MarkInfo, Marked true, Lang
grep -aoE "/(MarkInfo|StructTreeRoot|Marked true|Lang|StructElem)" CV_Miguel_Angel_Insfran_2026.pdf | sort | uniq -c
```
