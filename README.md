# Pains of Brazil (Dores do Brasil)

Nine documented problems of Brazil — and nine open software projects attacking the slice that software can actually solve.

Site: https://scorpioncodebr.github.io/dores-do-brasil/ (English, português, español)

Each problem has its own page: the pain in plain language, the evidence with source and date (figures as reported), what the software solves, what it does **not** solve — and the project built for it, with its v1.0 ruler progress, its tests and links to the site and the code.

| Problem | Project | v1.0 |
|---|---|---|
| SUS queues and appointments lost to no-shows | Confirma & Repassa | 80% (12/15) |
| INSS benefits denied over avoidable errors | Benefício Sem Erro | 93% (13/14) |
| Pix and WhatsApp scams | Pausa Antes do Pix | 83% (10/12) |
| CadÚnico: losing the benefit over a deadline | CadÚnico no Prazo | 79% (11/14) |
| Disaster alerts nobody understands | Alerta Claro | 82% (14/17) |
| MEIs excluded from Simples without noticing | MEI em Dia | 80% (12/15) |
| No reliable bus timetable outside the capitals | Ônibus na Hora | 83% (10/12) |
| Creche queues hidden in a drawer | Fila da Creche | 80% (12/15) |
| Family farmers selling without knowing the real price | Preço Líquido Rural | 79% (11/14) |

## How the site is built

Content lives in `content/pt.json`, `content/en.json` and `content/es.json`. The generator `tools/build_site.py` produces the static pages in `pt/`, `en/`, `es/` and the root `index.html` (redirects to Portuguese). Static site, no tracking.

```bash
python3 tools/build_site.py
python3 -m pytest tests/ -q
```

## Licence and open use

AGPLv3. All projects presented are open: any country, organ, institution or company may apply and implement the ideas, as applicable, without authorization.

Leia em português: [README.pt-BR.md](README.pt-BR.md) · Léelo en español: [README.es.md](README.es.md)
