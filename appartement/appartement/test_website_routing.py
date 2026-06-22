# Copyright (c) 2026, Osama Othman and Contributors
# See license.txt

from frappe.tests.utils import FrappeTestCase
from frappe.website.path_resolver import PathResolver


class TestWebsiteBlogRouting(FrappeTestCase):
	def test_blog_slug_resolves_to_vue_app(self):
		endpoint, renderer = PathResolver("blog/best-real-estate-investment-areas-in-riyadh").resolve()
		self.assertEqual(endpoint, "appartement")
		self.assertEqual(renderer.__class__.__name__, "TemplatePage")

	def test_blog_listing_resolves_to_vue_app(self):
		endpoint, _renderer = PathResolver("blog").resolve()
		self.assertEqual(endpoint, "appartement")

	def test_legacy_blog_detail_resolves_to_vue_app(self):
		endpoint, _renderer = PathResolver("blog-detail/BLOG-000001").resolve()
		self.assertEqual(endpoint, "appartement")
