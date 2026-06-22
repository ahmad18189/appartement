# Copyright (c) 2025, Osama Othman and Contributors
# See license.txt

import frappe
from frappe.tests.utils import FrappeTestCase

from appartement.appartement.seo_utils import ensure_unique_slug, slugify, validate_schema_markup


class TestSEOUtils(FrappeTestCase):
	def test_slugify_english(self):
		self.assertEqual(slugify("Best Real Estate in Riyadh"), "best-real-estate-in-riyadh")

	def test_slugify_arabic(self):
		slug = slugify("أفضل مناطق الاستثمار")
		self.assertTrue(slug)
		self.assertNotIn(" ", slug)

	def test_validate_schema_markup_valid(self):
		validate_schema_markup('{"@context": "https://schema.org"}')

	def test_validate_schema_markup_invalid(self):
		with self.assertRaises(frappe.ValidationError):
			validate_schema_markup("{invalid-json")

	def test_ensure_unique_slug(self):
		existing = frappe.get_all("Media Center", pluck="name", limit=1)
		if not existing:
			self.skipTest("No Media Center records available")

		doc = frappe.get_doc("Media Center", existing[0])
		unique_slug = ensure_unique_slug("Media Center", "slug__en_", doc.slug__en_ or "test-slug", doc.name)
		self.assertEqual(unique_slug, doc.slug__en_ or unique_slug)


class TestMediaCenter(FrappeTestCase):
	def test_media_center_slug_and_seo_defaults(self):
		doc = frappe.get_doc(
			{
				"doctype": "Media Center",
				"title__en_": "SEO Test Article",
				"title__ar_": "مقال اختبار SEO",
				"category": "News / أخبار",
				"created_at": frappe.utils.today(),
				"content__en_": "<p>English content</p>",
				"content__ar_": "<p>محتوى عربي</p>",
				"excerpt__en_": "English excerpt",
				"excerpt__ar_": "ملخص عربي",
				"published": 1,
			}
		)
		doc.insert(ignore_permissions=True)

		self.assertTrue(doc.slug__en_)
		self.assertEqual(doc.meta_title__en_, doc.title__en_)
		self.assertEqual(doc.meta_description__en_, doc.excerpt__en_)
		self.assertEqual(doc.h1__en_, doc.title__en_)
		self.assertEqual(doc.robots, "Index")

		doc.delete(ignore_permissions=True)

	def test_media_center_unique_slug_generation(self):
		first = frappe.get_doc(
			{
				"doctype": "Media Center",
				"title__en_": "Duplicate Slug Article",
				"title__ar_": "مقال مكرر",
				"category": "News / أخبار",
				"created_at": frappe.utils.today(),
				"content__en_": "<p>First</p>",
				"content__ar_": "<p>أول</p>",
				"published": 1,
			}
		)
		first.insert(ignore_permissions=True)

		second = frappe.get_doc(
			{
				"doctype": "Media Center",
				"title__en_": "Duplicate Slug Article",
				"title__ar_": "مقال مكرر 2",
				"category": "News / أخبار",
				"created_at": frappe.utils.today(),
				"content__en_": "<p>Second</p>",
				"content__ar_": "<p>ثاني</p>",
				"published": 1,
			}
		)
		second.insert(ignore_permissions=True)

		self.assertNotEqual(first.slug__en_, second.slug__en_)

		first.delete(ignore_permissions=True)
		second.delete(ignore_permissions=True)


class TestMediaCenterAPI(FrappeTestCase):
	def test_get_blogs_counts_media_center(self):
		from appartement.appartement.home_api import get_blogs

		response = get_blogs(page=1, page_size=6)
		self.assertTrue(response["status"]["success"])
		self.assertIn("total_count", response["data"])
		self.assertIsInstance(response["data"]["total_count"], int)

	def test_find_blog_by_slug_or_name(self):
		from appartement.appartement.utils import find_blog

		doc = frappe.get_doc(
			{
				"doctype": "Media Center",
				"title__en_": "Lookup Test Article",
				"title__ar_": "مقال بحث",
				"category": "News / أخبار",
				"created_at": frappe.utils.today(),
				"content__en_": "<p>Lookup</p>",
				"content__ar_": "<p>بحث</p>",
				"published": 1,
			}
		)
		doc.insert(ignore_permissions=True)

		by_name = find_blog(doc.name)
		by_slug = find_blog(doc.slug__en_)

		self.assertEqual(by_name.name, doc.name)
		self.assertEqual(by_slug.name, doc.name)

		doc.delete(ignore_permissions=True)
