# OPTIONAL: self-hosted generation model on Railway, no API cost.
#
# READ THE TRADE-OFF FIRST (see README "Self-hosting the model on Railway"):
# Railway has no GPU. A 7B Q4 model on shared vCPU produces roughly 2-5 tokens
# per second -- a full verdict takes minutes -- and an always-on service with
# enough RAM costs far more per month than the API calls it replaces.
# This exists because it was asked for; measure before committing to it.
#
# Exposes an OpenAI-compatible API, so the Django app needs no code change:
#   LLM_BACKEND=openai
#   LLM_BASE_URL=https://<this-service>.up.railway.app/v1
#   LLM_MODEL=qwen2.5-7b-instruct

FROM ghcr.io/ggml-org/llama.cpp:server

# Qwen2.5 is the best small-model family for Turkish that runs on CPU.
# Drop to 3B (MODEL_FILE=qwen2.5-3b-instruct-q4_k_m.gguf, REPO .../Qwen2.5-3B-Instruct-GGUF)
# if 7B is too slow -- expect noticeably weaker regulatory reasoning.
ENV MODEL_REPO=Qwen/Qwen2.5-7B-Instruct-GGUF \
    MODEL_FILE=qwen2.5-7b-instruct-q4_k_m.gguf \
    CTX_SIZE=8192

CMD /app/llama-server \
      -hf ${MODEL_REPO}:${MODEL_FILE} \
      --host 0.0.0.0 --port ${PORT:-8080} \
      -c ${CTX_SIZE} \
      -t $(nproc) \
      --api-key "${LLAMA_API_KEY:-}"
