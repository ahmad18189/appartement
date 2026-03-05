# Copyright (c) 2025, Osama Othman and contributors
# For license information, please see license.txt

import json

import frappe

# import frappe
import requests
from frappe.model.document import Document

api_key = "d73aa42f2b401b4bc2f8f78f5e9480ca"


class ContactUs(Document):
	def validate(self):
		frappe.enqueue(
			"appartement.appartement.doctype.contact_us.contact_us.send_email", doc=self.as_dict()
		)


@frappe.whitelist()
def send_email(doc):
	website_settings = frappe.get_single("Settings")
	customer_email = doc.get("email")
	sales_emdil = website_settings.sales_email
	sender_email = doc.get("full_name")

	message = (
		f"customer {doc.get('full_name')}, "
		f"phone_number: {doc.get('phone')}, "
		f"email_address: {doc.get('email')}, "
		f"subject: {doc.get('project')}, "
		f"message: {doc.get('message')}"
	)

	payload = {
		"from": {"email": customer_email, "name": sender_email},
		"to": [{"email": sales_emdil}],
		"subject": "New Contact!",
		"text": message,
		"category": "Integration Test",
	}

	url = "https://sandbox.api.mailtrap.io/api/send/3589335"

	headers = {
		"Authorization": f"Bearer {api_key}",  # خلي الـ API Key في site_config.json
		"Content-Type": "application/json",
	}

	response = requests.post(url, headers=headers, data=json.dumps(payload))
	frappe.logger().info(f"Mailtrap response: {response.status_code} - {response.text}")
