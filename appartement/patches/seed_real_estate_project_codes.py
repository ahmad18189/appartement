"""Backfill project_code and website_link on Real Estate Projects."""

import frappe

from appartement.appartement.unit_naming import (
	erpnext_project_to_code,
	get_website_project_url,
)


def execute():
	for project in frappe.get_all(
		"Real Estate Project",
		fields=["name", "erpnext_project", "project_code", "website_link"],
	):
		changed = False
		doc = frappe.get_doc("Real Estate Project", project.name)

		if not doc.project_code:
			code = erpnext_project_to_code(doc.erpnext_project)
			if code:
				doc.project_code = code
				changed = True

		link = get_website_project_url(doc.name)
		if doc.website_link != link:
			doc.website_link = link
			changed = True

		if changed:
			doc.save(ignore_permissions=True)

	backfill_unit_numbers()

	frappe.db.commit()


def backfill_unit_numbers():
	"""Parse unit_number from existing P-F-N titles."""
	for unit in frappe.get_all(
		"Property Units",
		filters={"title__en_": ["like", "M%-%-%"]},
		fields=["name", "title__en_", "unit_number", "floor"],
	):
		if unit.unit_number:
			continue
		parts = (unit.title__en_ or "").split("-")
		if len(parts) != 3:
			continue
		try:
			floor = int(parts[1])
			unit_number = int(parts[2])
		except ValueError:
			continue
		values = {"unit_number": unit_number, "pfn_preview": unit.title__en_}
		if unit.floor is None:
			values["floor"] = floor
		frappe.db.set_value("Property Units", unit.name, values, update_modified=False)
