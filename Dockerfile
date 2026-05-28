FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive
ENV VENV_PATH=/opt/venv
ENV PATH="${VENV_PATH}/bin:$PATH"

RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    python3-venv \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

RUN python3 -m venv ${VENV_PATH}

WORKDIR /app

COPY requirements.txt .

RUN pip install --upgrade pip \
    && pip install -r requirements.txt \
    && python -m spacy download en_core_web_lg

COPY . .

RUN useradd -m appuser \
    && chown -R appuser:appuser /app ${VENV_PATH}

USER appuser

EXPOSE 10000

CMD gunicorn app:app --bind 0.0.0.0:${PORT:-10000}
