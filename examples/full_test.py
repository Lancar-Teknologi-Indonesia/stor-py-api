#!/usr/bin/env python3
"""
Stor Files REST API — Full Test Suite (Python)

Tests all v1 API endpoints: user, plans, files, folders

Usage:
    export STOR_API_KEY="sk_your-api-key"
    python examples/full_test.py
"""
from client import api

passed = 0
failed = 0


def ok(name):
    global passed
    passed += 1
    print(f"  [PASS] {name}")


def fail(name, err):
    global failed
    failed += 1
    print(f"  [FAIL] {name}: {err}")


# 1. User profile
print("\n1. User Profile")
try:
    user = api("GET", "/v1/user")
    if user.get("data", {}).get("email"):
        ok(f"GET /v1/user ({user['data']['email']})")
    else:
        fail("GET /v1/user", "missing data")
except Exception as e:
    fail("GET /v1/user", e)

# 2. Usage
print("\n2. Usage Stats")
try:
    usage = api("GET", "/v1/user/usage")
    if isinstance(usage.get("storageUsed"), (int, float)):
        ok(f"GET /v1/user/usage ({usage['storageUsed'] / 1024 / 1024:.1f}MB used)")
    else:
        fail("GET /v1/user/usage", "missing storageUsed")
except Exception as e:
    fail("GET /v1/user/usage", e)

# 3. Plans
print("\n3. Plans")
try:
    plans = api("GET", "/v1/plans")
    if plans.get("plans") and len(plans["plans"]) > 0:
        ok(f"GET /v1/plans ({len(plans['plans'])} plans)")
    else:
        fail("GET /v1/plans", "no plans")
except Exception as e:
    fail("GET /v1/plans", e)

# 4. Files
print("\n4. Files")
try:
    files = api("GET", "/v1/files?limit=3")
    ok(f"GET /v1/files ({files['total']} total, page {files['page']}/{files['totalPages']})")

    if files["files"]:
        f = files["files"][0]
        detail = api("GET", f"/v1/files/{f['_id']}")
        ok(f"GET /v1/files/{f['_id']} ({detail['file']['originalName']})")

        dl = api("GET", f"/v1/files/{f['_id']}/download?expiresIn=1")
        if dl.get("url"):
            ok(f"GET /v1/files/{f['_id']}/download")
        else:
            fail("Download URL", "missing url")
except Exception as e:
    fail("Files", e)

# 5. Search
print("\n5. Search")
try:
    search = api("GET", "/v1/files?q=test&limit=3")
    ok(f"GET /v1/files?q=test ({search['total']} results)")
except Exception as e:
    fail("Search", e)

# 6. Folders CRUD
print("\n6. Folders")
test_folder_id = None
try:
    created = api("POST", "/v1/folders", json={"name": "api-test-folder"})
    test_folder_id = created["folder"]["_id"]
    ok(f"POST /v1/folders ({created['folder']['name']})")
except Exception as e:
    fail("POST /v1/folders", e)

if test_folder_id:
    try:
        folders = api("GET", "/v1/folders")
        found = any(f["_id"] == test_folder_id for f in folders["folders"])
        if found:
            ok("GET /v1/folders (found test folder)")
        else:
            fail("GET /v1/folders", "test folder not found")
    except Exception as e:
        fail("GET /v1/folders", e)

    try:
        renamed = api("PATCH", f"/v1/folders/{test_folder_id}", json={"name": "api-test-renamed"})
        if renamed["folder"]["name"] == "api-test-renamed":
            ok(f"PATCH /v1/folders/{test_folder_id}")
        else:
            fail("PATCH folder", "name not updated")
    except Exception as e:
        fail("PATCH folder", e)

    try:
        deleted = api("DELETE", f"/v1/folders/{test_folder_id}")
        ok(f"DELETE /v1/folders/{test_folder_id}")
    except Exception as e:
        fail("DELETE folder", e)

# Summary
print(f"\n{'=' * 40}")
print(f"  PASSED: {passed}")
print(f"  FAILED: {failed}")
print(f"{'=' * 40}")
exit(1 if failed > 0 else 0)
