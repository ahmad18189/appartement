# Copyright (c) 2025, Osama Othman and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import getdate, nowdate

from appartement.appartement.seo_utils import (
	ensure_unique_slug,
	slugify,
	sync_naming_series,
	validate_schema_markup,
)


class MediaCenter(Document):
	def before_insert(self):
		sync_naming_series("BLOG-")

	def validate(self):
		self._set_publish_defaults()
		self._generate_slugs()
		self._set_seo_defaults()
		validate_schema_markup(self.schema_markup)

	def _set_publish_defaults(self):
		if self.published and not self.published_on:
			self.published_on = self.created_at or nowdate()

	def _generate_slugs(self):
		if not self.slug__en_ and self.title__en_:
			self.slug__en_ = slugify(self.title__en_)

		if not self.slug__ar_ and self.title__ar_:
			self.slug__ar_ = slugify(self.title__ar_)

		if not self.slug__en_ and self.slug__ar_:
			self.slug__en_ = self.slug__ar_

		if not self.slug__ar_ and self.slug__en_:
			self.slug__ar_ = self.slug__ar_ or self.slug__en_

		if self.slug__en_:
			self.slug__en_ = ensure_unique_slug("Media Center", "slug__en_", self.slug__en_, self.name)

		if self.slug__ar_:
			self.slug__ar_ = ensure_unique_slug("Media Center", "slug__ar_", self.slug__ar_, self.name)

	def _set_seo_defaults(self):
		if not self.h1__en_:
			self.h1__en_ = self.title__en_

		if not self.h1__ar_:
			self.h1__ar_ = self.title__ar_

		if not self.meta_title__en_:
			self.meta_title__en_ = self.title__en_

		if not self.meta_title__ar_:
			self.meta_title__ar_ = self.title__ar_

		if not self.meta_description__en_:
			self.meta_description__en_ = self.excerpt__en_

		if not self.meta_description__ar_:
			self.meta_description__ar_ = self.excerpt__ar_

		if not self.og_title__en_:
			self.og_title__en_ = self.meta_title__en_

		if not self.og_title__ar_:
			self.og_title__ar_ = self.meta_title__ar_

		if not self.og_description__en_:
			self.og_description__en_ = self.meta_description__en_

		if not self.og_description__ar_:
			self.og_description__ar_ = self.meta_description__ar_

		if not self.og_image and self.thumbnail:
			self.og_image = self.thumbnail

		if not self.robots:
			self.robots = "Index"
