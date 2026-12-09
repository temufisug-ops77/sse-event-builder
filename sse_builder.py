"""RFC-compliant Server-Sent Events (SSE) frame serializer."""
from __future__ import annotations

import json
from typing import Any


def format_sse_frame(
    data: str | dict[str, Any],
    event: str | None = None,
    event_id: str | None = None,
    retry_ms: int | None = None,
) -> str:
    lines: list[str] = []
    if event_id is not None:
        lines.append(f"id: {event_id}")
    if event is not None:
        lines.append(f"event: {event}")
    if retry_ms is not None:
        lines.append(f"retry: {int(retry_ms)}")
    payload = json.dumps(data, ensure_ascii=False) if isinstance(data, dict) else str(data)
    for row in payload.splitlines() or [""]:
        lines.append(f"data: {row}")
    lines.append("")
    return "\n".join(lines) + "\n"


def heartbeat_comment(label: str = "keepalive") -> str:
    return f": {label}\n\n"
