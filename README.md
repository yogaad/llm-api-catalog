# llm-api-catalog

![Providers](https://img.shields.io/badge/providers-40-blue)
![Operations](https://img.shields.io/badge/operations-84-blue)
![License](https://img.shields.io/badge/license-MIT-green)

An open, machine-readable catalog of **verified AI API providers** — chat completion,
text-to-image, text-to-video, and text-to-speech — with the details you actually need
before writing code: base URL, free / trial / paid status, published rate limits, the
official API-key page, and whether the API can be called **directly from a browser**
(CORS status).

This catalog is the data behind **[My Playground](https://exort.imeijistudio.org/playground/)**,
a bring-your-own-key page where every provider below can be tried live, in the browser,
with your own API key.

- 🌐 Playground: https://exort.imeijistudio.org/playground/
- 👤 Maintainer's portfolio: https://exort.imeijistudio.org
- 📦 Machine-readable data: [`providers.json`](providers.json)

## Contents

- **40 providers · 84 verified operations** — chat 28 · image 19 providers (36 operations) · video 8 · speech 12
- **9 providers with a genuine ongoing free tier**, plus several one-time trials
- Every entry cross-checked against official documentation and real browser calls

## Providers

### Chat completion

| Provider | Pricing | Rate limit (summary) | API key |
|---|---|---|---|
| [Agnes AI](https://apihub.agnes-ai.com/v1) | paid | Public reference: text ±20 RPM | [Get a key](https://platform.agnes-ai.com/) |
| [AI21](https://api.ai21.com/studio/v1) | trial | One-time $10 trial credit (no card); official rate limits: 10 RPS · 200 RPM (Jamba models) | [Get a key](https://studio.ai21.com) |
| [Anthropic](https://api.anthropic.com) | paid | — | [Get a key](https://console.anthropic.com) |
| [Cerebras](https://api.cerebras.ai/v1) | trial | Trial $5 (30 days, payment method required): gpt-oss-120b 5 RPM · 30K uncached TPM / 90… | [Get a key](https://cloud.cerebras.ai) |
| [Cloudflare Workers AI](https://api.cloudflare.com/client/v4/accounts/{ACCOUNT_ID}/ai) | free | Free: 10,000 Neurons/day (Workers Free plan); text models max 300 RPM | [Get a key](https://dash.cloudflare.com) |
| [Cohere](https://api.cohere.com/v2) | trial | Trial keys: max 1,000 calls/month · Chat 20 RPM (trial) vs 500 RPM (production) | [Get a key](https://dashboard.cohere.com/api-keys) |
| [DeepSeek](https://api.deepseek.com) | paid | Concurrency limits 2,500 (Flash) / 500 (V4-Pro); no RPM published | [Get a key](https://platform.deepseek.com) |
| [Fireworks AI](https://api.fireworks.ai/inference/v1) | paid | — | [Get a key](https://fireworks.ai) |
| [FriendliAI](https://api.friendli.ai/serverless/v1) | paid | — | [Get a key](https://suite.friendli.ai) |
| [Google Gemini](https://generativelanguage.googleapis.com/v1beta) | free | Per-model limits are shown in Google AI Studio; no public rate-limit table is published… | [Get a key](https://aistudio.google.com/apikey) |
| [Groq](https://api.groq.com/openai/v1) | free | Free plan: 30 RPM · 1,000 requests/day · 8,000 TPM · 200,000 tokens/day per model | [Get a key](https://console.groq.com) |
| [Hugging Face](https://router.huggingface.co/v1) | paid | — | [Get a key](https://huggingface.co/settings/tokens/new?ownUserPermissions=inference.serverless.write&tokenType=fineGrained) |
| [Hyperbolic](https://api.hyperbolic.ai/inference/v1) | paid | — | [Get a key](https://app.hyperbolic.ai/settings/api-keys) |
| [MiniMax](https://api.minimax.io/v1) | paid | — | [Get a key](https://platform.minimax.io) |
| [Mistral AI](https://api.mistral.ai/v1) | paid | Rate limits are shown only in the Mistral console | [Get a key](https://console.mistral.ai/api-keys) |
| [ModelScope](https://api-inference.modelscope.cn/v1) | free | Free via daily Magicube credits (200/day + 50/day after linking Alibaba Cloud); ±0.5–2… | [Get a key](https://modelscope.cn/my/myaccesstoken) |
| [Moonshot / Kimi](https://api.moonshot.ai/v1) | paid | — | [Get a key](https://platform.kimi.ai) |
| [Novita AI](https://api.novita.ai) | paid | — | [Get a key](https://novita.ai) |
| [NVIDIA NIM](https://integrate.api.nvidia.com/v1) | paid | — | [Get a key](https://build.nvidia.com) |
| [OpenAI](https://api.openai.com/v1) | paid | — | [Get a key](https://platform.openai.com/api-keys) |
| [OpenRouter](https://openrouter.ai/api/v1) | free | Free tier: 20 RPM · 50 requests/day (:free models); 1,000 requests/day after ≥$10 total… | [Get a key](https://openrouter.ai/keys) |
| [OVHcloud AI Endpoints](https://oai.endpoints.kepler.ai.cloud.ovh.net/v1) | free | Anonymous without a key: 2 RPM per model; with a key: 400 RPM per project | [Get a key](https://www.ovh.com/manager) |
| [Pollinations](https://gen.pollinations.ai) | paid | Legacy publishable key: 1 pollen/IP/hour | [Get a key](https://enter.pollinations.ai) |
| [SambaNova](https://api.sambanova.ai/v1) | free | Free tier: 20 RPM · 20 requests/day · 200,000 tokens/day per model | [Get a key](https://cloud.sambanova.ai/apis) |
| [SiliconFlow](https://api.siliconflow.com/v1) | free | Free models have fixed per-model limits; new accounts (tier L0): 1,000 RPM · 40,000 TPM | [Get a key](https://cloud.siliconflow.com/account/ak) |
| [Together AI](https://api.together.ai/v1) | paid | Paid only — no free trial; a minimum $15 credit purchase is required before you can cre… | [Get a key](https://api.together.ai) |
| [xAI (Grok)](https://api.x.ai/v1) | paid | — | [Get a key](https://console.x.ai) |
| [Z.ai (GLM)](https://api.z.ai/api/paas/v4) | paid | — | [Get a key](https://z.ai) |

### Text to image

| Provider | Pricing | Rate limit (summary) | API key |
|---|---|---|---|
| [Agnes AI](https://apihub.agnes-ai.com/v1) | paid | Public reference: text ±20 RPM | [Get a key](https://platform.agnes-ai.com/) |
| [Cloudflare Workers AI](https://api.cloudflare.com/client/v4/accounts/{ACCOUNT_ID}/ai) | free | Free: 10,000 Neurons/day (Workers Free plan); text models max 300 RPM | [Get a key](https://dash.cloudflare.com) |
| [Fireworks AI](https://api.fireworks.ai/inference/v1) | paid | — | [Get a key](https://fireworks.ai) |
| [Google Gemini](https://generativelanguage.googleapis.com/v1beta) | free | Per-model limits are shown in Google AI Studio; no public rate-limit table is published… | [Get a key](https://aistudio.google.com/apikey) |
| [Hugging Face](https://router.huggingface.co/v1) | paid | — | [Get a key](https://huggingface.co/settings/tokens/new?ownUserPermissions=inference.serverless.write&tokenType=fineGrained) |
| [MiniMax](https://api.minimax.io/v1) | paid | — | [Get a key](https://platform.minimax.io) |
| [Novita AI](https://api.novita.ai) | paid | — | [Get a key](https://novita.ai) |
| [OpenAI](https://api.openai.com/v1) | paid | — | [Get a key](https://platform.openai.com/api-keys) |
| [Pollinations](https://gen.pollinations.ai) | paid | Legacy publishable key: 1 pollen/IP/hour | [Get a key](https://enter.pollinations.ai) |
| [Together AI](https://api.together.ai/v1) | paid | Paid only — no free trial; a minimum $15 credit purchase is required before you can cre… | [Get a key](https://api.together.ai) |
| [xAI (Grok)](https://api.x.ai/v1) | paid | — | [Get a key](https://console.x.ai) |
| [Z.ai (GLM)](https://api.z.ai/api/paas/v4) | paid | — | [Get a key](https://z.ai) |
| [Black Forest Labs](https://api.bfl.ai/v1) | paid | Concurrency limits: 24 (standard) · 6 (kontext-max); result URLs expire after ±10 minut… | [Get a key](https://dashboard.bfl.ai) |
| [fal.ai](https://fal.run) | paid | — | [Get a key](https://fal.ai/dashboard/keys) |
| [Ideogram](https://api.ideogram.ai) | paid | — | [Get a key](https://ideogram.ai/platform) |
| [Recraft](https://external.api.recraft.ai/v1) | paid | 100 images/minute · 5 requests/second | [Get a key](https://www.recraft.ai/app/api/api-keys) |
| [Replicate](https://api.replicate.com/v1) | paid | — | [Get a key](https://replicate.com/account/api-tokens) |
| [Segmind](https://api.segmind.com/v1) | paid | 60 RPM (pay-as-you-go) | [Get a key](https://platform.segmind.com/api-keys) |
| [Stability AI](https://api.stability.ai) | trial | 25 one-time free credits on signup; official rate limit: 150 requests per 10 seconds | [Get a key](https://platform.stability.ai/dashboard/api-keys) |

### Text to video

All video APIs here are asynchronous: submit a job, poll for the result, then play/download.

| Provider | Pricing | Rate limit (summary) | API key |
|---|---|---|---|
| [Google Gemini](https://generativelanguage.googleapis.com/v1beta) | free | Per-model limits are shown in Google AI Studio; no public rate-limit table is published… | [Get a key](https://aistudio.google.com/apikey) |
| [MiniMax](https://api.minimax.io/v1) | paid | — | [Get a key](https://platform.minimax.io) |
| [Novita AI](https://api.novita.ai) | paid | — | [Get a key](https://novita.ai) |
| [xAI (Grok)](https://api.x.ai/v1) | paid | — | [Get a key](https://console.x.ai) |
| [Black Forest Labs](https://api.bfl.ai/v1) | paid | Concurrency limits: 24 (standard) · 6 (kontext-max); result URLs expire after ±10 minut… | [Get a key](https://dashboard.bfl.ai) |
| [fal.ai](https://fal.run) | paid | — | [Get a key](https://fal.ai/dashboard/keys) |
| [Replicate](https://api.replicate.com/v1) | paid | — | [Get a key](https://replicate.com/account/api-tokens) |
| [Runway](https://api.dev.runwayml.com) | paid | — | [Get a key](https://dev.runwayml.com) |

### Text to speech

| Provider | Pricing | Rate limit (summary) | API key |
|---|---|---|---|
| [Google Gemini](https://generativelanguage.googleapis.com/v1beta) | free | Per-model limits are shown in Google AI Studio; no public rate-limit table is published… | [Get a key](https://aistudio.google.com/apikey) |
| [Groq](https://api.groq.com/openai/v1) | free | Free plan: 30 RPM · 1,000 requests/day · 8,000 TPM · 200,000 tokens/day per model | [Get a key](https://console.groq.com) |
| [Hugging Face](https://router.huggingface.co/v1) | paid | — | [Get a key](https://huggingface.co/settings/tokens/new?ownUserPermissions=inference.serverless.write&tokenType=fineGrained) |
| [MiniMax](https://api.minimax.io/v1) | paid | — | [Get a key](https://platform.minimax.io) |
| [Novita AI](https://api.novita.ai) | paid | — | [Get a key](https://novita.ai) |
| [OpenAI](https://api.openai.com/v1) | paid | — | [Get a key](https://platform.openai.com/api-keys) |
| [Pollinations](https://gen.pollinations.ai) | paid | Legacy publishable key: 1 pollen/IP/hour | [Get a key](https://enter.pollinations.ai) |
| [Together AI](https://api.together.ai/v1) | paid | Paid only — no free trial; a minimum $15 credit purchase is required before you can cre… | [Get a key](https://api.together.ai) |
| [Cartesia](https://api.cartesia.ai) | paid | — | [Get a key](https://cartesia.ai) |
| [Deepgram](https://api.deepgram.com) | trial | $200 free credit on signup (no card); Aura-2 $0.030/1,000 characters; max 2,000 charact… | [Get a key](https://console.deepgram.com) |
| [ElevenLabs](https://api.elevenlabs.io) | free | Free tier: 10,000 credits/month (±10 minutes of speech); free ±10 RPM · 2 concurrent | [Get a key](https://elevenlabs.io) |
| [PlayHT](https://api.play.ht) | trial | Free plan: 1,000 TTS characters | [Get a key](https://play.ht/studio/api-access) |

## Using the data

`providers.json` is a plain JSON array — fetch it, import it, build on it:

```json
{
  "name": "Groq",
  "base_url": "https://api.groq.com/openai/v1",
  "categories": ["chat", "tts"],
  "pricing": "free",
  "rate_limit": "Free plan: 30 RPM · 1,000 requests/day · 8,000 TPM · 200,000 tokens/day per model",
  "api_key_url": "https://console.groq.com",
  "browser_cors": "verified",
  "notes": "Genuine ongoing free plan, no payment method required."
}
```

Field reference:

| Field | Meaning |
|---|---|
| `name` | Provider display name |
| `base_url` | API base URL from the official docs |
| `categories` | Any of `chat`, `image`, `video`, `tts` |
| `pricing` | `free` (ongoing free tier) · `trial` (one-time credit) · `paid` |
| `rate_limit` | Published limit summary, or `null` when the provider does not publish one |
| `api_key_url` | Official page to create an API key, or `null` |
| `browser_cors` | `verified` · `readable-errors` (partial) · `blocked` · `unverified` |
| `notes` | Gotchas worth knowing, or `null` |

A dependency-free helper is included:

```bash
python3 check.py                    # summary: counts per category + free providers
python3 check.py --free             # free / trial providers only
python3 check.py --category image   # filter by category
python3 check.py --ping Groq        # lightweight reachability check of a base URL
```

A static, filterable web view lives in [`index.html`](index.html) (works on GitHub Pages).

## How this was verified

Nothing here is copied from listicles. Each provider was checked against its
**official documentation** (base URL, auth style, models, key page), its official
pricing / rate-limit pages where they exist, and — because the Playground calls these
APIs straight from the visitor's browser — **real browser calls**: a provider only
earns `browser_cors: "verified"` when an independent live CORS test or an actual
Playground request proved a browser can call it. Statuses:

- `verified` — browser calls proven to work
- `readable-errors` — partial CORS (preflight passes; some error responses are not readable from the browser)
- `blocked` — no CORS support; a proxy is required
- `unverified` — documented, but not yet proven from a browser

Fields that could not be verified are stated as such (`null`), never guessed.
Snapshot: 2026-12-09. Providers change pricing and limits often — the API-key and
docs links above are the source of truth.

## Skipped / retired

Deliberately **not** in the catalog:

- **GitHub Models** — retired 30 July 2026, including its inference API.
- **Stability AI video** — the hosted Stable Video Diffusion API was discontinued
  24 July 2025. Stability remains in the catalog for images.
- **Kling (direct API)** — two incompatible API generations (legacy AK/SK JWT vs the
  new API-key design) coexist; not listed until the surface settles. Kling models are
  reachable through aggregators such as fal.ai / Replicate.
- **Perplexity (legacy Sonar chat completions)** — that API ended 27 Sep 2026 and was
  replaced by a differently-shaped Agent API.

## License

MIT — see [`LICENSE`](LICENSE). The catalog data is free to reuse; a link back is appreciated.

---

Maintained by **Yoga** (Backend & LLM Engineer) — [portfolio](https://exort.imeijistudio.org) ·
[My Playground](https://exort.imeijistudio.org/playground/)
