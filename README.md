<p align="center">
  <img src="assets/banner.svg" alt="Flux 4 / FLUX.4 ComfyUI Custom Nodes by BeatAPI" width="100%" />
</p>

# Flux 4 / FLUX.4 ComfyUI Custom Nodes — Zero-VRAM Cloud Inference (by BeatAPI)

[![CI](https://github.com/BeatAPI/flux-4-comfyui/actions/workflows/ci.yml/badge.svg)](https://github.com/BeatAPI/flux-4-comfyui/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/BeatAPI/flux-4-comfyui?style=flat-square&color=1258ff)](https://github.com/BeatAPI/flux-4-comfyui/releases)
[![Powered by BeatAPI](https://img.shields.io/badge/Powered%20by-BeatAPI-1258ff?style=flat-square)](https://beatapi.io/flux-3-1-image-api)
[![ComfyUI Custom Nodes](https://img.shields.io/badge/ComfyUI-Custom%20Nodes-10b981?style=flat-square)](https://github.com/BeatAPI/flux-4-comfyui)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](LICENSE)

> **Watchlist Notice:** Black Forest Labs has not published a public FLUX 4 API yet. This repository does not fabricate FLUX 4 specs or pricing: it ships production-tested integrations targeting BeatAPI’s live **FLUX 3.1 Image** (`flux-3.1-image`) endpoint today (Fast 1K **$0.015**, Quality 1K **$0.03**, up to 4K, 10 free reference images), with a `BEATAPI_MODEL` override ready for Day-0 switching when FLUX 4 launches.

Run **BeatAPI's Flux 4 / FLUX.4 pipeline** (`flux-3.1-image`) inside ComfyUI with **zero local GPU VRAM** and **zero third-party HTTP dependencies** (built on Python's stdlib `urllib.request`). Local ComfyUI `IMAGE` tensors are encoded to PNG and uploaded automatically via BeatAPI `POST /v1/files`.

- **Model Page & Docs:** [beatapi.io/flux-3-1-image-api](https://beatapi.io/flux-3-1-image-api)
- **66+ Verified Prompt Gallery (EN/ZH/JA):** [beatapi.io/flux-3-1-prompts](https://beatapi.io/flux-3-1-prompts)
- **Official Launch & SDK 3.8.0 Guide:** [What Is FLUX 3.1 Image? Fast vs Quality Modes, Pricing & Prompts](https://beatapi.io/blog/what-is-flux-3-1-image)
- **All BeatAPI Models:** [beatapi.io/models](https://beatapi.io/models)
- **Get a BeatAPI API Key:** [beatapi.io/dashboard/apikeys](https://beatapi.io/dashboard/apikeys)

## Architecture

```mermaid
flowchart LR
  A["ComfyUI Canvas (Local IMAGE Tensors)"] --> B["BeatAPI Flux 4 Custom Nodes"]
  B -->|"Optional local media"| C["POST /v1/files"]
  C -->|"Public HTTPS URL"| B
  B -->|"Idempotency-Key + model=flux-3.1-image"| D["POST /v1/images/tasks"]
  D -->|"task_id"| E["Poll GET /v1/tasks/{id} or Webhook"]
  E -->|"succeeded"| F["PNG / JPEG Image URL + Usage Receipt"]
  E -->|"failed / moderated"| G["100% Automatic Refund"]
```

## Included Node & Parameters (`BeatAPIFlux4ImageNode`)

Category: **`BeatAPI/Flux 4`**


| Input / Output | Direction | Type | Description |
| --- | --- | --- | --- |
| `prompt` | Required | `STRING` | Text-to-image or editing instruction (up to 5,000 chars). |
| `model` | Required | `ENUM` | Selectable live models: `flux-3.1-image`. |
| `resolution` | Required | `ENUM` | Native output size: `1K`, `2K`, `4K`. |
| `aspect_ratio` | Required | `ENUM` | 11 aspect ratios including `1:1`, `16:9`, `9:16`, `21:9`, `auto`. |
| `output_format` | Required | `ENUM` | `jpeg` or `png`. |
| `quality` | Required | `ENUM` | `quality` or `fast`. |
| `reference_image_1` / `reference_image_2` | Optional | `IMAGE` | ComfyUI `IMAGE` tensors uploaded automatically to `POST /v1/files`. |
| `custom_model_override` | Optional | `STRING` | Runtime model override for Day-0 switching without reinstalling nodes. |
| `image` / `image_url` / `task_id` | Output | `IMAGE` / `STRING` | Decoded ComfyUI `IMAGE` tensor ready for `SaveImage`, plus CDN URL & task ID. |

## Installation

### Option 1: Git Clone (Recommended)

```bash
cd ComfyUI/custom_nodes
git clone https://github.com/BeatAPI/flux-4-comfyui.git
cd flux-4-comfyui
pip install -r requirements.txt
```

Restart ComfyUI and search for **`BeatAPI Flux 4`** in the node menu.

### Option 2: API Key Configuration

Create a BeatAPI Bearer key at [beatapi.io/dashboard/apikeys](https://beatapi.io/dashboard/apikeys), then either:
1. Export `BEATAPI_API_KEY="sk-your-beatapi-key"` before launching ComfyUI (recommended so keys are never stored inside saved workflow JSONs), **or**
2. Paste the key directly into the node's optional `api_key` widget for quick testing.

## Ready-to-Import ComfyUI Workflows

Drag and drop any JSON file from [`workflows/`](workflows/) directly onto your ComfyUI canvas:

- [`workflows/text-to-image.json`](workflows/text-to-image.json) — Text-to-image node wired directly into ComfyUI `SaveImage`.
- [`workflows/image-edit.json`](workflows/image-edit.json) — `LoadImage` → BeatAPI reference image editing → `SaveImage` in 2K/4K.

## Production Prompt & Workflow Cookbook (FLUX 3.1 Image / Flux 4 Watchlist)

Live `flux-3.1-image` on BeatAPI pairs **Black Forest Labs' sharpest typography and photorealism** with zero-cost multi-image references:

### Recipe 1: Fast-Draft → Quality-Hero Two-Stage Pipeline
- Iterate composition at `quality: "fast"`, `resolution: "1K"` (**$0.015/img**), then lock the winning prompt at `quality: "quality"`, `resolution: "2K"` (**$0.06/img**) or `4K` (**$0.28/img**):
  > *"Minimalist Swiss exhibition poster for 'AUTUMN ARCHITECTURE 2026', bold grotesque typography in matte black on warm cotton paper, dramatic raking sunlight."*

### Recipe 2: Zero-Cost 10-Reference Style & Brand Editing
- Pass up to 10 public HTTPS reference images (>= 256 px per side) via `images` — reference images are **never billed extra** on `flux-3.1-image`.

### Recipe 3: Exact Aspect Ratio Selection (14 Explicit Ratios)
- `flux-3.1-image` does not use `auto`: pick explicitly from `21:9`, `16:9`, `3:2`, `4:3`, `1:1`, `4:5`, `9:16`, or `1:2`, and choose `output_format: "png"` when lossless edges matter.

## Why Use BeatAPI for Flux 4?

| Capability | BeatAPI (`flux-3.1-image`) | Typical Third-Party Wrappers |
| --- | --- | --- |
| **Verified Pay-As-You-Go Rates** | 1K Fast (flux-3.1-image): **$0.015**/img · 2K Fast (flux-3.1-image): **$0.04**/img · 4K Fast (flux-3.1-image): **$0.11**/img | Often marked up or bundled into expiring credits |
| **Pricing Benchmark** | Direct Black Forest Labs FLUX 3.1 Fast & Quality pricing with 10 free reference images and unified BeatAPI billing | Opaque credit multipliers |
| **Failed / Moderated Jobs** | **100% automatic refund** to balance | Frequently non-refundable |
| **Idempotency & Retries** | Native `Idempotency-Key` header prevents duplicate charges | Rare or manual |
| **Unified Multi-Model Gateway** | One Bearer key unlocks image, video, audio, and LLM routes on `api.beatapi.io` | Separate keys & schemas per vendor |
| **Zero-Code Day-0 Upgrade** | Override `BEATAPI_MODEL` when next-gen model ID ships | Hardcoded routes require rewrites |

## Verified Live BeatAPI Pricing

| Tier | BeatAPI Rate | Notes |
| --- | --- | --- |
| `1K Fast (flux-3.1-image)` | **$0.015** / image | Fast mode, up to 10 reference images at $0 extra |
| `2K Fast (flux-3.1-image)` | **$0.04** / image | Fast mode at native 2K |
| `4K Fast (flux-3.1-image)` | **$0.11** / image | Fast mode at native 4K |
| `1K Quality (flux-3.1-image)` | **$0.03** / image | Max detail & typography mode |
| `2K Quality (flux-3.1-image)` | **$0.06** / image | Max detail at native 2K |
| `4K Quality (flux-3.1-image)` | **$0.28** / image | Studio 4K Quality mode |

## Live Gateway Contract & Practical Notes

- **Gateway Base URL:** `https://api.beatapi.io`
- **Create Task Endpoint:** `POST /v1/images/tasks`
- **Task Status Endpoint:** `GET /v1/tasks/{task_id}`
- **Media Upload Endpoint:** `POST /v1/files` (raw binary body + exact `Content-Type` + explicit `Content-Length`)
- **Default Live Model:** `flux-3.1-image` (selectable live models: `flux-3.1-image`)
- Supports two explicit `quality` tiers: `"quality"` (default, strongest typography & micro-detail) and `"fast"` (up to 60% cheaper at 4K).
- Up to 10 reference images (each >= 256 px per side) can be supplied via `images` for editing or composition at $0 extra charge.
- No `"auto"` aspect ratio — text-to-image defaults to `"1:1"` and supports 14 explicit ratios from `"21:9"` to `"1:2"`.
- Supports `output_format: "jpeg"` (default) or `"png"` with automatic 100% refunds on failed jobs.

## Troubleshooting & HTTP Status Codes

| HTTP Status | Meaning | How to Fix |
| --- | --- | --- |
| `401 Unauthorized` | Missing or invalid `BEATAPI_API_KEY` | Generate or rotate your Bearer key at [beatapi.io/dashboard/apikeys](https://beatapi.io/dashboard/apikeys). |
| `402 Payment Required` | Insufficient USD balance for selected tier | Top up your BeatAPI balance; failed jobs are refunded automatically. |
| `413 / 415` | Upload file exceeds size limit or unsupported MIME | Keep images/audio ≤ 50 MB and videos ≤ 100 MB; send raw bytes with exact `Content-Type` & `Content-Length`. |
| `422 Unprocessable Entity` | Parameter outside live model contract | Verify resolution, aspect ratio, duration, and reference counts against the live model spec. |
| `429 Too Many Requests` | Short-term burst rate limit hit | Respect `Retry-After` and reuse the same `Idempotency-Key` when retrying safely. |
| `status: "failed"` | Upstream render or safety check failed | Inspect `task.error.message`; BeatAPI automatically refunds failed tasks. |

## Frequently Asked Questions (FAQ)

### 1. Is Flux 4 / FLUX.4 officially released yet?
No. Black Forest Labs (FLUX) has not launched a confirmed public `flux-4` API endpoint yet. Rather than shipping fake placeholders, this ComfyUI custom node pack runs today against BeatAPI’s live **`flux-3.1-image`** production route and lets you switch on Day 0 via `BEATAPI_MODEL`.

### 2. How much does it cost to run Flux 4 via BeatAPI?
Live FLUX 3.1 Image on BeatAPI: Fast 1K $0.015 · 2K $0.04 · 4K $0.11; Quality 1K $0.03 · 2K $0.06 · 4K $0.28 (up to 10 refs free). There is no monthly seat subscription—you only pay for succeeded output images.

### 3. How do I switch models when a new Flux 4 model ID launches?
Set `BEATAPI_MODEL=<new-model-id>` (or pass the `model` parameter directly in your ComfyUI custom node pack). Because BeatAPI normalizes `POST /v1/images/tasks` and `GET /v1/tasks/{task_id}`, your integration keeps working without rewriting request or polling logic.

### 4. Does this support multi-image editing and 4K output?
Yes. Live `flux-3.1-image` supports text-to-image and multi-image editing with up to **10 reference images** at **1K, 2K, and 4K** in PNG or JPEG format.

### 5. Do I get charged if a generation fails or hits content moderation?
No. BeatAPI automatically refunds 100% of the task charge when a job ends in `failed` or `canceled` status, and every `POST` request includes an `Idempotency-Key` to prevent duplicate billing on network retries.

### 6. Do I need a local GPU with high VRAM to run these ComfyUI nodes?
No. All inference runs remotely on BeatAPI’s infrastructure. Your ComfyUI machine only converts input `IMAGE` tensors to PNG and uploads them to `POST /v1/files` using Python’s built-in `urllib.request` (zero extra HTTP dependencies).

## Running Tests

```bash
python3 -m unittest discover -s tests -v
```

Verifies node registration (`NODE_CLASS_MAPPINGS`), input schema integrity, URL extraction, and all workflow JSON files without making live network calls.

## Related BeatAPI Projects

- **Live BeatAPI Model Page & Playground:** [beatapi.io/flux-3-1-image-api](https://beatapi.io/flux-3-1-image-api)
- **FLUX 3.1 Prompts Gallery:** [beatapi.io/flux-3-1-prompts](https://beatapi.io/flux-3-1-prompts)
- **BeatAPI/awesome-flux-3-1-prompts:** [github.com/BeatAPI/awesome-flux-3-1-prompts](https://github.com/BeatAPI/awesome-flux-3-1-prompts)
- **What Is FLUX 3.1 Image?:** [beatapi.io/blog/what-is-flux-3-1-image](https://beatapi.io/blog/what-is-flux-3-1-image)
- **MCP Server (Claude / Cursor / Glama):** [BeatAPI/flux-4-mcp](https://github.com/BeatAPI/flux-4-mcp)
- **n8n Community Node:** [BeatAPI/n8n-nodes-flux-4](https://github.com/BeatAPI/n8n-nodes-flux-4)
- **Python / Node.js / cURL Starter Kit:** [BeatAPI/flux-4-api](https://github.com/BeatAPI/flux-4-api)
- **BeatAPI CLI & Agent Skill:** [BeatAPI/beatapi-cli](https://github.com/BeatAPI/beatapi-cli) · [BeatAPI/beatapi-skill](https://github.com/BeatAPI/beatapi-skill)

## License

MIT — see [LICENSE](LICENSE).
