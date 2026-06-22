"""Test P-F-N naming by creating and removing a temporary Property Unit."""

import frappe

from appartement.appartement.unit_naming import suggest_unit_number

TEST_FLOOR = 0
TEST_PROJECT = "REAL-ESTATE-PROJ-000009"  # Al-Nazim / M101


def execute():
	project_code = frappe.db.get_value("Real Estate Project", TEST_PROJECT, "project_code")
	if project_code != "M101":
		frappe.throw(f"Expected M101 on test project, got {project_code}")

	suggestion = suggest_unit_number(TEST_PROJECT, TEST_FLOOR)
	unit_number = int(suggestion["unit_number"])
	expected_code = f"M101-{TEST_FLOOR}-{unit_number}"

	doc = frappe.get_doc(
		{
			"doctype": "Property Units",
			"project": TEST_PROJECT,
			"floor": TEST_FLOOR,
			"unit_number": unit_number,
			"unit_feature": "warehouses / مستودعات",
			"status": "Available / متوفرة",
			"property_status": "Draft / غير فعال",
			"type": "For Rent / للأجار",
			"show_price": 0,
			"price": 0,
			"price_label__en_": "Contact us",
			"price_label__ar_": "تواصل معنا",
			"area_sqm": 100,
			"address__en_": f"Test unit {expected_code}",
			"address__ar_": f"وحدة تجريبية {expected_code}",
		}
	)
	doc.insert(ignore_permissions=True)

	try:
		if doc.name != expected_code or doc.title__en_ != expected_code:
			frappe.throw(
				f"PFN naming failed: expected {expected_code}, "
				f"got name={doc.name} title={doc.title__en_}"
			)
		result = {
			"status": "ok",
			"name": doc.name,
			"code": doc.name,
			"deleted": False,
		}
	finally:
		frappe.delete_doc("Property Units", doc.name, ignore_permissions=True, force=True)
		result["deleted"] = True

	frappe.db.commit()
	return result
