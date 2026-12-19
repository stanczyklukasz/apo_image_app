ARG UV_VERSION=0.12.22
FROM ghcr.io/astral-sh/uv:${UV_VERSION} AS uv
FROM python:3.14.5-slim-trixie

ENV UV_PYTHON_DOWNLOADS=never \
    UV_LINK_MODE=copy \
    PYTHONUNBUFFERED=1 \
    LANG=C.UTF-8

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        ca-certificates fonts-dejavu-core libdbus-1-3 libegl1 libgl1 libglib2.0-0t64 \
        libxkbcommon-x11-0 libxcb-cursor0 libxcb-icccm4 libxcb-keysyms1 \
        libxcb-render-util0 libxcb-shape0 libxcb-xinerama0 \
        novnc openbox tigervnc-standalone-server tigervnc-tools websockify x11-utils xfonts-base \
    && rm -rf /var/lib/apt/lists/* \
    && useradd --create-home --uid 1000 --user-group apo \
    && install -d -o apo -g apo /shared

WORKDIR /opt/apo
COPY --from=uv /uv /usr/local/bin/uv
COPY .python-version pyproject.toml uv.lock README.md ./
RUN uv sync --locked --no-dev --no-install-project --no-cache
COPY app/src/ app/src/
RUN uv sync --locked - \
    -no-dev --no-editable --no-cache
COPY resources/ resources/
COPY docker/start.sh /usr/local/bin/apo-start
RUN sed -i 's/\r$//' /usr/local/bin/apo-start && chmod 0755 /usr/local/bin/apo-start

ENV DISPLAY=:1 QT_QPA_PLATFORM=xcb
USER apo
WORKDIR /shared
EXPOSE 6080

HEALTHCHECK --interval=10s --timeout=4s --start-period=15s \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:6080/vnc.html', timeout=2).close()"

ENTRYPOINT ["/usr/local/bin/apo-start"]
