app_name = "appartement"
app_title = "Appartement"
app_publisher = "Osama Othman"
app_description = "real estate project"
app_email = "narokamyraid19999@gmail.com"
app_license = "mit"

# Fixtures for migration: export all app data (use: bench export-fixtures --site dev1.milestoneksa.com)
fixtures = [
	"Number Card",
	"Area",
	"About Us",
	"Company Email",
	"Company Phone",
	"Contact Info",
	"Contact Us",
	"Media Center",
	"Project Gallary",
	"Property Units",
	"Questions",
	"Real Estate Project",
	"Settings",
	"Unit Gallery",
]

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "appartement",
# 		"logo": "/assets/appartement/logo.png",
# 		"title": "Appartement",
# 		"route": "/appartement",
# 		"has_permission": "appartement.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/appartement/css/appartement.css"
# app_include_js = "/assets/appartement/js/appartement.js"

# include js, css files in header of web template
# web_include_css = "/assets/appartement/css/appartement.css"
# web_include_js = "/assets/appartement/js/appartement.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "appartement/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
doctype_js = {"Settings": "public/js/settings.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "appartement/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
home_page = "appartement"

website_path_resolver = [
	"appartement.appartement.website.resolve_path",
]

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
jinja = {
	"methods": ["appartement.appartement.utils.get_csrf"]
	# "filters": "appartement.utils.jinja_filters"
}

# Installation
# ------------

# before_install = "appartement.install.before_install"
# after_install = "appartement.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "appartement.uninstall.before_uninstall"
# after_uninstall = "appartement.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "appartement.utils.before_app_install"
# after_app_install = "appartement.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "appartement.utils.before_app_uninstall"
# after_app_uninstall = "appartement.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "appartement.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"appartement.tasks.all"
# 	],
# 	"daily": [
# 		"appartement.tasks.daily"
# 	],
# 	"hourly": [
# 		"appartement.tasks.hourly"
# 	],
# 	"weekly": [
# 		"appartement.tasks.weekly"
# 	],
# 	"monthly": [
# 		"appartement.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "appartement.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "appartement.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "appartement.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["appartement.utils.before_request"]
# after_request = ["appartement.utils.after_request"]

# Job Events
# ----------
# before_job = ["appartement.utils.before_job"]
# after_job = ["appartement.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"appartement.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

website_route_rules = [
	# Redirect all Vue.js routes to the main app page
	{"from_route": "/about-us", "to_route": "appartement"},
	{"from_route": "/blog", "to_route": "appartement"},
	{"from_route": "/blog/<path:blog_path>", "to_route": "appartement"},
	{"from_route": "/blog-detail/<path:id>", "to_route": "appartement"},
	{"from_route": "/faq", "to_route": "appartement"},
	{"from_route": "/contact", "to_route": "appartement"},
	{"from_route": "/grid", "to_route": "appartement"},
	{"from_route": "/grid/<path:id>", "to_route": "appartement"},
	{"from_route": "/property/<path:id>", "to_route": "appartement"},
	{"from_route": "/projects", "to_route": "appartement"},
	{"from_route": "/project/<path:id>", "to_route": "appartement"},
	{"from_route": "/404", "to_route": "appartement"},
] 