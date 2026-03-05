from __future__ import unicode_literals

import re

import frappe
from frappe import _


def execute(filters=None):
	columns = get_columns()
	data = get_data(filters)

	# Create chart data aggregated only by project
	chart_data = create_chart_data(data)

	# Return with chart configuration
	return columns, data, None, chart_data


def get_columns():
	return [
		{"fieldname": "project_name", "label": _("Project Name"), "fieldtype": "Data", "width": 180},
		{"fieldname": "status", "label": _("Status"), "fieldtype": "Data", "width": 120},
		{"fieldname": "count", "label": _("Count"), "fieldtype": "Int", "width": 100},
	]


def normalize_project_name(name):
	"""Normalize project name to avoid duplicates in chart"""
	if not name:
		return ""
	# Convert to string, strip whitespace, convert to title case
	name = str(name).strip()
	# Remove any non-alphanumeric characters
	name = re.sub(r"[^\w\s]", "", name)
	# Replace multiple spaces with single space
	name = re.sub(r"\s+", " ", name)
	# Convert to title case for consistent display
	return name.strip()


def create_chart_data(data):
	"""Create chart data that only aggregates by project"""
	project_totals = {}

	# Aggregate by project name only
	for row in data:
		project_name = row.get("project_name", "")
		normalized_name = normalize_project_name(project_name)
		if not normalized_name:
			continue

		count = row.get("count", 0)

		if normalized_name in project_totals:
			project_totals[normalized_name]["count"] += count
		else:
			project_totals[normalized_name] = {"project_name": project_name, "count": count}

	# Convert to format needed for chart
	labels = []
	values = []
	for project in project_totals.values():
		labels.append(project["project_name"])
		values.append(project["count"])

	# Return chart configuration
	return {
		"data": {"labels": labels, "datasets": [{"name": "Number of Units", "values": values}]},
		"type": "pie",
		"height": 300,
		"colors": [
			"#F0F4F7",
			"#FF8A8A",
			"#FFEEAD",
			"#5CB85C",
			"#5BC0DE",
			"#7CD6FD",
			"#B8A2C8",
			"#C7C9CB",
		],
	}


def get_data(filters):
	# Get all property units data
	return frappe.db.sql(
		"""
        SELECT
            pu.project_name,
            pu.status,
            COUNT(*) as count
        FROM
            `tabProperty Units` pu
        GROUP BY
            pu.project_name
        ORDER BY
            pu.project_name
        """,
		as_dict=1,
	)
