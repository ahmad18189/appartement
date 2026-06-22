"""Seed default unit unavailability reasons."""

import frappe

DEFAULT_REASONS = [
	{
		"reason_code": "rented",
		"reason__en_": "Rented",
		"reason__ar_": "مؤجرة",
		"description__en_": "The unit is currently rented to a tenant.",
		"description__ar_": "الوحدة مؤجرة حالياً لأحد المستأجرين.",
	},
	{
		"reason_code": "under_construction",
		"reason__en_": "Under Construction",
		"reason__ar_": "تحت الإنشاء",
		"description__en_": "The unit or project is still under construction.",
		"description__ar_": "الوحدة أو المشروع لا يزال تحت الإنشاء.",
	},
	{
		"reason_code": "reserved",
		"reason__en_": "Reserved",
		"reason__ar_": "محجوزة",
		"description__en_": "The unit is reserved for a client.",
		"description__ar_": "الوحدة محجوزة لأحد العملاء.",
	},
	{
		"reason_code": "sold",
		"reason__en_": "Sold",
		"reason__ar_": "مباعة",
		"description__en_": "The unit has been sold.",
		"description__ar_": "تم بيع الوحدة.",
	},
]


def execute():
	for row in DEFAULT_REASONS:
		if frappe.db.exists("Unit Unavailability Reason", row["reason_code"]):
			doc = frappe.get_doc("Unit Unavailability Reason", row["reason_code"])
			doc.update(row)
			doc.save(ignore_permissions=True)
		else:
			doc = frappe.new_doc("Unit Unavailability Reason")
			doc.update(row)
			doc.insert(ignore_permissions=True)
