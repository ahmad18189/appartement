import frappe

from appartement.appartement.seo_utils import slugify, sync_naming_series


def execute():
	sync_naming_series("BLOG-")
	backfill_media_center_slugs()
	seed_website_seo_pages()


def backfill_media_center_slugs():
	blogs = frappe.get_all("Media Center", fields=["name", "title__en_", "title__ar_", "published"], limit_page_length=0)
	for blog in blogs:
		doc = frappe.get_doc("Media Center", blog.name)
		updated = False

		if not doc.slug__en_ and doc.title__en_:
			doc.slug__en_ = slugify(doc.title__en_)
			updated = True

		if not doc.slug__ar_ and doc.title__ar_:
			doc.slug__ar_ = slugify(doc.title__ar_)
			updated = True

		if doc.published is None:
			doc.published = 1
			updated = True

		if updated:
			doc.flags.ignore_validate = False
			doc.save(ignore_permissions=True)

	frappe.db.commit()


def seed_website_seo_pages():
	settings = frappe.get_single("Settings")
	if settings.get("website_seo_pages"):
		return

	default_pages = [
		{"page_key": "home", "slug_path": "/"},
		{"page_key": "about_us", "slug_path": "/about-us"},
		{"page_key": "contact", "slug_path": "/contact"},
		{"page_key": "projects", "slug_path": "/projects"},
		{"page_key": "properties", "slug_path": "/grid"},
		{"page_key": "blog", "slug_path": "/blog"},
		{"page_key": "faq", "slug_path": "/faq"},
	]

	for page in default_pages:
		settings.append("website_seo_pages", page)

	settings.save(ignore_permissions=True)
	frappe.db.commit()
