import frappe

from appartement.appartement.utils import get_api_keys
from appartement.appartement.validators import user_auth_validation


@frappe.whitelist(allow_guest=True, methods=["POST"])
def user_login(user, password):
	try:
		user_auth_validation(user, password)
	except ValueError:
		frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 400)
		return {
			"status": {"message": "authentication failed", "success": False, "code": 400},
			"errors": {"message": "invalid json body"},
		}

	try:
		auth_manager = frappe.auth.LoginManager()
		auth_manager.authenticate(user, password)
		auth_manager.post_login()
	except frappe.exceptions.AuthenticationError:
		frappe.clear_messages()
		frappe.local.response["http_status_code"] = frappe.response.get("http_status_code", 400)
		return {
			"status": {"message": "authentication failed", "success": False, "code": 400},
			"errors": {"message": "invalid user or password"},
		}

	api_key, api_secret = get_api_keys(frappe.local.session.user)

	return {
		"status": {"message": "authenticated successfully", "success": True, "code": 200},
		"data": {"api_key": api_key, "api_secret": api_secret,},
	}
