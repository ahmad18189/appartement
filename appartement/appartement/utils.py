import frappe
from frappe.query_builder import DocType
from frappe.query_builder.functions import Count
from frappe.utils import nowdate


def get_api_keys(user):
	user_doc = frappe.get_doc("User", user)
	if not user_doc.api_key:
		user_doc.api_key = frappe.generate_hash(length=15)
	api_secret = frappe.generate_hash(length=15)
	user_doc.api_secret = api_secret
	user_doc.save()
	return user_doc.api_key, api_secret


def get_settings():
	settings_doc = frappe.get_single("Settings")
	return settings_doc


def get_areas(limit_page_length, limit_start):
	area_list = frappe.get_all(
		"Area",
		fields=["name", "area_name__en_", "area_name__ar_", "city__ar_", "city__en_", "area_picture"],
		limit_page_length=limit_page_length,
		limit_start=limit_start,
	)
	return area_list


def get_details(item_list, doctype):
	properties = []
	for item in item_list:
		properties.append(frappe.get_doc(doctype, item.name).as_dict())
	return properties


def new_contact(full_name, phone, email, subject, message):
	new_contact = frappe.new_doc("Contact Us")
	new_contact.update(
		{
			"full_name": full_name,
			"phone": phone,
			"email": email,
			"project": subject,
			"created_at": nowdate(),
			"message": message,
		}
	)
	new_contact.insert(ignore_permissions=True)
	return new_contact


def get_contact_info():
	contact_info = frappe.get_single("Contact Info")
	return contact_info


def get_cities():
	temp_cities = frappe.get_all("Area", fields=["city__en_"], limit_page_length=0)
	cities = list(dict.fromkeys([city["city__en_"] for city in temp_cities]))
	return cities


def find_blog(blog_name):
	"""Find a blog by document name or SEO slug."""
	blog_doc = frappe.db.get_value(
		"Media Center",
		{"name": blog_name},
		"*",
		as_dict=True,
	)

	if not blog_doc:
		blog_doc = frappe.db.get_value(
			"Media Center",
			{"slug__en_": blog_name},
			"*",
			as_dict=True,
		)

	if not blog_doc:
		blog_doc = frappe.db.get_value(
			"Media Center",
			{"slug__ar_": blog_name},
			"*",
			as_dict=True,
		)

	if not blog_doc:
		raise ValueError("invalid blog name")

	if not blog_doc.get("published"):
		raise ValueError("blog is not published")

	return blog_doc


def fina_project(name):
	project_name = frappe.get_value("Real Estate Project", {"name": name})
	if not project_name:
		raise ValueError("invalid project name")
	project_doc = frappe.get_doc("Real Estate Project", project_name)
	return project_doc


def find_property(name):
	property_name = frappe.get_value("Property Units", {"name": name}, as_dict=True)
	if not property_name:
		raise ValueError("invalid property name")
	property_doc = frappe.get_doc("Property Units", property_name)
	return property_doc.as_dict()


def get_projects():
	projects = frappe.get_all(
		"Real Estate Project",
		filters={"website_visible": 1},
		fields=["project_name", "project_name__ar_"],
		limit_page_length=0,
	)
	return projects


def get_all_questions():
	questions = frappe.get_all("Questions", fields=["*"], limit_page_length=0)
	return questions


def get_areas_unit(area_name=None):
	area = DocType("Area")
	project = DocType("Real Estate Project")
	unit = DocType("Property Units")

	if not area_name:
		query = (
			frappe.qb.from_(area)  # Start from the Area table
			.join(project)  # Join the Project table
			.on(project.area == area.name)  # Project has foreign key 'area' pointing to Area
			.join(unit)  # Join the Property Units table
			.on(
				unit.project == project.name
			)  # Property Units has foreign key 'project' pointing to Project
			.select(
				area.name.as_("area_name"), Count(unit.name).as_("unit_count")
			)  # Select Area name and count of units
			.where(
				(project.website_visible == 1)
				& (unit.property_status == "Submitted / فعال")
			)
			.groupby(area.name)  # Group by Area name to get the count of units for each area
		)
	else:
		query = (
			frappe.qb.from_(unit)  # Start from the Property Units table
			.join(project)  # Join the Project table
			.on(
				unit.project == project.name
			)  # Property Units has foreign key 'project' pointing to Project
			.join(area)  # Join the Area table
			.on(project.area == area.name)  # Project has foreign key 'area' pointing to Area
			.select(unit.star)  # Select all fields of Property Units
			.where(
				(area.area_name__ar_ == area_name) | (area.area_name__en_ == area_name)
			)  # Filter by Arabic or English area name
		)

	area_units = query.run(as_dict=True)

	return area_units


ALLOWED_ORDER_FIELDS = {
	"price": "price",
	"creation": "creation",
}


def get_valid_order_by(order_by_str):
	parts = order_by_str.strip().split()
	if not parts:
		return ""
	field = parts[0].lower()
	if field not in ALLOWED_ORDER_FIELDS:
		return ""
	direction = parts[1].lower() if len(parts) > 1 and parts[1].lower() in ["asc", "desc"] else "asc"
	return f"{ALLOWED_ORDER_FIELDS[field]} {direction}"


def get_about():
	about_us_doc = frappe.get_single("About Us")
	return about_us_doc.as_dict()


def get_page_seo(page_key):
	settings = get_settings()
	for row in settings.get("website_seo_pages") or []:
		if row.page_key == page_key:
			return row.as_dict()
	return {}


def get_csrf():
	csrf_token = frappe.sessions.get_csrf_token()
	return csrf_token
