# Approved base image, pinned by immutable @sha256 digest (multi-arch index digest
# for python:3.13-slim-bookworm). Replaces the unpinned, non-reproducible python:latest.
FROM python@sha256:fcbd8dfc2605ba7c2eca646846c5e892b2931e41f6227985154a596f26ab8ed7

# Test dependencies baked into the single environment image so the verifier
# performs no install steps at verify time.
RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

# Only the task input is copied. solution_hint.py is intentionally NOT copied.
COPY access.log /app/access.log
