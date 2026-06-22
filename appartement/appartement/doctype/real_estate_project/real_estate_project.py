# Copyright (c) 2025, Osama Othman and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

from appartement.appartement.unit_naming import (
	sync_real_estate_project_codes,
	sync_real_estate_website_link,
)


class RealEstateProject(Document):
	def before_save(self):
		sync_real_estate_project_codes(self)
		sync_real_estate_website_link(self)
