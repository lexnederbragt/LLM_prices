# LLM API prices, December 2026 – short report

*Prices accessed 2026-12-11 from vendor pricing pages. All figures are USD per million tokens, standard tier.*

![LLM API prices, December 2026](figures/llm_api_prices_2026-12.png)

## Scope and method

The figure covers 18 current text models from six providers: OpenAI, Anthropic, Google, xAI, DeepSeek and Mistral. Each price was taken from the vendor's own pricing page and is the standard on-demand rate. Some prices come with conditions: DeepSeek's are peak-hour rates (off-peak is half price); Gemini 3.8 Flash's $0.75 / $3.75 is a promotional rate that doubles to $1.50 / $7.50 on 1 January 2027; and Claude Haiku 5.5's $0.10 / $0.50 applies only to prompts up to 100K tokens (longer prompts cost $0.50 / $2.50). Claude Mythos 5.2 is not shown because it has the same price as Claude Fable 5.2.

## Key observations

**The US big three price in lockstep.** OpenAI, Anthropic and Google have converged on near-identical price points at each tier: $8 / $40 at the frontier (GPT-6.2 Astra, Claude Fable 5.2), $4 / $20 for the next tier (Claude Opus 5.5, Gemini 4 Carbon), $2 / $10 in the mid-range (GPT-6.2 Sol, Claude Sonnet 5.5), and $0.10 / $0.50 at the budget end (GPT-6 Luna, Claude Haiku 5.5). Every model from these three vendors except Gemini 3.5 Flash-Lite sits exactly on the line where output costs 5× input.

**Challengers undercut on output tokens.** xAI, DeepSeek and Mistral all sit below the 5× line, with output costing 3–4× input. That matters most for output-heavy work such as reasoning, code generation and long-form writing. Grok 4.7 matches Claude Sonnet 5.5 and GPT-6.2 Sol on input ($2) but costs 40% less on output ($6 vs. $10).

**The price range spans two orders of magnitude.** The frontier models cost 80× more per token than the cheapest tier. With a typical 3:1 input-to-output mix, the blended price ranges from $16 per million tokens (Astra, Fable) to $0.20 (Luna, Haiku). Mistral Small 4 ($0.26 blended) and DeepSeek V4.1 Flash ($0.53, or about $0.26 off-peak) are close to the budget tier.

| Tier | Models | Input | Output | Blended (3:1) |
|---|---|---:|---:|---:|
| Frontier | GPT-6.2 Astra, Claude Fable 5.2 | $8.00 | $40.00 | $16.00 |
| High | Claude Opus 5.5, Gemini 4 Carbon | $4.00 | $20.00 | $8.00 |
| | Gemini 4 Neon | $3.00 | $15.00 | $6.00 |
| Mid | GPT-6.2 Sol, Claude Sonnet 5.5 | $2.00 | $10.00 | $4.00 |
| | Gemini 4 Hydrogen | $1.50 | $7.50 | $3.00 |
| | Grok 4.7 | $2.00 | $6.00 | $3.00 |
| | GPT-6.1 Terra | $1.00 | $5.00 | $2.00 |
| | DeepSeek V4 Pro (peak) | $1.32 | $3.96 | $1.98 |
| Low | Gemini 3.8 Flash (promo) | $0.75 | $3.75 | $1.50 |
| | Mistral Large 4 | $0.70 | $2.10 | $1.05 |
| | Gemini 3.5 Flash-Lite | $0.30 | $2.50 | $0.85 |
| | DeepSeek V4.1 Flash (peak) | $0.30 | $1.20 | $0.53 |
| Budget | Mistral Small 4 | $0.15 | $0.60 | $0.26 |
| | GPT-6 Luna, Claude Haiku 5.5 | $0.10 | $0.50 | $0.20 |

## Limitations

List price per token is only part of the cost. The real cost of a task also depends on how many tokens each model uses for the same text and for reasoning, and on discounts (batch processing typically gives 50% off, and cached input costs much less). Anthropic notes, for example, that its newer tokenizer produces about 30% more tokens for the same text. Comparing models fairly means measuring cost per completed task, not cost per token. The tiers above are price bands, not quality rankings.

## Sources

- OpenAI: <https://developers.openai.com/api/docs/pricing>, <https://developers.openai.com/api/docs/models/gpt-6.1-terra>, <https://developers.openai.com/api/docs/models/gpt-6-luna>
- Anthropic: <https://platform.claude.com/docs/en/about-claude/pricing>
- Google: <https://ai.google.dev/gemini-api/docs/pricing>
- xAI: <https://docs.x.ai/docs/models>
- DeepSeek: <https://api-docs.deepseek.com/quick_start/pricing>
- Mistral: <https://docs.mistral.ai/inference/pricing>
