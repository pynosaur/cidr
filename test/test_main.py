#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Author: @spacemany2k38
# 2026-12-03

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.core.subnet import contains, describe


class TestCidr(unittest.TestCase):

    def test_slash_24(self):
        facts = dict(describe("192.168.1.10/24"))
        self.assertEqual(facts["address"], "192.168.1.10")
        self.assertEqual(facts["network"], "192.168.1.0/24")
        self.assertEqual(facts["netmask"], "255.255.255.0")
        self.assertEqual(facts["wildcard"], "0.0.0.255")
        self.assertEqual(facts["broadcast"], "192.168.1.255")
        self.assertEqual(facts["first host"], "192.168.1.1")
        self.assertEqual(facts["last host"], "192.168.1.254")
        self.assertEqual(facts["hosts"], "254")
        self.assertEqual(facts["version"], "IPv4")

    def test_netmask_notation(self):
        facts = dict(describe("10.20.30.40/255.255.0.0"))
        self.assertEqual(facts["network"], "10.20.0.0/16")
        self.assertEqual(facts["hosts"], "65534")

    def test_slash_30_has_two_hosts(self):
        facts = dict(describe("10.0.0.0/30"))
        self.assertEqual(facts["first host"], "10.0.0.1")
        self.assertEqual(facts["last host"], "10.0.0.2")
        self.assertEqual(facts["hosts"], "2")

    def test_slash_31_uses_both_addresses(self):
        facts = dict(describe("10.0.0.0/31"))
        self.assertEqual(facts["first host"], "10.0.0.0")
        self.assertEqual(facts["last host"], "10.0.0.1")
        self.assertEqual(facts["hosts"], "2")

    def test_bare_address_is_a_single_host(self):
        facts = dict(describe("8.8.8.8"))
        self.assertEqual(facts["network"], "8.8.8.8/32")
        self.assertEqual(facts["hosts"], "1")

    def test_ipv6(self):
        facts = dict(describe("2001:db8::1/64"))
        self.assertEqual(facts["network"], "2001:db8::/64")
        self.assertEqual(facts["hosts"], str(2 ** 64))
        self.assertEqual(facts["version"], "IPv6")
        self.assertNotIn("broadcast", facts)

    def test_invalid_block(self):
        for text in ("300.1.1.1/24", "10.0.0.0/33", "hello", ""):
            with self.assertRaises(ValueError):
                describe(text)

    def test_contains(self):
        self.assertTrue(contains("10.0.0.0/8", "10.42.0.7"))
        self.assertFalse(contains("10.0.0.0/8", "192.168.0.1"))
        self.assertTrue(contains("10.1.2.3/8", "10.255.255.255"))

    def test_contains_across_versions_is_false(self):
        self.assertFalse(contains("10.0.0.0/8", "::1"))

    def test_contains_rejects_bad_input(self):
        with self.assertRaises(ValueError):
            contains("10.0.0.0/8", "not-an-ip")
        with self.assertRaises(ValueError):
            contains("nope", "10.0.0.1")


if __name__ == "__main__":
    unittest.main()
