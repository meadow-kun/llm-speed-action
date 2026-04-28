# llm-speed-action

Run [`llm-speed bench`](https://llm-speed.com) in CI, upload a signed run to
[llm-speed.com](https://llm-speed.com), and post the result back to the PR.

## Quick start (hosted API, no GPU needed)

GitHub-hosted runners do not have GPUs. The simplest workflow uses the
`hosted-api` backend to benchmark a remote inference endpoint such as
OpenRouter:

```yaml
# .github/workflows/llm-speed.yml
name: llm-speed
on: [pull_request]
permissions:
  pull-requests: write
jobs:
  bench:
    runs-on: ubuntu-latest
    steps:
      - uses: meadow-kun/llm-speed-action@v1
        with:
          model: qwen/qwen3-coder-next
          backend: hosted-api
        env:
          OPENROUTER_API_KEY: ${{ secrets.OPENROUTER_API_KEY }}
```

## Self-hosted runner (real value)

If your repo already pays for a self-hosted GPU runner, point the action at
your local backend. The benchmark runs on your hardware and the result
becomes a signed datapoint for that GPU + model combo on llm-speed.com.

```yaml
jobs:
  bench:
    runs-on: [self-hosted, gpu]
    steps:
      - uses: meadow-kun/llm-speed-action@v1
        with:
          model: mlx-community/Qwen2.5-7B-Instruct-4bit
          backend: mlx
          workload: chat-short
          api-key: ${{ secrets.LLM_SPEED_KEY }}
```

The runner must already have the backend installed (`mlx`, `vllm`,
`llama.cpp`, `exllamav2`, or a running `ollama` daemon). The action only
auto-installs `mlx` on macOS as a convenience.

## Inputs

| Input | Required | Default | Notes |
|---|---|---|---|
| `model` | yes | — | Model identifier for the chosen backend. |
| `backend` | yes | — | One of `ollama`, `llama.cpp`, `vllm`, `mlx`, `exllamav2`, `hosted-api`. |
| `api-base` | no | `https://api.llm-speed.com` | Override for self-hosted llm-speed deployments. |
| `api-key` | no | (empty) | Submitter key. Leave empty to upload anonymously. |
| `anon` | no | `false` | Force anonymous mode (no signing key). |
| `workload` | no | `quick` | Workload preset name. |
| `comment-on-pr` | no | `true` | Post the result back as a PR comment. |

## Outputs

| Output | Description |
|---|---|
| `run-id` | The `r_xxxx` slug. |
| `decode-tps` | Decode tokens-per-second (numeric). |
| `run-url` | Permalink to the run page. |
| `badge-url` | Permalink to the badge SVG. |

## Privacy / anonymous mode

Set `anon: true` (or leave `api-key` empty) to upload without a stable
signing identity. Uploads are still public — runs go on llm-speed.com under
a fresh ephemeral key. See [llm-speed.com/privacy](https://llm-speed.com/privacy)
for the full policy.

If you do not want any upload at all, do not use this action; run
`llm-speed bench` directly with `--no-upload`.

## Required permissions

For the PR-comment step the workflow must grant `pull-requests: write`:

```yaml
permissions:
  pull-requests: write
```

## License

Apache-2.0.
