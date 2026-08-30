# Vibe Sandbox

> Isolated execution environment for untrusted skill scripts.

## Build

```bash
docker build -t vibe-sandbox security/sandbox/
```

## Usage

The platform invokes the sandbox automatically when a skill script must run.
You should not need to invoke it manually. If you do:

```bash
docker run --rm \
  --network=none \
  --memory=512m \
  --cpus=1 \
  -v /tmp/sandbox/<skill>:/home/sandbox \
  -e VIBE_TIMEOUT=60 \
  vibe-sandbox /home/sandbox/script.py
```

## Policy

| Capability | Default |
|------------|---------|
| Network | denied (`--network=none`) |
| Filesystem | `/home/sandbox` only |
| Memory | 512 MB |
| CPU | 1 core |
| Timeout | 60 seconds |
| User | non-root (`sandbox`) |
