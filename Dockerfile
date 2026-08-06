FROM python:3.11-slim AS builder

WORKDIR /build

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential curl \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

# تثبيت الحزم بصيغة Wheels بدون تقنية Mount
RUN pip install --upgrade pip && \
    pip wheel --wheel-dir /build/wheels -r requirements.txt

FROM python:3.11-slim AS runtime

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends curl \
    && rm -rf /var/lib/apt/lists/*

COPY --from=builder /build/wheels /wheels
COPY --from=builder /build/requirements.txt .

RUN pip install --no-cache-dir --root-user-action=ignore -r requirements.txt

RUN rm -rf /wheels

COPY . .