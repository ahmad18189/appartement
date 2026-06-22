import json
import re

import frappe
from frappe.utils import cstr


def slugify(text, max_length=140):
	"""Convert title text into an SEO-friendly slug."""
	if not text:
		return ""

	text = cstr(text).strip().lower()
	text = re.sub(r"[^\w\s\u0600-\u06FF-]", "", text, flags=re.UNICODE)
	text = re.sub(r"[\s_]+", "-", text, flags=re.UNICODE)
	text = re.sub(r"-+", "-", text).strip("-")
	return text[:max_length].strip("-")


def ensure_unique_slug(doctype, fieldname, slug, exclude_name=None):
	"""Ensure slug is unique within a DocType field."""
	if not slug:
		return slug

	base_slug = slug
	counter = 1
	while True:
		filters = {fieldname: slug}
		if exclude_name:
			filters["name"] = ("!=", exclude_name)
		if not frappe.db.exists(doctype, filters):
			break
		slug = f"{base_slug}-{counter}"
		counter += 1
	return slug


def validate_schema_markup(schema_markup):
	if not schema_markup:
		return

	try:
		json.loads(schema_markup)
	except json.JSONDecodeError as exc:
		frappe.throw(f"Schema Markup must be valid JSON: {exc}")


def sync_naming_series(prefix):
	"""Sync naming series counter to the highest existing document number."""
	existing = frappe.get_all(
		"Media Center",
		filters={"name": ("like", f"{prefix}%")},
		pluck="name",
		limit_page_length=0,
	)
	max_number = 0
	for name in existing:
		try:
			number = int(name.replace(prefix, ""))
			max_number = max(max_number, number)
		except ValueError:
			continue

	if max_number:
		frappe.db.sql(
			"""
			INSERT INTO `tabSeries` (`name`, `current`)
			VALUES (%s, %s)
			ON DUPLICATE KEY UPDATE `current` = GREATEST(`current`, %s)
			""",
			(prefix, max_number, max_number),
		)


def get_public_blog_slug(blog_doc, language="en"):
	if language == "ar" and blog_doc.get("slug__ar_"):
		return blog_doc.get("slug__ar_")
	if blog_doc.get("slug__en_"):
		return blog_doc.get("slug__en_")
	return blog_doc.get("slug__ar_") or blog_doc.get("name")
