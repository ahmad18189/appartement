"""Set Use Cairo Font to 1 (enabled) on Settings so the website uses Cairo font after migrate."""
import frappe


def execute():
	try:
		settings = frappe.get_single("Settings")
		if hasattr(settings, "use_cairo_font"):
			settings.use_cairo_font = 1
			settings.flags.ignore_validate = True
			settings.save()
			frappe.db.commit()
	except Exception:
		# Column may not exist on first install; ignore
		pass
