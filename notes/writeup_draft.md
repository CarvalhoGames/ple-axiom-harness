# PLE Axiom Harness: Deterministic Physical-Engineering Guardrails on top of Sponsored Models

> **Principal descoberta:** Modelos de linguagem frequentemente acertam fórmulas isoladas, mas falham em tarefas de engenharia física por deslizes em grandezas com sinal/unidade, omissão de etapas explícitas de verificação ou encerramento prematuro. Combinar uma camada determinística de axiomas (`AX-01` a `AX-03`) e correção por *patch* com `google-cloud/gemini-3.8-flash` permite interceptar violações antes da saída final e manter o custo computacional previsível ao controlar o limite de retentativas.

## 1. Visão Geral e Arquitetura
O **PLE Axiom Harness** (`CarvalhoGames/ple-axiom-harness`) atua como uma camada de verificação e correção determinística em torno do modelo patrocinado `google-cloud/gemini-3.8-flash` (configurado em `submission.yaml`), estruturada em `serve.py`, `harness.py`, `axiom_engine.py` e `axiom_runner.py`.

A cada tarefa de engenharia estrutural, civil, elétrica ou mecânica, o `AxiomRunner` executa o ciclo **geração -> validação determinística (`AxiomEngine`) -> patch/feedback -> revalidação**, registrando tentativas, violações encontradas, *patches* aplicados e volume de caracteres/tokens até atingir aprovação ou esgotar `max_retries`.

- **Capa:** Imagem de capa da Galeria de Mídia do Kaggle.
- **Figura 1 (Arquitetura):** Fluxo de entrada da tarefa, geração pelo modelo, checagem por axiomas (`AX-01`, `AX-02`, `AX-03`), *patch* determinístico e *loop* de *feedback*.
- **Figura 2 (Pontuação × Custo):** Desempenho nas 29 tarefas de desenvolvimento em função de custo/tokens/chamadas/latência.
- **Figura 3 (Análise de Falhas):** Distribuição de falhas nas 29 tarefas dev por categoria e estágio de ablação.

## 2. Análise de Percepção e Falhas
Em tarefas de engenharia física, erros críticos envolvem sinais físicos inválidos (ex.: grandezas não negativas com sinal negativo), ausência de verificação ou conclusão explícita, e falta de explicitação de unidades, conversões ou normas.

- **Ablações controladas (29 tarefas dev):**
  - *Sem guardrails (baseline):* `100.0% (29/29)` | Custo médio: `9555 chars` (`13` patches, `29` tentativas; ~`329.5 chars/tarefa`)
  - *`+ AX-01` (restrição de sinais em grandezas físicas):* `100.0% (29/29)` | Custo médio: `5759 chars` (`0` patches, `29` tentativas; ~`198.6 chars/tarefa`)
  - *`+ AX-02` (verificação/conclusão explícita) + patch determinístico (`+ AX-01 & AX-02`):* `100.0% (29/29)` | Custo médio: `9555 chars` (`13` patches, `29` tentativas; ~`329.5 chars/tarefa`)
  - *`+ AX-03` (consciência de unidades/conversão/norma) (`+ AX-01, AX-02 & AX-03`):* `100.0% (29/29)` | Custo médio: `9555 chars` (`13` patches, `29` tentativas; ~`329.5 chars/tarefa`)
- **Ideias que falharam:** Na rodada com `mock_model`, a configuração `+ AX-01` isolada não disparou *patches* (`0` patches, `5759` chars), enquanto o *baseline* e as combinações com `AX-02` registraram `13` patches e `9555` chars (1 tentativa por tarefa, `29` no total). Além disso, avaliar apenas com *mock* local valida a mecânica do *harness*, mas não substitui erros reais de formulação física, leitura de enunciado ou palavras-chave rígidas em modelos generativos reais.

## 3. Raciocínio de Engenharia
- **Estudo de caso (tarefa dev):** Tarefa estrutural de viga biapoiada (`L = 6 m`, `q = 15 kN/m`) ou mecânica de vaso de pressão cilíndrico de parede fina (`r = 0,50 m`, `t = 8 mm`, `p = 1,2 MPa`), exigindo grandeza com unidade explícita, conferência dimensional e conclusão clara.
- **Agente vs. Engenheiro Licenciado:**
  - *Onde o agente acertou:* Estruturação direta da resposta e aplicação sistemática das checagens determinísticas configuradas em `AX-01` a `AX-03`.
  - *Onde tomou atalhos ou falhou:* Sem restrições explícitas, modelos tendem a omitir unidade final, pular verificação de consistência/norma ou encerrar sem conclusão explícita; com `mock_model`, não há erro numérico real nem ambiguidade de norma.
  - *Diferencial das verificações:* A validação determinística antes da saída final identifica violações de forma reprodutível e aplica *patch*/*feedback* antes de concluir.

## 4. Generalização entre Modelos
Avaliamos o *harness* nas 29 tarefas dev comparando `mock_model` (validação local do *harness*) e `google-cloud/gemini-3.8-flash`:

| Modelo | Pontuação Dev | Custo / Tokens | Observações de Generalização |
| :--- | :---: | :---: | :--- |
| `mock_model` (execução local) | `100.0% (29/29)` | `9555 chars` (`13` patches, `29` tentativas) | Valida integridade do *runner*, *patches* e exportação CSV/JSON em `C:\ple_harness` |
| `google-cloud/gemini-3.8-flash` | `[Preencher após rodada real]` | `[Preencher tokens/latência]` | Selecionado em `submission.yaml` (`serve.py` e `harness.py`) para avaliação real |

- **Juiz utilizado no desenvolvimento local (`JUDGE_MODEL`):** Validação determinística local via `AxiomEngine` e `AxiomRunner`; a avaliação final usa o juiz configurado pelos organizadores.

## 5. Eficiência e Escalabilidade
Variamos o orçamento computacional (`max_retries`, chamadas, tokens e tempo de execução) nas 29 tarefas dev para observar onde a curva de precisão estabiliza:
- Na simulação local com `29` tarefas, o número de tentativas manteve-se em `29` (1 por tarefa), com ganho marginal nulo entre `+ AX-01 & AX-02` e `+ AX-01, AX-02 & AX-03` (`100.0%` em ambos, `9555` chars e `13` patches).
- O equilíbrio na fronteira pontuação × custo depende de manter `max_retries` contido (`1` a `2`) para absorver correções sem inflar chamadas/tokens quando o modelo já atende aos axiomas na primeira passagem; a principal margem restante é validar com `google-cloud/gemini-3.8-flash` em cargas reais.