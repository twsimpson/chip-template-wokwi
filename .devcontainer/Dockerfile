FROM twsimpson/wasi-sdk-sysroot:latest

# Install general build tools
RUN apt-get update && export DEBIAN_FRONTEND=noninteractive && apt-get -y \
      install --no-install-recommends git make ninja-build cmake wget sudo \
      build-essential autoconf autogen automake libtool python3 python3-pip \
      pipx \
    && rm -rf /var/lib/apt/lists/*

# Install Wokwi CLI tool
RUN wget -O /usr/bin/wokwi-cli https://github.com/wokwi/wokwi-cli/releases/download/v0.29.1/wokwi-cli-linuxstatic-x64 && \
    chmod 0755 /usr/bin/wokwi-cli

# Setup Python venv
RUN mkdir -p /tmp/.venv

RUN echo ". /tmp/.venv/bin/activate" >> /root/.bashrc

SHELL [ "/bin/bash", "-l", "-c" ]

ENV PATH=/root/.local/bin:$PATH

# Install uv
RUN pipx install uv && cd /tmp && ~/.local/bin/uv venv

RUN source /tmp/.venv/bin/activate && uv pip install pip

# Install mpremote
RUN /tmp/.venv/bin/pip install mpremote && mkdir -p /root/.config/mpremote && \
    echo 'commands={"wokwi": "connect port:rfc2217://localhost:4000"}' > \
        /root/.config/mpremote/config.py

# Install Micropython stubs
RUN /tmp/.venv/bin/pip install micropython-rp2-pico-stubs
