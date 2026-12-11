# LLM API prices

Current version: December 2026

Reproducible scatter plot of input vs. output token prices for large language model APIs from six providers (OpenAI, Anthropic, Google, xAI, DeepSeek, Mistral).

## Contents

```
data/llm_api_prices_2026-12.csv   one row per model: prices, pricing notes, source URL, access date
src/plot_prices.py                 generates the figure from the CSV
figures/llm_api_prices_2026-12.png final plot (18 models)
report.md                          short written summary
```

## Regenerate

```bash
pip install -r requirements.txt
python src/plot_prices.py
```

## Data conventions

- Prices are USD per million tokens, **standard (on-demand) tier**, as listed on each vendor's own pricing page on 2026-12-11.
- Batch, flex, fast/priority, cached input and regional-endpoint surcharges are ignored.
- Where a vendor has tiered pricing, the base tier is used and the condition is recorded in `pricing_note` (e.g. Claude Haiku 5.5 ≤100K-token prompts, DeepSeek peak hours).
- To update: edit the CSV (prices, source URL, access date) and re-run the script. Label positions are cosmetic and live in the `LABELS` dict in the script.

## Sources

| Provider | Source |
|---|---|
| OpenAI | https://developers.openai.com/api/docs/pricing (+ model pages for GPT-6.1 Terra and GPT-6 Luna) |
| Anthropic | https://platform.claude.com/docs/en/about-claude/pricing |
| Google | https://ai.google.dev/gemini-api/docs/pricing |
| xAI | https://docs.x.ai/docs/models |
| DeepSeek | https://api-docs.deepseek.com/quick_start/pricing |
| Mistral | https://docs.mistral.ai/inference/pricing |

## How this report was generated

I asked Claude Opus 5.5 to update a similar figure I had created with Google Gemini:
"Create a project that has all data to regenerate this plot, with reference to the sources.
Add important models that now are missing. Create the final plot and write a short report."
