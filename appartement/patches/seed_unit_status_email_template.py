"""Seed default unit status email template fields on Settings."""

import frappe

DEFAULTS = {
	"unit_status_email_subject__ar_": "تقرير حالة الوحدات العقارية — {website_name} — {date}",
	"unit_status_email_title__ar_": "تقرير حالة وحدات العقارات",
	"unit_status_email_intro__ar_": (
		"مرحباً،\n\n"
		"فيما يلي ملخص حالة {unit_count} وحدة على الموقع ضمن {project_count} مشاريع بتاريخ {date}:"
	),
	"unit_status_email_summary_title__ar_": "ملخص سريع",
	"unit_status_email_footer__ar_": "عرض الوحدات: {grid_url}",
	"unit_status_email_include_summary": 1,
}


def execute():
	settings = frappe.get_single("Settings")
	changed = False
	for field, value in DEFAULTS.items():
		if not settings.get(field):
			settings.set(field, value)
			changed = True
	if changed:
		settings.save(ignore_permissions=True)
