def parms_validation(page, page_size):
	if not isinstance(page, int) or not isinstance(page_size, int) or page <= 0 or page_size <= 0:
		raise ValueError("invalid page and page_size field")


def contact_data_validation(full_name, phone, email, subject, message):
	if not full_name or not phone or not email or not subject or not message:
		raise ValueError("invalida contact body")


def user_auth_validation(user, password):
	if not user or not password:
		raise ValueError("invalid user or password field")
