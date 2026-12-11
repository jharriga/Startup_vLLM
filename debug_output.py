# Script for recording 'vllm bench startup' Metrics and Intervals
# Should be copied & run within a running 'vllm-openai-cpu' container
# Example syntax:
#     podman run --rm -it --entrypoint /bin/bash \
#        --ipc=host  --security-opt seccomp=unconfined \
#        -e VLLM_CPU_KVCACHE_SPACE=40 -e VLLM_LOGGING_LEVEL=INFO \
#        -v ~/.cache/huggingface:/root/.cache/huggingface \
#        "docker.io/vllm/vllm-openai-cpu:v0.31.0"
#    podman cp ./debug_outputV2.py pensive_swanson:/tmp/test.py

import re, subprocess, time, os

def find_metrics(pattern):
  return [
      {k: float(v) for k, v in m.groupdict().items()}
      for m in re.finditer(pattern, log)
  ]

def print_metrics(pattern):
  for i, match in enumerate(find_metrics(pattern), start=1):
    formatted = " | ".join(f"{k}: {v}" for k, v in match.items())
    cleaned = re.sub(r"\s*\(\?P<[^>]+>[^)]*\)", "", pattern)
    print(f"** {cleaned} -> {formatted}")

model = "Qwen/Qwen2.5-7B-Instruct"
##model = "RedHatAI/Llama-3.1-8B-Instruct"
##model = "RedHatAI/Meta-Llama-3.1-8B-Instruct-quantized.w8a8"

print(f"MODEL: {model}")
for runtype in ["COLD", "WARM"]:
  print(f"> run-type: {runtype}")

  t0 = time.perf_counter()
  proc = subprocess.run(
    [
        "python3", "-c",
        f"from vllm import LLM; LLM(model={model!r}, dtype=\"bfloat16\", max_model_len=4096)"
    ],
    capture_output=True, text=True
)
  total = time.perf_counter() - t0
  log = proc.stdout + "\n" + proc.stderr

  print(f"Total Engine Startup:        {total:.2f} s")
  print_metrics(
    r"Loading weights took (?P<Seconds>[0-9.]+)"
    r" seconds"
  )
  print_metrics(
    r"Model loading took (?P<Memory>[0-9.]+) GiB memory and (?P<Seconds>[0-9.]+)"
    r" seconds"
  )
  print_metrics(
    r"Initial profiling/warmup run took (?P<Seconds>[0-9.]+)"
    r" s"
  )
  print_metrics(
    r"init engine \(profile, create kv cache, warmup model\) took (?P<Seconds>[0-9.]+)"
    r" s"
  )

