# Sandbox image: every step that runs untrusted (LLM-generated) code, plus the
# deterministic tools. The host orchestrator invokes it with `docker run
# --network none` and the resource limits in configs/experiment.yaml.
#
# Pinned for the main run (plan Task 19): base image by digest, apt versions, every Python
# package, and the cppitertools commit. Ubuntu keeps only the newest version of a package in
# each archive pocket, so a later rebuild may fail on a superseded pin; the built image's id is
# recorded in every run's provenance.
FROM ubuntu:24.04@sha256:68ee22004a9109b44973313b02ff7b1de250f1de0f5ecb628d73f579aaff33ac

ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
        g++=4:13.2.0-7ubuntu1 \
        g++-13=13.3.0-6ubuntu2~24.04.1 gcc-13=13.3.0-6ubuntu2~24.04.1 cpp-13=13.3.0-6ubuntu2~24.04.1 \
        libstdc++-13-dev=13.3.0-6ubuntu2~24.04.1 libgcc-13-dev=13.3.0-6ubuntu2~24.04.1 \
        libasan8=14.2.0-4ubuntu2~24.04.1 libubsan1=14.2.0-4ubuntu2~24.04.1 liblsan0=14.2.0-4ubuntu2~24.04.1 \
        git=1:2.43.0-1ubuntu7.4 ca-certificates=20260816ubuntu0.24.04.1 \
        python3.12=3.12.3-1ubuntu0.17 python3.12-venv=3.12.3-1ubuntu0.17 \
    && rm -rf /var/lib/apt/lists/*

# cppitertools: header-only runtime dependency of py2many's C++ output.
RUN git clone https://github.com/ryanhaining/cppitertools.git /opt/include/cppitertools \
    && git -C /opt/include/cppitertools checkout --quiet 531b3d753d2bbfe3b0ababe61c2e95e965c54a66

# Tool environment, kept separate from the system Python.
COPY requirements.txt /tmp/requirements.txt
RUN python3.12 -m venv /opt/tools \
    && /opt/tools/bin/pip install --no-cache-dir -r /tmp/requirements.txt
ENV PATH="/opt/tools/bin:${PATH}"

# Unprivileged user; task directories are bind-mounted at /work.
# ubuntu:24.04 ships a uid-1000 `ubuntu` user; replace it.
RUN userdel -r ubuntu 2>/dev/null || true; useradd --create-home --uid 1000 runner
USER runner
WORKDIR /work
