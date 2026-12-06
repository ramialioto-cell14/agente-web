# Agente de desarrollo web

Este repo contiene el agente (skills en `.claude/skills/`) y las webs de prueba (`sites/`).

## Convenciones
- Stack: HTML, CSS y JavaScript sencillos, sin frameworks ni build. Cada web en `sites/<nombre>/index.html`.
- Publicación: GitHub Pages despliega la carpeta `sites/` en cada push a `main`
  (URL: https://ramialioto-cell14.github.io/agente-web/<nombre>/).
- Idioma de los contenidos: español, salvo que se pida otro.

## Flujo para cada web
1. Diseño: aplicar la skill `frontend-design`.
2. Construcción: HTML semántico, responsive, `lang`, `viewport`, `title`, `alt` en imágenes.
3. Prueba: `webapp-testing` (capturas y errores de consola). En este entorno, lanzar Chromium con
   `executable_path="/opt/pw-browsers/chromium-1243/chrome-linux64/chrome"` si `launch()` falla.
4. Revisión: `web-design-guidelines` y `web-quality-audit`
   (`bash .claude/skills/web-quality-audit/scripts/analyze.sh sites/<nombre>`).
5. Corregir lo encontrado, añadir la web al índice `sites/index.html`, commit y push.

## Origen de las skills (no editar; actualizar desde upstream)
- anthropics/skills @ c82f95b: frontend-design, webapp-testing
- addyosmani/web-quality-skills @ afa8da9 (MIT): web-quality-audit, accessibility, seo, performance, core-web-vitals, best-practices
- vercel-labs/agent-skills @ 5a37a63 (MIT): web-design-guidelines
