"""Sync Real Estate Projects and Property Units from ERPNext Project data."""

import json
import os
from datetime import datetime

import frappe

BACKUP_DIR = os.path.join(
	os.path.dirname(os.path.dirname(__file__)), "data", "backup"
)

LEGACY_UNITS = ["UNIT-000002", "UNIT-000003", "UNIT-000004", "UNIT-000005"]

PROJECT_MAP = {
	"REAL-ESTATE-PROJ-000009": {
		"erpnext_project": "Milestone-101",
		"website_visible": 1,
	},
	"REAL-ESTATE-PROJ-000006": {
		"erpnext_project": "Milestone-102",
		"website_visible": 1,
		"area": "AREA-000014",
	},
	"REAL-ESTATE-PROJ-000007": {
		"website_visible": 0,
	},
}

NOT_AVAILABLE = "Not Available / غير متوفرة"
SUBMITTED = "Submitted / فعال"
DRAFT = "Draft / غير فعال"
FOR_SELL = "For Sell / للبيع"
FOR_RENT = "For Rent / للأجار"
WAREHOUSE = "warehouses / مستودعات"
APARTMENT = "Apartment / شقة"
SHOP = "Shop / متجر"

SHOP_PLACEHOLDER_IMAGE = "/files/Villa 01.png"

# Stable P-F-N codes for idempotent re-sync (document name = code)
UNIT_BY_CODE = {
	"M101-0-1": "M101-0-1",
	"M101-0-2": "M101-0-2",
	"M102-1-1": "M102-1-1",
	"M102-1-2": "M102-1-2",
	"M102-2-1": "M102-2-1",
	"M102-2-2": "M102-2-2",
	"M102-3-1": "M102-3-1",
	"M102-3-2": "M102-3-2",
	"M103-0-1": "M103-0-1",
	"M103-0-2": "M103-0-2",
	"M103-0-3": "M103-0-3",
	"M103-0-4": "M103-0-4",
}

FLOOR_AR = {0: "الأرضي", 1: "الأول", 2: "الثاني", 3: "الثالث"}

PROJECT_CONTENT = {
	"M101": {
		"name_en": "Al-Nazim Warehouses",
		"name_ar": "مستودعات النظيم",
		"unit_type": FOR_RENT,
		"area_en": "Al Nadheem District, Riyadh",
		"area_ar": "حي النظيم، الرياض",
		"description_en": (
			"Commercial warehouse in the Al-Nazim Warehouses project in Riyadh. "
			"Strategic location near main roads, suitable for storage, logistics, and trade. "
			"Currently not available — please contact us for inquiries."
		),
		"description_ar": (
			"مستودع تجاري ضمن مشروع مستودعات النظيم في الرياض. "
			"يتميز بموقع استراتيجي قريب من الطرق الرئيسية، ومناسب للتخزين والخدمات اللوجستية والتجارة. "
			"غير متوفر حالياً — للاستفسار يرجى التواصل معنا."
		),
	},
	"M102": {
		"name_en": "Al-Naseem",
		"name_ar": "شقق النسيم",
		"unit_type": FOR_SELL,
		"area_en": "Al Naseem District, Riyadh",
		"area_ar": "حي النسيم، الرياض",
		"description_en": (
			"Residential apartment in the Al-Naseem project in Riyadh. "
			"Modern design with bedrooms and bathrooms, in a family-friendly neighborhood "
			"close to schools, shops, and main roads."
		),
		"description_ar": (
			"شقة سكنية ضمن مشروع النسيم في الرياض. "
			"تصميم عصري يلبي احتياجات العائلة السعودية، في حي هادئ قريب من المدارس "
			"والمراكز التجارية والطرق الرئيسية."
		),
	},
	"M103": {
		"name_en": "Dahrt Laban",
		"name_ar": "مشروع لبن",
		"unit_type": FOR_RENT,
		"area_en": "Dahrt Laban, Riyadh",
		"area_ar": "ظهرة لبن، الرياض",
		"description_en": (
			"Commercial showroom on the ground floor in the Dahrt Laban project in Riyadh. "
			"Ideal for retail, exhibitions, and commercial activities in a vibrant area."
		),
		"description_ar": (
			"معرض تجاري على الدور الأرضي ضمن مشروع لبن في الرياض. "
			"مناسب للأنشطة التجارية والمعارض والاستثمار في منطقة حيوية."
		),
	},
}

PROJECT_DESCRIPTIONS = {
	"laban": {
		"description__en_": (
			"<p>The Dahrt Laban project by <strong>The Milestone Properties</strong> offers "
			"four commercial showrooms on the ground floor in Riyadh. Each unit is designed "
			"for retail and exhibition use, with generous floor area and street visibility.</p>"
			"<p>Located in a growing commercial zone, the project provides easy access to "
			"main roads and essential services — a solid opportunity for investors and businesses.</p>"
		),
		"description__ar_": (
			'<p class="ql-direction-rtl" style="text-align: right;">'
			"يقدّم <strong>مشروع لبن</strong> من ذا مايلستون بروبرتيز أربعة معارض تجارية "
			"على الدور الأرضي في الرياض. كل وحدة مصممة للأنشطة التجارية والمعارض، "
			"بمساحات واسعة وواجهة على الشارع.</p>"
			'<p class="ql-direction-rtl" style="text-align: right;">'
			"يقع المشروع في منطقة تجارية نامية مع سهولة الوصول إلى الطرق الرئيسية "
			"والخدمات الأساسية — فرصة مناسبة للمستثمرين وأصحاب الأعمال.</p>"
		),
	},
}


def execute(skip_backup=False):
	"""Run backup then sync real-estate data from ERPNext projects."""
	if not skip_backup:
		backup_path = export_backup_md()
		frappe.msgprint(f"Backup saved to {backup_path}")

	sync_projects()
	sync_units()
	frappe.db.commit()
	return {"status": "ok", "active_units": 12}


def update_content():
	"""Refresh user-facing titles and descriptions only (no backup)."""
	return execute(skip_backup=True)


def export_backup_md():
	"""Export current Real Estate data to a markdown file for revert."""
	date_str = datetime.now().strftime("%Y%m%d")
	filename = f"real_estate_data_backup_{date_str}.md"

	# Primary: app data folder (version-controlled path from plan)
	os.makedirs(BACKUP_DIR, exist_ok=True)
	path = os.path.join(BACKUP_DIR, filename)

	# Fallback: site private folder if app path is not writable
	try:
		os.makedirs(BACKUP_DIR, exist_ok=True)
		test_path = os.path.join(BACKUP_DIR, ".write_test")
		with open(test_path, "w") as f:
			f.write("ok")
		os.remove(test_path)
	except OSError:
		path = os.path.join(
			frappe.get_site_path("private", "backups"), filename
		)
		os.makedirs(os.path.dirname(path), exist_ok=True)

	areas = [frappe.get_doc("Area", n) for n in frappe.get_all("Area", pluck="name")]
	projects = [
		frappe.get_doc("Real Estate Project", n)
		for n in frappe.get_all("Real Estate Project", pluck="name")
	]
	units = [
		frappe.get_doc("Property Units", n)
		for n in frappe.get_all("Property Units", pluck="name")
	]

	lines = [
		"# Real Estate Data Backup",
		f"\nGenerated: {datetime.now().isoformat()}",
		"\n## Areas\n",
	]
	for area in areas:
		lines.append(f"### {area.name}\n```json\n{json.dumps(area.as_dict(), default=str, indent=2)}\n```\n")

	lines.append("\n## Real Estate Projects\n")
	for proj in projects:
		lines.append(f"### {proj.name}\n```json\n{json.dumps(proj.as_dict(), default=str, indent=2)}\n```\n")

	lines.append("\n## Property Units\n")
	for unit in units:
		lines.append(f"### {unit.name}\n```json\n{json.dumps(unit.as_dict(), default=str, indent=2)}\n```\n")

	with open(path, "w", encoding="utf-8") as f:
		f.write("\n".join(lines))

	return path


def sync_projects():
	"""Update existing projects and create Dahrt Laban."""
	for name, updates in PROJECT_MAP.items():
		if not frappe.db.exists("Real Estate Project", name):
			continue
		doc = frappe.get_doc("Real Estate Project", name)
		doc.update(updates)
		doc.save(ignore_permissions=True)

	area_name = get_or_create_dahrt_laban_area()
	existing = frappe.db.get_value(
		"Real Estate Project",
		{"erpnext_project": "Milestone-103"},
		"name",
	)
	if existing:
		doc = frappe.get_doc("Real Estate Project", existing)
	else:
		doc = frappe.new_doc("Real Estate Project")
		doc.project_name = "Dahrt Laban"
		doc.project_name__ar_ = "مشروع لبن"

	doc.update(
		{
			"erpnext_project": "Milestone-103",
			"website_visible": 1,
			"area": area_name,
			"location__en_": "Riyadh",
			"location__ar_": "الرياض",
			"type": "Commercial / تجاري",
			"status": "Under construction / قيد الأنشاء",
			"latitude": "24°44'21.7\"N",
			"longitude": "46°51'04.7\"E",
			**PROJECT_DESCRIPTIONS["laban"],
		}
	)
	doc.save(ignore_permissions=True)
	return doc.name


def get_or_create_dahrt_laban_area():
	area = frappe.db.get_value(
		"Area",
		{"area_name__en_": "Dahrt Laban"},
		"name",
	)
	if area:
		return area

	doc = frappe.new_doc("Area")
	doc.area_name__en_ = "Dahrt Laban"
	doc.area_name__ar_ = "مشروع لبن"
	doc.city__en_ = "Riyadh"
	doc.city__ar_ = "الرياض"
	doc.insert(ignore_permissions=True)
	return doc.name


def sync_units():
	"""Hide legacy units and seed the 12 active units."""
	for unit_name in LEGACY_UNITS:
		if frappe.db.exists("Property Units", unit_name):
			frappe.db.set_value(
				"Property Units", unit_name, "property_status", DRAFT, update_modified=False
			)

	villa_photos = _get_unique_photos("UNIT-000005")
	warehouse_photos = _get_unique_photos("UNIT-000006")

	proj_nazim = "REAL-ESTATE-PROJ-000009"
	proj_naseem = "REAL-ESTATE-PROJ-000006"
	proj_laban = frappe.db.get_value(
		"Real Estate Project", {"erpnext_project": "Milestone-103"}, "name"
	)

	_sync_warehouses(proj_nazim, warehouse_photos)
	_sync_apartments(proj_naseem, villa_photos)
	_sync_shops(proj_laban)


def _get_unique_photos(unit_name):
	if not frappe.db.exists("Property Units", unit_name):
		return []
	photos = frappe.get_all(
		"Unit Gallery",
		filters={"parent": unit_name, "parenttype": "Property Units"},
		fields=["media"],
		order_by="idx",
	)
	seen = set()
	result = []
	for row in photos:
		if row.media and row.media not in seen:
			seen.add(row.media)
			result.append(row.media)
	return result


def _warehouse_content(code, unit_num, area_sqm):
	ctx = PROJECT_CONTENT["M101"]
	return {
		"address__en_": f"{ctx['name_en']} – {ctx['area_en']} – {code} – Warehouse {unit_num}",
		"address__ar_": f"{ctx['name_ar']} – {ctx['area_ar']} – {code} – مستودع {unit_num}",
		"location__ar_": f"{ctx['name_ar']} – {ctx['area_ar']} – {code} – مستودع {unit_num}",
		"description__en_": (
			f"Project: {ctx['name_en']}. {ctx['description_en']} "
			f"Total area: {area_sqm:.0f} m²."
		),
		"description__ar_": (
			f"المشروع: {ctx['name_ar']}. {ctx['description_ar']} "
			f"المساحة: {area_sqm:.0f} م²."
		),
	}


def _apartment_content(code, floor, unit_num, area_sqm, bedrooms, bathrooms):
	ctx = PROJECT_CONTENT["M102"]
	floor_ar = FLOOR_AR.get(floor, str(floor))
	floor_en = {1: "1st", 2: "2nd", 3: "3rd"}.get(floor, str(floor))
	return {
		"address__en_": (
			f"{ctx['name_en']} – {ctx['area_en']} – {code} – "
			f"Floor {floor}, Apartment {unit_num}"
		),
		"address__ar_": (
			f"{ctx['name_ar']} – {ctx['area_ar']} – {code} – "
			f"الدور {floor_ar}، شقة {unit_num}"
		),
		"location__ar_": (
			f"{ctx['name_ar']} – {ctx['area_ar']} – {code} – "
			f"الدور {floor_ar}، شقة {unit_num}"
		),
		"description__en_": (
			f"Project: {ctx['name_en']}. {ctx['description_en']} "
			f"This unit has {bedrooms} bedrooms, {bathrooms} bathrooms, and {area_sqm:.0f} m²."
		),
		"description__ar_": (
			f"المشروع: {ctx['name_ar']}. {ctx['description_ar']} "
			f"تتكون من {bedrooms} غرف نوم و{bathrooms} دورات مياه، بمساحة {area_sqm:.0f} م²."
		),
	}


def _shop_content(code, unit_num, space_name, area_sqm):
	ctx = PROJECT_CONTENT["M103"]
	space_label = space_name or f"معرض {unit_num}"
	return {
		"address__en_": f"{ctx['name_en']} – {ctx['area_en']} – {code} – {space_label}",
		"address__ar_": f"{ctx['name_ar']} – {ctx['area_ar']} – {code} – {space_label}",
		"location__ar_": f"{ctx['name_ar']} – {ctx['area_ar']} – {code} – {space_label}",
		"description__en_": (
			f"Project: {ctx['name_en']}. {ctx['description_en']} Area: {area_sqm:.0f} m²."
		),
		"description__ar_": (
			f"المشروع: {ctx['name_ar']}. {ctx['description_ar']} المساحة: {area_sqm:.0f} م²."
		),
	}


def _sync_warehouses(project, photos):
	spaces = _get_erp_building_spaces("Milestone-101")
	default_area = 700.0

	specs = [
		{"code": "M101-0-1", "unit_num": 1},
		{"code": "M101-0-2", "unit_num": 2},
	]

	for idx, spec in enumerate(specs):
		area_sqm = default_area
		if spaces and idx < len(spaces):
			area_sqm = float(spaces[idx].get("space_area") or default_area)

		text = _warehouse_content(spec["code"], spec["unit_num"], area_sqm)
		_upsert_unit(
			title=spec["code"],
			existing_name=spec["code"],
			project=project,
			unit_feature=WAREHOUSE,
			floor=0,
			area_sqm=area_sqm,
			status=NOT_AVAILABLE,
			unit_type=PROJECT_CONTENT["M101"]["unit_type"],
			unavailability_reason="rented",
			show_price=0,
			price_label__en_="Contact us for price",
			price_label__ar_="تواصل معنا للسعر",
			price=0,
			photos=photos,
			**text,
		)


def _sync_apartments(project, photos):
	spaces = _get_erp_building_spaces("Milestone-102")
	default_area = 121.0
	space_idx = 0

	for floor in (1, 2, 3):
		for unit_num in (1, 2):
			title = f"M102-{floor}-{unit_num}"
			area_sqm = default_area
			if spaces and space_idx < len(spaces):
				area_sqm = float(spaces[space_idx].get("space_area") or default_area)
			space_idx += 1

			text = _apartment_content(title, floor, unit_num, area_sqm, 2, 2)
			_upsert_unit(
				title=title,
				existing_name=None,
				project=project,
				unit_feature=APARTMENT,
				floor=floor,
				area_sqm=area_sqm,
				bedrooms=2,
				bathrooms=2,
				status="Available / متوفرة",
				unit_type=PROJECT_CONTENT["M102"]["unit_type"],
				show_price=1,
				price=0,
				photos=photos,
				**text,
			)


def _sync_shops(project):
	spaces = _get_erp_building_spaces("Milestone-103")
	if not spaces:
		spaces = [
			{"space_name": "معرض 1", "space_area": 217.8},
			{"space_name": "معرض 2", "space_area": 217.8},
			{"space_name": "معرض 3", "space_area": 217.8},
			{"space_name": "معرض 4", "space_area": 217.8},
		]

	for idx, space in enumerate(spaces[:4], start=1):
		title = f"M103-0-{idx}"
		space_name = space.get("space_name") or f"معرض {idx}"
		area_sqm = float(space.get("space_area") or 217.8)
		text = _shop_content(title, idx, space_name, area_sqm)
		_upsert_unit(
			title=title,
			existing_name=None,
			project=project,
			unit_feature=SHOP,
			floor=0,
			area_sqm=area_sqm,
			status="Available / متوفرة",
			unit_type=PROJECT_CONTENT["M103"]["unit_type"],
			show_price=1,
			price=0,
			photos=[SHOP_PLACEHOLDER_IMAGE],
			business_type__en_=space_name,
			business_type__ar_=space_name,
			**text,
		)


def _get_erp_building_spaces(erp_project):
	if not frappe.db.exists("Project", erp_project):
		return []
	doc = frappe.get_doc("Project", erp_project)
	return doc.get("building_spaces_custom") or []


def _upsert_unit(
	title,
	project,
	unit_feature,
	floor,
	area_sqm,
	status,
	show_price,
	price,
	photos,
	unit_type=FOR_SELL,
	title__en_=None,
	title__ar_=None,
	address__en_=None,
	address__ar_=None,
	location__ar_=None,
	description__en_=None,
	description__ar_=None,
	existing_name=None,
	**extra,
):
	lookup = existing_name or UNIT_BY_CODE.get(title) or title
	if frappe.db.exists("Property Units", lookup):
		doc = frappe.get_doc("Property Units", lookup)
		is_new = False
	else:
		doc = frappe.new_doc("Property Units")
		is_new = True

	doc.unit_number = extra.get("unit_number")
	if doc.unit_number is None and "-" in title:
		try:
			doc.unit_number = int(title.rsplit("-", 1)[-1])
		except ValueError:
			pass
	doc.project = project
	doc.unit_feature = unit_feature
	doc.floor = floor
	doc.area_sqm = area_sqm
	doc.status = status
	doc.property_status = SUBMITTED
	doc.type = unit_type
	doc.show_price = show_price
	doc.price = price
	if address__en_:
		doc.address__en_ = address__en_
	if address__ar_:
		doc.address__ar_ = address__ar_
	if location__ar_:
		doc.location__ar_ = location__ar_
	if description__en_:
		doc.description__en_ = description__en_
	if description__ar_:
		doc.description__ar_ = description__ar_

	for key, value in extra.items():
		if value is not None:
			setattr(doc, key, value)

	doc.set("photos", [])
	for media in photos:
		doc.append("photos", {"media": media})

	if is_new:
		doc.insert(ignore_permissions=True)
	else:
		doc.save(ignore_permissions=True)
	return doc.name


def _next_unit_name():
	"""Return the next unused Property Units name based on existing records."""
	rows = frappe.db.sql("SELECT name FROM `tabProperty Units` WHERE name LIKE 'UNIT-%'")
	nums = []
	for (name,) in rows:
		try:
			nums.append(int(name.split("-", 1)[1]))
		except (IndexError, ValueError):
			continue
	next_num = max(nums) + 1 if nums else 1
	return f"UNIT-{next_num:06d}"
