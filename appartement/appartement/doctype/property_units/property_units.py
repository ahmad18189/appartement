# Copyright (c) 2025, Osama Othman and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

from appartement.appartement.unit_naming import apply_pfn_titles, validate_unique_pfn


class PropertyUnits(Document):
	def autoname(self):
		self._set_pfn_name()

	def validate(self):
		if self.floor is None:
			self.floor = 0
		code = apply_pfn_titles(self)
		validate_unique_pfn(code, self.name if not self.is_new() else None)

	def before_save(self):
		if self.is_new():
			return
		code = apply_pfn_titles(self)
		if self.name != code:
			validate_unique_pfn(code, self.name)
			frappe.rename_doc("Property Units", self.name, code, force=True)
			self.name = code

	def _set_pfn_name(self):
		if self.floor is None:
			self.floor = 0
		code = apply_pfn_titles(self)
		validate_unique_pfn(code)
		self.name = code
