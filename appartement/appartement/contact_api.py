import frappe

from appartement.appartement.utils import new_contact
from appartement.appartement.validators import contact_data_validation


@frappe.whitelist(allow_guest=True, methods=["POST"])
def create_contact(full_name, phone, email, subject, message):
	try:
		contact_data_validation(full_name, phone, email, subject, message)
	except ValueError as e:
		frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 400)
		return {
			"status": {"message": "invaled data", "success": False, "code": 400},
			"errors": {"message": f"{e}"},
		}

	try:
		contact_doc = new_contact(full_name, phone, email, subject, message)
		frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 200)
		return {
			"status": {"message": "contact info", "success": True, "code": 200},
			"data": {"contact": contact_doc,},
		}
	except ValueError as e:
		frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 500)
		return {
			"status": {"message": "failed to create contact", "success": False, "code": 500},
			"errors": {"message": f"{e}"},
		}
