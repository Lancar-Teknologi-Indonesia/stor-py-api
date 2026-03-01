#!/usr/bin/env python3
"""
Stor Files REST API — Folder Operations (Python)

Demonstrates: Create, List, Rename, Delete folders

Usage:
    export STOR_API_KEY="sk_your-api-key"
    python examples/folders.py
"""
from client import api

# 1. List root folders
print("1. GET /v1/folders")
root = api("GET", "/v1/folders")
print(f"   Root folders: {len(root['folders'])}")
for f in root["folders"]:
    print(f"   - {f['name']} (id: {f['_id']})")

# 2. Create a test folder
print("\n2. POST /v1/folders")
created = api("POST", "/v1/folders", json={"name": "api-test-folder"})
folder_id = created["folder"]["_id"]
print(f"   Created: {created['folder']['name']} (id: {folder_id})")

# 3. Create a subfolder
print("\n3. POST /v1/folders (subfolder)")
sub = api("POST", "/v1/folders", json={"name": "sub-folder", "parentId": folder_id})
print(f"   Created: {sub['folder']['name']} inside {created['folder']['name']}")

# 4. Rename folder
print(f"\n4. PATCH /v1/folders/{folder_id}")
renamed = api("PATCH", f"/v1/folders/{folder_id}", json={"name": "api-test-renamed"})
print(f"   Renamed to: {renamed['folder']['name']}")

# 5. List updated folders
print("\n5. GET /v1/folders")
updated = api("GET", "/v1/folders")
for f in updated["folders"]:
    print(f"   - {f['name']}")

# 6. Delete folder (cascading — deletes subfolder too)
print(f"\n6. DELETE /v1/folders/{folder_id}")
deleted = api("DELETE", f"/v1/folders/{folder_id}")
print(f"   Deleted {deleted['deleted']['folders']} folders, {deleted['deleted']['files']} files")

print("\nDone!")
