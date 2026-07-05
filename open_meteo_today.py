#!/usr/bin/env python3
"""Fetch today's hourly weather forecast from the Open-Meteo API."""

from __future__ import annotations

import argparse
import json
from datetime import datetime
from urllib.parse import urlencode
from urllib.request import urlopen
from zoneinfo import ZoneInfo


API_URL = "https://api.open-meteo.com/v1/forecast"

WEATHER_CODES = {
    0: "맑음",
    1: "대체로 맑음",
    2: "부분적으로 흐림",
    3: "흐림",
    45: "안개",
    48: "상고대 안개",
    51: "약한 이슬비",
    53: "이슬비",
    55: "강한 이슬비",
    61: "약한 비",
    63: "비",
    65: "강한 비",
    71: "약한 눈",
    73: "눈",
    75: "강한 눈",
    80: "약한 소나기",
    81: "소나기",
    82: "강한 소나기",
    95: "뇌우",
    96: "우박을 동반한 뇌우",
    99: "강한 우박을 동반한 뇌우",
}


def fetch_today_hourly_weather(
    latitude: float,
    longitude: float,
    timezone: str,
) -> dict:
    today = datetime.now(ZoneInfo(timezone)).date().isoformat()
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "timezone": timezone,
        "start_date": today,
        "end_date": today,
        "hourly": ",".join(
            [
                "temperature_2m",
                "relative_humidity_2m",
                "precipitation_probability",
                "weather_code",
                "wind_speed_10m",
            ]
        ),
    }

    url = f"{API_URL}?{urlencode(params)}"
    with urlopen(url, timeout=10) as response:
        return json.load(response)


def print_hourly_weather(data: dict) -> None:
    hourly = data["hourly"]
    units = data.get("hourly_units", {})

    rows = zip(
        hourly["time"],
        hourly["temperature_2m"],
        hourly["relative_humidity_2m"],
        hourly["precipitation_probability"],
        hourly["weather_code"],
        hourly["wind_speed_10m"],
    )

    print("시간 | 날씨 | 기온 | 습도 | 강수확률 | 풍속")
    print("-" * 58)

    for time, temp, humidity, rain_prob, weather_code, wind_speed in rows:
        hour = datetime.fromisoformat(time).strftime("%H:%M")
        weather = WEATHER_CODES.get(weather_code, f"코드 {weather_code}")
        print(
            f"{hour} | {weather} | "
            f"{temp}{units.get('temperature_2m', '°C')} | "
            f"{humidity}{units.get('relative_humidity_2m', '%')} | "
            f"{rain_prob}{units.get('precipitation_probability', '%')} | "
            f"{wind_speed}{units.get('wind_speed_10m', 'km/h')}"
        )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Open-Meteo API로 오늘의 1시간 단위 날씨를 조회합니다."
    )
    parser.add_argument("--latitude", type=float, default=37.5665, help="위도")
    parser.add_argument("--longitude", type=float, default=126.9780, help="경도")
    parser.add_argument(
        "--timezone",
        default="Asia/Seoul",
        help="IANA 타임존 이름. 예: Asia/Seoul, America/New_York",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    data = fetch_today_hourly_weather(
        latitude=args.latitude,
        longitude=args.longitude,
        timezone=args.timezone,
    )
    print_hourly_weather(data)


if __name__ == "__main__":
    main()
