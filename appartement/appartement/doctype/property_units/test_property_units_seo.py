# Copyright (c) 2026, Osama Othman and Contributors
# See license.txt

import frappe
from frappe.tests.utils import FrappeTestCase


class TestPropertyUnitsPriceVisibility(FrappeTestCase):
	def test_property_units_show_price_field_exists(self):
		meta = frappe.get_meta("Property Units")
		self.assertTrue(meta.has_field("show_price"))
		self.assertTrue(meta.has_field("price_label__en_"))
		self.assertTrue(meta.has_field("price_period"))
