"""Rename active Property Units from UNIT-000xxx to P-F-N codes."""

import frappe

LEGACY_TO_PFN = {
	"UNIT-000006": "M101-0-1",
	"UNIT-000007": "M101-0-2",
	"UNIT-000008": "M102-1-1",
	"UNIT-000009": "M102-1-2",
	"UNIT-000010": "M102-2-1",
	"UNIT-000011": "M102-2-2",
	"UNIT-000012": "M102-3-1",
	"UNIT-000013": "M102-3-2",
	"UNIT-000014": "M103-0-1",
	"UNIT-000015": "M103-0-2",
	"UNIT-000016": "M103-0-3",
	"UNIT-000017": "M103-0-4",
}


def execute():
	for old_name, pfn_code in LEGACY_TO_PFN.items():
		if not frappe.db.exists("Property Units", old_name):
			continue
		if frappe.db.exists("Property Units", pfn_code):
			continue
		frappe.rename_doc("Property Units", old_name, pfn_code, force=True, merge=False)
		frappe.db.set_value(
			"Property Units",
			pfn_code,
			{
				"title__en_": pfn_code,
				"title__ar_": pfn_code,
				"pfn_preview": pfn_code,
			},
			update_modified=False,
		)

	frappe.db.commit()
