from __future__ import annotations

from pathlib import Path


def plot_history(history: dict[int, int], title: str, output_path: str | Path) -> None:
    output_path = Path(output_path)
    if not history:
        raise ValueError("history is empty")

    times = sorted(history)
    values = [history[ts] for ts in times]
    max_value = max(values)
    width, height = 960, 360
    padding = 50

    def scale_x(index: int) -> float:
        if len(times) == 1:
            return padding + (width - 2 * padding) / 2
        span = len(times) - 1
        return padding + index * (width - 2 * padding) / span

    def scale_y(value: int) -> float:
        if max_value == 0:
            return height - padding
        return height - padding - (value / max_value) * (height - 2 * padding)

    points = [
        f"{scale_x(idx):.2f},{scale_y(value):.2f}"
        for idx, value in enumerate(values)
    ]

    svg_lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">',
        f'<rect width="100%" height="100%" fill="white"/>',
        f'<text x="{width/2}" y="24" text-anchor="middle" font-size="16">{title}</text>',
        f'<line x1="{padding}" y1="{height - padding}" x2="{width - padding}" y2="{height - padding}" stroke="#333"/>',
        f'<line x1="{padding}" y1="{padding}" x2="{padding}" y2="{height - padding}" stroke="#333"/>',
        f'<polyline fill="none" stroke="#0074d9" stroke-width="2" points="{" ".join(points)}"/>',
    ]

    for idx, value in enumerate(values):
        x = scale_x(idx)
        y = scale_y(value)
        svg_lines.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="2" fill="#0074d9"/>')

    svg_lines.append("</svg>")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(svg_lines), encoding="utf-8")
