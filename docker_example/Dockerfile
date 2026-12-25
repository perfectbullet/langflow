FROM langflowai/langflow:1.14.1@sha256:dc6cfd3439a5996644bfccc0a4ef6cc14c6a1006378a8ebb6a6b4d3353ae1f33

ARG SOURCE_REVISION
LABEL org.opencontainers.image.revision=${SOURCE_REVISION}

RUN PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple uv pip install \
    --index-url https://pypi.tuna.tsinghua.edu.cn/simple --python /app/.venv/bin/python --no-cache \
    "langflow[pgvector]==1.14.1" "lfx-bundles[pgvector,git]==1.2.13"

# Build from the repository root. Refuse to overlay modules from a different release.
RUN printf '%s\n' \
    'a1959fcb421a2dda93276317127f7edd4c698a2d15cc79df26e6300e6d801d7a  /app/.venv/lib/python3.14/site-packages/langflow/utils/schemas.py' \
    'b1b8e4ec20cb66c11f87cd6ea34825fb2dcc516e001b6caa70234f528d10388d  /app/.venv/lib/python3.14/site-packages/lfx/utils/schemas.py' \
    | sha256sum -c -
COPY --chown=1000:0 src/backend/base/langflow/utils/schemas.py /app/.venv/lib/python3.14/site-packages/langflow/utils/schemas.py
COPY --chown=1000:0 src/lfx/src/lfx/utils/schemas.py /app/.venv/lib/python3.14/site-packages/lfx/utils/schemas.py