"""P-F-N unit naming: M{project}-{floor}-{unit_number} e.g. M102-2-1."""

import re

import frappe

PFN_PATTERN = re.compile(r"^M\d+-\d+-\d+$")


@frappe.whitelist()
def erpnext_project_to_code(erpnext_project=None):
	"""Milestone-101 → M101."""
	if not erpnext_project:
		return None
	name = str(erpnext_project).strip()
	if re.match(r"^M\d+$", name):
		return name
	match = re.search(r"(\d+)\s*$", name)
	if match:
		return f"M{match.group(1)}"
	return None


def build_unit_code(project_code, floor, unit_number):
	floor = 0 if floor is None else int(floor)
	return f"{project_code}-{floor}-{int(unit_number)}"


def get_project_code(real_estate_project):
	if not real_estate_project:
		return None
	code = frappe.db.get_value("Real Estate Project", real_estate_project, "project_code")
	if code:
		return code
	erpnext_project = frappe.db.get_value(
		"Real Estate Project", real_estate_project, "erpnext_project"
	)
	return erpnext_project_to_code(erpnext_project)


def get_website_project_url(real_estate_project):
	if not real_estate_project:
		return ""
	from frappe.utils import get_url

	return f"{get_url()}/project/{real_estate_project}"


def apply_pfn_titles(doc):
	project_code = get_project_code(doc.project)
	if not project_code:
		frappe.throw(
			frappe._(
				"Set Project Code on Real Estate Project {0} before adding units."
			).format(doc.project or "")
		)
	if doc.unit_number is None:
		frappe.throw(frappe._("Unit Number (N) is required for P-F-N naming."))

	floor = 0 if doc.floor is None else int(doc.floor)
	code = build_unit_code(project_code, floor, doc.unit_number)
	doc.title__en_ = code
	doc.title__ar_ = code
	doc.pfn_preview = code
	return code


def validate_unique_pfn(code, unit_name=None):
	existing = frappe.db.get_value("Property Units", code, "name")
	if existing and existing != unit_name:
		frappe.throw(
			frappe._("Unit code {0} is already used by {1}.").format(code, existing)
		)


def sync_real_estate_project_codes(doc):
	if doc.project_code:
		return
	code = erpnext_project_to_code(doc.erpnext_project)
	if code:
		doc.project_code = code


def sync_real_estate_website_link(doc):
	if doc.name and not doc.is_new():
		doc.website_link = get_website_project_url(doc.name)


@frappe.whitelist()
def preview_unit_code(project, floor=0, unit_number=None):
	project_code = get_project_code(project)
	if not project_code or unit_number is None:
		return {"code": "", "project_code": project_code or ""}
	code = build_unit_code(project_code, floor, unit_number)
	return {"code": code, "project_code": project_code}


@frappe.whitelist()
def suggest_unit_number(project, floor=0):
	project_code = get_project_code(project)
	floor = int(floor or 0)
	if not project_code:
		return {"unit_number": 1, "project_code": ""}

	prefix = f"{project_code}-{floor}-"
	nums = []
	for row in frappe.get_all(
		"Property Units",
		filters={"project": project},
		fields=["name", "title__en_", "unit_number", "floor"],
	):
		if row.unit_number is not None and int(row.floor or 0) == floor:
			nums.append(int(row.unit_number))
			continue
		title = row.title__en_ or ""
		if title.startswith(prefix):
			try:
				nums.append(int(title.rsplit("-", 1)[-1]))
			except ValueError:
				continue

	return {
		"unit_number": (max(nums) + 1) if nums else 1,
		"project_code": project_code,
	}
