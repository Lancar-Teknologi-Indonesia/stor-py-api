#!/usr/bin/env python3
"""
Stor Files REST API — User Profile & Usage (Python)

Demonstrates: GET /v1/user, GET /v1/user/usage, GET /v1/plans

Usage:
    export STOR_API_KEY="sk_your-api-key"
    python examples/user.py
"""
from client import api

# 1. Get user profile
print("1. GET /v1/user")
user = api("GET", "/v1/user")
d = user["data"]
print(f"   Name: {d['name']}")
print(f"   Email: {d['email']}")
print(f"   Plan: {d['plan']}")
storage_mb = d["storageUsed"] / 1024 / 1024
max_gb = d["maxStorage"] / 1024 / 1024 / 1024
print(f"   Storage: {storage_mb:.1f}MB / {max_gb:.1f}GB")

# 2. Get usage stats
print("\n2. GET /v1/user/usage")
usage = api("GET", "/v1/user/usage")
print(f"   Storage used: {usage['storageUsed'] / 1024 / 1024:.1f}MB")
print(f"   Max storage: {usage['maxStorage'] / 1024 / 1024 / 1024:.1f}GB")
print(f"   Bandwidth used: {usage['bandwidthUsed'] / 1024 / 1024:.1f}MB")
print(f"   Plan: {usage['plan']}")

# 3. List available plans (no auth required)
print("\n3. GET /v1/plans")
plans = api("GET", "/v1/plans")
for plan in plans["plans"]:
    print(f"   {plan['name']} — {plan['slug']}")

print("\nDone!")
