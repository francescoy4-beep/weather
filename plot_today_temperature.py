#!/usr/bin/env python3
"""Plot today's hourly temperature from Open-Meteo and save it as an image."""

from __future__ import annotations

import argparse
from datetime import datetime
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.dates as mdates
import matplotlib.pyplot as plt

from open_meteo_today import fetch_today_hourly_weather


def plot_temperature(data: dict, output_path: Path) -> None:
    hourly = data["hourly"]
    units = data.get("hourly_units", {})

    times = [datetime.fromisoformat(value) for value in hourly["time"]]
    temperatures = hourly["temperature_2m"]
    temperature_unit = units.get("temperature_2m", "°C")

    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(times, temperatures, marker="o", linewidth=2, color="#d94f30")
    ax.fill_between(times, temperatures, min(temperatures), color="#f4a261", alpha=0.18)

    ax.set_title("Today's Hourly Temperature")
    ax.set_xlabel("Time")
    ax.set_ylabel(f"Temperature ({temperature_unit})")
    ax.grid(True, linestyle="--", alpha=0.35)

    ax.xaxis.set_major_locator(mdates.HourLocator(interval=2))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
    fig.autofmt_xdate()

    min_temp = min(temperatures)
    max_temp = max(temperatures)
    ax.annotate(
        f"Max {max_temp}{temperature_unit}",
        xy=(times[temperatures.index(max_temp)], max_temp),
        xytext=(0, 12),
        textcoords="offset points",
        ha="center",
        color="#8f2d1f",
    )
    ax.annotate(
        f"Min {min_temp}{temperature_unit}",
        xy=(times[temperatures.index(min_temp)], min_temp),
        xytext=(0, -18),
        textcoords="offset points",
        ha="center",
        color="#2f5d7c",
    )

    fig.tight_layout()
    fig.savefig(output_path, dpi=160)
    plt.close(fig)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Open-Meteo API로 오늘의 시간별 기온 그래프를 저장합니다."
    )
    parser.add_argument("--latitude", type=float, default=37.5665, help="위도")
    parser.add_argument("--longitude", type=float, default=126.9780, help="경도")
    parser.add_argument(
        "--timezone",
        default="Asia/Seoul",
        help="IANA 타임존 이름. 예: Asia/Seoul, America/New_York",
    )
    parser.add_argument(
        "--output",
        default="today_temperature.png",
        help="저장할 이미지 파일 경로",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    data = fetch_today_hourly_weather(
        latitude=args.latitude,
        longitude=args.longitude,
        timezone=args.timezone,
    )
    output_path = Path(args.output)
    plot_temperature(data, output_path)
    print(f"Saved graph to {output_path}")


if __name__ == "__main__":
    main()
