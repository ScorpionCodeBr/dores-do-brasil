# Dores do Brasil

Nove problemas documentados do Brasil — e nove projetos abertos de software atacando a fatia que software consegue resolver.

Site: https://scorpioncodebr.github.io/dores-do-brasil/ (português, English, español)

Cada problema tem uma página própria: a dor em linguagem simples, as evidências com fonte e data (valores conforme reportados), o que o software resolve, o que ele **não** resolve — e o projeto construído para ele, com seu progresso na régua da v1.0, seus testes e os links para o site e o código.

| Problema | Projeto | v1.0 |
|---|---|---|
| Filas do SUS e consultas perdidas por falta | Confirma & Repassa | 80% (12/15) |
| Benefício do INSS negado por erro evitável | Benefício Sem Erro | 93% (13/14) |
| Golpes de Pix e WhatsApp | Pausa Antes do Pix | 83% (10/12) |
| CadÚnico: perder o benefício por um prazo | CadÚnico no Prazo | 79% (11/14) |
| Alertas de desastre que ninguém entende | Alerta Claro | 82% (14/17) |
| MEI excluído do Simples sem perceber | MEI em Dia | 80% (12/15) |
| Ônibus sem horário confiável fora das capitais | Ônibus na Hora | 83% (10/12) |
| Fila de creche escondida na gaveta | Fila da Creche | 80% (12/15) |
| Agricultor familiar vendendo sem saber o preço real | Preço Líquido Rural | 79% (11/14) |

## Como o site é construído

O conteúdo vive em `content/pt.json`, `content/en.json` e `content/es.json`. O gerador `tools/build_site.py` produz as páginas estáticas em `pt/`, `en/`, `es/` e o `index.html` raiz (redireciona para o português). Site estático, sem rastreamento.

```bash
python3 tools/build_site.py
python3 -m pytest tests/ -q
```

## Licença e uso aberto

AGPLv3. Todos os projetos apresentados são abertos: qualquer país, órgão, instituição ou empresa pode aplicar e implementar as ideias, no que couber, sem autorização.
