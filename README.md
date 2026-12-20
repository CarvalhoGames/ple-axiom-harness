# -
Deterministic Axiom Engine harness for the Google PLE challenge using google-cloud models, validation checks, and generated artifacts.

## Auditoria e Fallback Determinístico (Offline)

- **Notebook principal (Colab):** https://colab.research.google.com/github/CarvalhoGames/ple-axiom-harness/blob/main/notes/deterministic_local_fallback.ipynb
- **Ficheiro no repositório:** `notes/deterministic_local_fallback.ipynb` (branch `main`)
- **Modo padrão:** `live_api=False` e `LAUNCH_GRADIO=0` (sem abertura automática de UI nem chamadas *live*), com logs em `/tmp/ple_harness_logs` (Colab) ou `\tmp\ple_harness_logs` (local).

### Estado da telemetria
- **`notes/telemetry_sim.json` (reconciliado):** 2 registos reais de viga em balanço (`accepted=true`, `attempts=2`, `patches_applied=2`). O resumo não é inflacionado para `6/6`.
- **`notes/telemetry_live.json` (`LIVE`):** `BLOQUEADO/AUSENTE` — ausência intencional para validar o *fallback* offline e falhas anteriores de modo *live* (`402` / `UnicodeEncodeError`).
- **Notas de domínio revistas:** `Q4` (`attempts=2`, `patches_applied=2`) e convenção de sinal em `Q5` alinhadas ao relatório/PDF.

### Revisões adiadas
- `notes/ablations_sim.csv` foi mantido fora do *commit* de fecho deste notebook para ser tratado num ciclo de revisão seguinte.

# PLE Axiom Harness

Deterministic Axiom Engine harness for the Google PLE challenge using google-cloud models, validation checks, and generated artifacts.

## Auditoria e Fallback Determinístico (Offline)

- **Notebook principal (Colab):** https://colab.research.google.com/github/CarvalhoGames/ple-axiom-harness/blob/main/notes/deterministic_local_fallback.ipynb
- **Ficheiro no repositório (GitHub):** https://github.com/CarvalhoGames/ple-axiom-harness/blob/main/notes/deterministic_local_fallback.ipynb (`notes/deterministic_local_fallback.ipynb`, branch `main`)
- **Modo padrão:** `live_api=False` e `LAUNCH_GRADIO=0` (sem abertura automática de UI nem chamadas *live*), com logs em `/tmp/ple_harness_logs` (Colab) ou `\tmp\ple_harness_logs` (local).

### Estado da telemetria
- **`notes/telemetry_sim.json` (reconciliado):** 2 registos reais de viga em balanço (`accepted=true`, `attempts=2`, `patches_applied=2`). O resumo não é inflacionado para `6/6`.
- **`notes/telemetry_live.json` (`LIVE`):** `BLOQUEADO/AUSENTE` — ausência intencional para validar o *fallback* offline e falhas anteriores de modo *live* (`402` / `UnicodeEncodeError`).
- **Notas de domínio revistas:** `Q4` (`attempts=2`, `patches_applied=2`) e convenção de sinal em `Q5` alinhadas ao relatório/PDF.

### Revisões adiadas
- `notes/ablations_sim.csv` foi mantido fora do *commit* de fecho deste notebook para ser tratado num ciclo de revisão seguinte.

### Checklist de fechamento da entrega
- [x] Alinhar resumo do PDF ao conteúdo real de `telemetry_sim.json` (2 registos visíveis vs. `6/6`).
- [x] Documentar bloqueio `live_api=True` (`402` / `UnicodeEncodeError`; sem `telemetry_live.json`).
- [x] Rever nota de `Q4` (JSON mostra `attempts=2`, `patches_applied=2`) e sinal de `Q5` no PDF.
- [x] Verificar presença física e tamanho `> 0` do PDF exportado antes do envio.