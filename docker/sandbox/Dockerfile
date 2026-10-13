# Sandbox image: every step that runs untrusted (LLM-generated) code, plus the
# deterministic tools. The host orchestrator invokes it with `docker run
# --network none` and the resource limits in configs/experiment.yaml.
#
# TODO: pin the base image by digest and the apt package versions before the main run.
FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
        g++ clang clang-tidy cmake make git ca-certificates \
        libgc-dev libpcre2-dev \
        python3.12 python3.12-venv python3.12-dev \
    && rm -rf /var/lib/apt/lists/*
# libgc-dev, libpcre2-dev, python3.12-dev: Shed Skin (provisional) and its extension-module builds.

# cppitertools: header-only runtime dependency of py2many's C++ output.
# TODO: pin to a specific commit before the main run.
RUN git clone --depth 1 https://github.com/ryanhaining/cppitertools.git /opt/include/cppitertools

# Tool environment, kept separate from the system Python.
COPY requirements.txt /tmp/requirements.txt
RUN python3.12 -m venv /opt/tools \
    && /opt/tools/bin/pip install --no-cache-dir -r /tmp/requirements.txt
ENV PATH="/opt/tools/bin:${PATH}"

# Unprivileged user; task directories are bind-mounted at /work.
RUN useradd --create-home --uid 1000 runner
USER runner
WORKDIR /work
