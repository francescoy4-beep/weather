#!/usr/bin/env python3
"""Weather search web app powered by Open-Meteo."""

from __future__ import annotations

import base64
import io
import json
import os
from datetime import datetime
from urllib.parse import urlencode
from urllib.request import urlopen

os.environ.setdefault("MPLCONFIGDIR", "/tmp/matplotlib")

import matplotlib

matplotlib.use("Agg")

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from flask import Flask, render_template, request

from open_meteo_today import WEATHER_CODES, fetch_today_hourly_weather


GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"

app = Flask(__name__, static_folder="public", static_url_path="")


def search_location(query: str) -> dict | None:
    params = {
        "name": query,
        "count": 1,
        "language": "ko",
        "format": "json",
    }
    url = f"{GEOCODING_URL}?{urlencode(params)}"

    with urlopen(url, timeout=10) as response:
        payload = json.load(response)

    results = payload.get("results", [])
    return results[0] if results else None


def build_temperature_chart(data: dict) -> str:
    hourly = data["hourly"]
    units = data.get("hourly_units", {})

    times = [datetime.fromisoformat(value) for value in hourly["time"]]
    temperatures = hourly["temperature_2m"]
    temperature_unit = units.get("temperature_2m", "°C")

    fig, ax = plt.subplots(figsize=(11, 5.2))
    fig.patch.set_facecolor("#ffffff")
    ax.set_facecolor("#fbfbf9")

    ax.plot(times, temperatures, marker="o", linewidth=2.4, color="#d95f39")
    ax.fill_between(times, temperatures, min(temperatures), color="#f2b079", alpha=0.22)

    ax.set_title("Today's Hourly Temperature", fontsize=16, pad=14)
    ax.set_xlabel("Time")
    ax.set_ylabel(f"Temperature ({temperature_unit})")
    ax.grid(True, linestyle="--", alpha=0.3)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    ax.xaxis.set_major_locator(mdates.HourLocator(interval=2))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
    fig.autofmt_xdate(rotation=0)

    buffer = io.BytesIO()
    fig.tight_layout()
    fig.savefig(buffer, format="png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    buffer.seek(0)

    return base64.b64encode(buffer.read()).decode("ascii")


def build_hourly_rows(data: dict) -> list[dict]:
    hourly = data["hourly"]
    rows = []

    for index, time_value in enumerate(hourly["time"]):
        weather_code = hourly["weather_code"][index]
        rows.append(
            {
                "time": datetime.fromisoformat(time_value).strftime("%H:%M"),
                "temperature": hourly["temperature_2m"][index],
                "humidity": hourly["relative_humidity_2m"][index],
                "rain_probability": hourly["precipitation_probability"][index],
                "wind_speed": hourly["wind_speed_10m"][index],
                "weather": WEATHER_CODES.get(weather_code, f"코드 {weather_code}"),
            }
        )

    return rows


@app.route("/", methods=["GET", "POST"])
def index():
    context = {
        "query": "",
        "location": None,
        "chart": None,
        "rows": [],
        "error": None,
    }

    if request.method == "POST":
        query = request.form.get("location", "").strip()
        context["query"] = query

        if not query:
            context["error"] = "위치를 입력해주세요."
            return render_template("index.html", **context)

        try:
            location = search_location(query)
            if location is None:
                context["error"] = "입력한 위치를 찾을 수 없습니다."
                return render_template("index.html", **context)

            timezone = location.get("timezone", "auto")
            weather_data = fetch_today_hourly_weather(
                latitude=location["latitude"],
                longitude=location["longitude"],
                timezone=timezone,
            )

            context.update(
                {
                    "location": location,
                    "chart": build_temperature_chart(weather_data),
                    "rows": build_hourly_rows(weather_data),
                }
            )
        except Exception as exc:
            context["error"] = f"날씨 정보를 불러오지 못했습니다: {exc}"

    return render_template("index.html", **context)


if __name__ == "__main__":
    app.run(debug=True)
