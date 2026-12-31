# Dolores de Brasil (Dores do Brasil)

Nueve problemas documentados de Brasil — y nueve proyectos abiertos de software que atacan la parte que el software sí puede resolver.

Sitio: https://scorpioncodebr.github.io/dores-do-brasil/ (español, português, English)

Cada problema tiene su propia página: el dolor en lenguaje simple, las evidencias con fuente y fecha (valores según lo reportado), lo que el software resuelve, lo que **no** resuelve — y el proyecto construido para él, con su avance en la regla de la v1.0, sus pruebas y los enlaces al sitio y al código.

| Problema | Proyecto | v1.0 |
|---|---|---|
| Filas del SUS y consultas perdidas por inasistencia | Confirma & Repassa | 80% (12/15) |
| Beneficios del INSS denegados por errores evitables | Benefício Sem Erro | 93% (13/14) |
| Estafas por Pix y WhatsApp | Pausa Antes do Pix | 83% (10/12) |
| CadÚnico: perder el beneficio por un plazo | CadÚnico no Prazo | 79% (11/14) |
| Alertas de desastre que nadie entiende | Alerta Claro | 82% (14/17) |
| MEI excluidos del Simples sin darse cuenta | MEI em Dia | 80% (12/15) |
| Autobús sin horario confiable fuera de las capitales | Ônibus na Hora | 83% (10/12) |
| Fila de guardería escondida en un cajón | Fila da Creche | 80% (12/15) |
| Agricultor familiar vendiendo sin saber el precio real | Preço Líquido Rural | 79% (11/14) |

## Cómo se construye el sitio

El contenido vive en `content/pt.json`, `content/en.json` y `content/es.json`. El generador `tools/build_site.py` produce las páginas estáticas en `pt/`, `en/`, `es/` y el `index.html` raíz (redirige al portugués). Sitio estático, sin rastreo.

```bash
python3 tools/build_site.py
python3 -m pytest tests/ -q
```

## Licencia y uso abierto

AGPLv3. Todos los proyectos presentados son abiertos: cualquier país, órgano, institución o empresa puede aplicar e implementar las ideas, en lo que corresponda, sin autorización.
