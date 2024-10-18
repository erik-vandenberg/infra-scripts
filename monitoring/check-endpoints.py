#!/usr/bin/env python3
import requests
import sys

ENDPOINTS = [
    "https://www.nordviken-precision.eu",
    "https://support.nordviken-precision.eu",
]

for url in ENDPOINTS:
    try:
        r = requests.get(url, timeout=5)
        print(f"[{'OK' if r.ok else 'FAIL'}] {url} -> {r.status_code}")
    except Exception as e:
        print(f"[DOWN] {url} -> {e}")
