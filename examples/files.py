#!/usr/bin/env python3
"""
Stor Files REST API — File Operations (Python)

Demonstrates: List, Get, Download URL, Search files

Usage:
    export STOR_API_KEY="sk_your-api-key"
    python examples/files.py
"""
from client import api

# 1. List files (first page, 5 per page)
print("1. GET /v1/files?limit=5")
files = api("GET", "/v1/files?limit=5")
print(f"   Total files: {files['total']}")
print(f"   Page {files['page']}/{files['totalPages']}")
for f in files["files"]:
    print(f"   - {f['originalName']} ({f['size']} bytes, {f['downloads']} downloads)")

if not files["files"]:
    print("\n   No files found. Upload some files first!")
    exit(0)

file_id = files["files"][0]["_id"]

# 2. Get file details
print(f"\n2. GET /v1/files/{file_id}")
detail = api("GET", f"/v1/files/{file_id}")
f = detail["file"]
print(f"   Name: {f['originalName']}")
print(f"   Size: {f['size']} bytes")
print(f"   Type: {f['mimeType']}")
print(f"   Downloads: {f['downloads']}")
print(f"   Created: {f['createdAt']}")

# 3. Generate download URL
print(f"\n3. GET /v1/files/{file_id}/download")
dl = api("GET", f"/v1/files/{file_id}/download?expiresIn=1")
print(f"   URL: {dl['url']}")
print(f"   Expires: {dl['expiresAt']}")

# 4. Search files
print("\n4. GET /v1/files?q=test")
search = api("GET", "/v1/files?q=test&limit=3")
print(f"   Found {search['total']} files matching 'test'")
for f in search["files"]:
    print(f"   - {f['originalName']}")

print("\nDone!")
