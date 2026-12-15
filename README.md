# 📜 Viral Finder Bíblia

Radar automático de vídeos e canais novos sobre **Mistérios da Bíblia, Jesus Histórico, Provas Históricas / Arqueologia e Profecias** (PT + EN + ES).

## Critérios

| Critério | Regra |
|---|---|
| Idade do canal | ≤ 180 dias |
| Idade do vídeo | ≤ 30 dias |
| Duração | ≥ 8 minutos (`medium` + `long`) |
| Views mínimas | ≥ 15.000 views |
| Velocidade | ≥ 500 views/dia |
| Idiomas | 🇧🇷 PT + 🇺🇸 EN + 🇪🇸 ES |
| Excluídos | Orações, louvores, terços, cultos/missas ao vivo, músicas para dormir, podcasts, vlogs, reacts, gameplays e `#shorts` |
| Frequência | Diário (09h BRT) |
| Consumo estimado | ~3.600 units/execução (limite diário gratuito: 10.000) |

## Setup no GitHub

1. Crie um repositório público no GitHub chamado `viral-finder-biblia`
2. Suba este projeto para o repositório (`main`)
3. Em **Settings → Secrets and variables → Actions → New repository secret**, adicione `YOUTUBE_API_KEY`
4. Em **Settings → Pages**, selecione **Source: GitHub Actions**
5. Vá em **Actions → 📜 Viral Finder Bíblia → Run workflow**
