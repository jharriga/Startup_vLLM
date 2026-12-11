# Startup_vLLM
Collection of scripts and procedures to record vLLM-cpu startup time intervals  

USAGE  
1) Start a vLLM-cpu container image in Console Window #1  
sut# podman run --rm -it --entrypoint /bin/bash --ipc=host --security-opt seccomp=unconfined -e VLLM_CPU_KVCACHE_SPACE=40 -e VLLM_LOGGING_LEVEL=INFO -v ~/.cache/huggingface:/root/.cache/huggingface "docker.io/vllm/vllm-openai-cpu:v0.21.0"  
3) Get name of running container in Console Window #2  
    sut# podman ps  
4) Copy python test-script to running container in Console Window #2  
   sut# podman cp ./container_cold_warm.py <name>:/tmp/test.py
5) Execute testrun in Console Window #1  
   container# python3 /tmp/test.py  
6) Sample output  
   MODEL: RedHatAI/Meta-Llama-3.1-8B-Instruct-quantized.w8a8  
> run-type: COLD  
Total Engine Startup:        84.32 s  
** Loading weights took seconds -> Seconds: 0.33  
** Model loading took GiB memory and seconds -> Memory: 11.45 | Seconds: 1.420698  
** Initial profiling/warmup run took s -> Seconds: 0.82  
** init engine profile,createkvcache,warmupmodel took s -> Seconds: 43.95  
> run-type: WARM  
Total Engine Startup:        54.36 s  
** Loading weights took seconds -> Seconds: 0.34  
** Model loading took GiB memory and seconds -> Memory: 12.69 | Seconds: 1.408591  
** Initial profiling/warmup run took s -> Seconds: 0.84  
** init engine profile,createkvcache,warmupmodel took s -> Seconds: 29.17  

   
