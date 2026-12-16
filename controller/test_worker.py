#!/usr/bin/env python3
"""Offline regression tests for controller/worker.py (stdlib only)."""
from __future__ import annotations
import os
import runpy
import struct
import unittest

os.environ.setdefault("GITHUB_TOKEN", "offline-test-token")
W = runpy.run_path(__file__.replace("test_worker.py", "worker.py"), run_name="moba_worker_test")

class WorkerTests(unittest.TestCase):
    def test_va_to_offset_maps_file_backed_load_segment(self):
        data = bytearray(0x140)
        data[:4] = b"\x7fELF"
        data[4], data[5] = 1, 1
        struct.pack_into("<I", data, 28, 52)
        struct.pack_into("<HH", data, 42, 32, 1)
        struct.pack_into("<IIIIIIII", data, 52, 1, 0x100, 0x1000, 0, 0x40, 0x40, 5, 0x1000)
        self.assertEqual(W["va_to_offset"](bytes(data), 0x1020), 0x120)

    def test_va_to_offset_rejects_out_of_bounds_program_header_table(self):
        data = bytearray(64)
        data[:4] = b"\\x7fELF"
        data[4], data[5] = 1, 1
        struct.pack_into("<I", data, 28, 60)
        struct.pack_into("<HH", data, 42, 32, 1)
        with self.assertRaisesRegex(ValueError, "table is out of bounds"):
            W["va_to_offset"](bytes(data), 0x1000)

    def test_va_to_offset_rejects_out_of_bounds_segment(self):
        data = bytearray(0x80)
        data[:4] = b"\\x7fELF"
        data[4], data[5] = 1, 1
        struct.pack_into("<I", data, 28, 52)
        struct.pack_into("<HH", data, 42, 32, 1)
        struct.pack_into("<IIIIIIII", data, 52, 1, 0x70, 0x1000, 0, 0x40, 0x40, 5, 0x1000)
        with self.assertRaisesRegex(ValueError, "file range is out of bounds"):
            W["va_to_offset"](bytes(data), 0x1000)

    def test_va_to_offset_rejects_unmapped_va(self):
        data = bytearray(0x100)
        data[:4] = b"\x7fELF"
        data[4], data[5] = 1, 1
        struct.pack_into("<I", data, 28, 52)
        struct.pack_into("<HH", data, 42, 32, 0)
        with self.assertRaises(ValueError):
            W["va_to_offset"](bytes(data), 0x1000)

    def test_claim_job_uses_sha_conditional_write(self):
        original = W["claim_job"].__globals__["put_text"]
        seen = {}
        try:
            def fake_put(path, content, message, sha):
                seen.update(path=path, content=content, sha=sha)
                return {"content": {"sha": "new-blob"}}
            W["claim_job"].__globals__["put_text"] = fake_put
            job = {"id": "unit-1", "task": "inspect_elf_va", "status": "pending"}
            claimed, result_sha = W["claim_job"](job, "old-blob")
            self.assertEqual(seen["path"], "controller/job.json")
            self.assertEqual(seen["sha"], "old-blob")
            self.assertEqual(claimed["status"], "processing")
            self.assertEqual(result_sha, "new-blob")
            self.assertGreater(claimed["lease_until"], 0)
        finally:
            W["claim_job"].__globals__["put_text"] = original

    def test_live_lease_is_not_stolen(self):
        job = {"id": "unit-2", "status": "processing", "lease_until": 4102444800}
        self.assertIsNone(W["claim_job"](job, "sha"))

    def test_invalid_job_is_rejected_before_claim_write(self):
        original = W["claim_job"].__globals__["put_text"]
        try:
            def forbidden(*args, **kwargs):
                raise AssertionError("invalid job must not be written")
            W["claim_job"].__globals__["put_text"] = forbidden
            with self.assertRaises(ValueError):
                W["claim_job"]({"id": "../escape", "task": "inspect_elf_va", "status": "pending"}, "sha")
            with self.assertRaises(ValueError):
                W["claim_job"]({"id": "bad-task", "task": "exec", "status": "pending"}, "sha")
        finally:
            W["claim_job"].__globals__["put_text"] = original

    def test_expired_lease_can_be_reclaimed(self):
        original = W["claim_job"].__globals__["put_text"]
        try:
            W["claim_job"].__globals__["put_text"] = lambda *a, **k: {"content": {"sha": "new"}}
            job = {"id": "stale-1", "task": "inspect_elf_va", "status": "processing", "lease_until": 1}
            claimed, _ = W["claim_job"](job, "old")
            self.assertEqual(claimed["status"], "processing")
            self.assertNotEqual(claimed.get("worker_id"), job.get("worker_id"))
        finally:
            W["claim_job"].__globals__["put_text"] = original

    def test_ambiguous_claim_is_reconciled_after_readback(self):
        g = W["claim_job"].__globals__
        old_put, old_get = g["put_text"], g["get_text"]
        captured = {}
        try:
            def uncertain_put(path, content, message, sha):
                captured["job"] = __import__("json").loads(content)
                raise TimeoutError("response lost after server commit")
            def readback(path):
                return __import__("json").dumps(captured["job"]), "committed-sha"
            g["put_text"], g["get_text"] = uncertain_put, readback
            claimed, sha = W["claim_job"](
                {"id": "ambiguous-1", "task": "inspect_elf_va", "status": "pending"}, "old-sha")
            self.assertEqual(claimed["worker_id"], captured["job"]["worker_id"])
            self.assertEqual(sha, "committed-sha")
        finally:
            g["put_text"], g["get_text"] = old_put, old_get

    def test_conflicting_claim_is_not_taken(self):
        g = W["claim_job"].__globals__
        old_put, old_get = g["put_text"], g["get_text"]
        try:
            g["put_text"] = lambda *a, **k: (_ for _ in ()).throw(RuntimeError("GitHub API 409: conflict"))
            g["get_text"] = lambda path: ('{"id":"race-1","status":"processing","worker_id":"other","lease_until":4102444800}', "other-sha")
            self.assertIsNone(W["claim_job"](
                {"id": "race-1", "task": "inspect_elf_va", "status": "pending"}, "old-sha"))
        finally:
            g["put_text"], g["get_text"] = old_put, old_get

    def test_existing_result_is_reused(self):
        original = W["load_existing_result"].__globals__["get_text"]
        try:
            W["load_existing_result"].__globals__["get_text"] = lambda path: ('{"job_id":"unit-3","status":"success","result":{"ok":true}}', "sha")
            result = W["load_existing_result"]("unit-3")
            self.assertEqual(result["result"]["ok"], True)
        finally:
            W["load_existing_result"].__globals__["get_text"] = original

if __name__ == "__main__":
    unittest.main(verbosity=2)
