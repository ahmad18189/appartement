import frappe
from frappe.model.meta import get_meta

from appartement.appartement.utils import (
	fina_project,
	find_blog,
	find_property,
	get_about,
	get_all_questions,
	get_areas,
	get_areas_unit,
	get_cities,
	get_contact_info,
	get_details,
	get_page_seo,
	get_projects,
	get_settings,
	get_valid_order_by,
)
from appartement.appartement.validators import parms_validation


@frappe.whitelist(allow_guest=True, methods=["GET"])
def get_website_settings():
	settings_doc = get_settings()
	settings_dict = settings_doc.as_dict()
	# Ensure use_cairo_font is always present (Check: 0 or 1) for frontend Cairo font toggle
	settings_dict["use_cairo_font"] = 1 if settings_doc.get("use_cairo_font") else 0
	frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 200)
	return {
		"status": {"message": "settings", "success": True, "code": 200},
		"data": {"settings": settings_dict},
	}


@frappe.whitelist(allow_guest=True, methods=["GET"])
def contact_info():
	contact_info = get_contact_info()
	frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 200)
	return {
		"status": {"message": "Contact info", "success": True, "code": 200},
		"data": {"contact_info": contact_info,},
	}


@frappe.whitelist(allow_guest=True, methods=["POST"])
def get_all_areas(page=1, page_size=6, area_name=None, all_aries=False):
	try:
		parms_validation(page, page_size)
	except ValueError as e:
		frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 400)
		return {
			"status": {"message": "invaled data", "success": False, "code": 400},
			"errors": {"message": f"{e}"},
		}

	if all_aries:
		page_size = frappe.db.count("Area")

	if area_name:
		try:
			# If area_name is provided, return all properties in this area
			properties = get_areas_unit(area_name)
			frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 200)
			return {
				"status": {"message": "Properties in area", "success": True, "code": 200},
				"data": {"properties": properties},
			}
		except Exception as e:
			frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 500)
			return {
				"status": {"message": "failed to get properties", "success": False, "code": 500},
				"errors": {"message": f"{e}"},
			}

	area_units = get_areas_unit()
	limit_start = (page - 1) * page_size

	try:
		area_list = get_areas(page_size, limit_start)

		for area in area_list:
			for matched_area in area_units:
				if area["name"] == matched_area["area_name"]:
					area["unit_count"] = matched_area["unit_count"]
			if not area.get("unit_count"):
				area["unit_count"] = 0
		total_count = frappe.db.count("Area")

		frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 200)
		return {
			"status": {"message": "Area list", "success": True, "code": 200, "count": total_count},
			"data": {"areas": area_list,},
		}
	except Exception as e:
		frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 500)
		return {
			"status": {"message": "failed to get Property Units", "success": False, "code": 500},
			"errors": {"message": f"{e}"},
		}


@frappe.whitelist(allow_guest=True, methods=["POST"])
def get_properties(page=1, page_size=6, filters={}, order_by=""):
	try:
		parms_validation(page, page_size)
	except ValueError as e:
		frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 400)
		return {
			"status": {"message": "invalid data", "success": False, "code": 400},
			"errors": {"message": str(e)},
		}

	order_by = get_valid_order_by(order_by)
	limit_start = (page - 1) * page_size

	# Initialize base_filters as an array
	base_filters = [["property_status", "=", "Submitted / فعال"]]

	filters.pop("order_by", None)

	if filters.get("area"):
		area = filters.pop("area")
		projects_area = frappe.get_all(
			"Real Estate Project", {"area": area}, pluck="name", limit_page_length=0
		)
		base_filters.append(["project", "in", projects_area])

	if filters.get("area_sqm_from") and filters.get("area_sqm_to"):
		area_sqm_from = float(filters.pop("area_sqm_from"))
		area_sqm_to = float(filters.pop("area_sqm_to"))
		# Add both conditions separately
		base_filters.append(["area_sqm", ">=", area_sqm_from])
		base_filters.append(["area_sqm", "<=", area_sqm_to])
		base_filters.append(["area_sqm", "is", "set"])
	if filters:
		# Add the remaining filters
		for key, value in filters.items():
			base_filters.append([key, "like", f"%{value}%"])

	params = {
		"filters": base_filters,
		"limit_page_length": page_size,
		"limit_start": limit_start,
	}
	if order_by:
		params["order_by"] = order_by

	count_parms = params["filters"]

	try:
		properties_names = frappe.get_all("Property Units", **params)
		properties = get_details(properties_names, "Property Units")
		# Update the total_count filter to match the array format
		total_count = frappe.db.count("Property Units", count_parms)

		frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 200)
		return {
			"status": {"message": "list of Property Units", "success": True, "code": 200},
			"data": {
				"properties": properties,
				"page": page,
				"page_size": page_size,
				"total_count": total_count,
			},
		}
	except Exception as e:
		frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 500)
		return {
			"status": {"message": "failed to get Property Units", "success": False, "code": 500},
			"errors": {"message": str(e)},
		}


@frappe.whitelist(allow_guest=True, methods=["GET"])
def get_page_seo_data(page_key):
	page_seo = get_page_seo(page_key)
	frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 200)
	return {
		"status": {"message": "page seo", "success": True, "code": 200},
		"data": {"page_seo": page_seo},
	}


@frappe.whitelist(allow_guest=True, methods=["POST"])
def get_blogs(page=1, page_size=6, category=None):
	try:
		parms_validation(page, page_size)
	except ValueError as e:
		frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 400)
		return {
			"status": {"message": "invaled data", "success": False, "code": 400},
			"errors": {"message": f"{e}"},
		}

	limit_start = (page - 1) * page_size
	filters = {"published": 1}
	if category:
		filters["category"] = ("like", f"%{category}%")

	try:
		blogs_names = frappe.get_all(
			"Media Center",
			filters=filters,
			limit_page_length=page_size,
			limit_start=limit_start,
			order_by="created_at desc",
		)

		blogs = get_details(blogs_names, "Media Center")

		total_count = frappe.db.count("Media Center", filters)

		frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 200)
		return {
			"status": {"message": "list of blogs", "success": True, "code": 200},
			"data": {"blogs": blogs, "page": page, "page_size": page_size, "total_count": total_count,},
		}
	except Exception as e:
		frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 500)
		return {
			"status": {"message": "failed to get blogs", "success": False, "code": 500},
			"errors": {"message": f"{e}"},
		}


@frappe.whitelist(allow_guest=True, methods=["GET"])
def get_all_cities():
	cities = get_cities()
	frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 200)
	return {
		"status": {"message": "cities list", "success": True, "code": 200},
		"data": {"cities": cities,},
	}


@frappe.whitelist(allow_guest=True, methods=["GET"])
def get_all_projects():
	projects = get_projects()
	frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 200)
	return {
		"status": {"message": "projects list", "success": True, "code": 200},
		"data": {"projects": projects,},
	}


@frappe.whitelist(allow_guest=True, methods=["POST"])
def get_project_list(page=1, page_size=6):
	try:
		parms_validation(page, page_size)
	except ValueError as e:
		frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 400)
		return {
			"status": {"message": "invalid data", "success": False, "code": 400},
			"errors": {"message": str(e)},
		}

	limit_start = (page - 1) * page_size

	try:
		project_filters = {"website_visible": 1}
		projects_names = frappe.get_all(
			"Real Estate Project",
			filters=project_filters,
			limit_page_length=page_size,
			limit_start=limit_start,
		)

		projects = get_details(projects_names, "Real Estate Project")

		total_count = frappe.db.count("Real Estate Project", project_filters)

		frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 200)
		return {
			"status": {"message": "list of projects", "success": True, "code": 200},
			"data": {
				"projects": projects,
				"page": page,
				"page_size": page_size,
				"total_count": total_count,
			},
		}
	except Exception as e:
		frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 500)
		return {
			"status": {"message": "failed to get projects", "success": False, "code": 500},
			"errors": {"message": str(e)},
		}


@frappe.whitelist(allow_guest=True, methods=["POST"])
def get_project_by_name(project_name):
	if not project_name:
		frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 400)
		return {
			"status": {"message": "invaled data", "success": False, "code": 400},
			"errors": {"message": "invalid json body"},
		}

	try:
		project_doc = fina_project(project_name)

		frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 200)
		return {
			"status": {"message": "project info", "success": True, "code": 200},
			"data": {"project": project_doc.as_dict(),},
		}
	except ValueError as e:
		frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 500)
		return {
			"status": {"message": "failed to get project info", "success": False, "code": 500},
			"errors": {"message": f"{e}"},
		}


@frappe.whitelist(allow_guest=True, methods=["GET"])
def get_unit_types():
	unit_types = get_meta("Property Units").get_field("unit_feature").options.split("\n")
	return {
		"status": {"message": "unit_types list", "success": True, "code": 200},
		"data": {"unit_types": unit_types,},
	}


@frappe.whitelist(allow_guest=True, methods=["GET"])
def get_categories():
	categories = get_meta("Media Center").get_field("category").options.split("\n")
	return {
		"status": {"message": "unit_types list", "success": True, "code": 200},
		"data": {"categories": categories,},
	}


@frappe.whitelist(allow_guest=True, methods=["POST"])
def get_blog_by_name(blog_name):
	if not blog_name:
		frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 400)
		return {
			"status": {"message": "invaled data", "success": False, "code": 400},
			"errors": {"message": "invalid json body"},
		}

	try:
		blog_doc = find_blog(blog_name)

		frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 200)
		return {
			"status": {"message": "blog info", "success": True, "code": 200},
			"data": {"blog": blog_doc,},
		}
	except ValueError as e:
		frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 500)
		return {
			"status": {"message": "failed to get blog info", "success": False, "code": 500},
			"errors": {"message": f"{e}"},
		}


@frappe.whitelist(allow_guest=True, methods=["POST"])
def get_property_by_name(property_name):
	if not property_name:
		frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 400)
		return {
			"status": {"message": "invaled data", "success": False, "code": 400},
			"errors": {"message": "invalid json body"},
		}

	try:
		property_doc = find_property(property_name)

		frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 200)
		return {
			"status": {"message": "property info", "success": True, "code": 200},
			"data": {"property": property_doc,},
		}
	except ValueError as e:
		frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 500)
		return {
			"status": {"message": "failed to get property info", "success": False, "code": 500},
			"errors": {"message": f"{e}"},
		}


@frappe.whitelist(allow_guest=True, methods=["GET"])
def getQuestions():
	questions = get_all_questions()

	return {
		"status": {"message": "questions list", "success": True, "code": 200},
		"data": {"questions": questions},
	}


@frappe.whitelist(allow_guest=True, methods=["GET"])
def get_about_Us():
	about_us_doc = get_about()
	return {
		"status": {"message": "about_us info", "success": True, "code": 200},
		"data": {"about_us": about_us_doc},
	}
