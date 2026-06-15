#!/usr/bin/env python3
"""
Build or sync the Sales workspace for the Appartement app.
Run after migrate to ensure the Sales workspace is created/updated from JSON.

Usage:
    bench --site your-site.com execute appartement.setup.build_workspace.import_sales_workspace
"""

import os

import frappe
from frappe.modules.import_file import import_file_by_path


def import_sales_workspace():
	"""Import Sales workspace from JSON file."""
	app_path = frappe.get_app_path("appartement")
	# Workspace JSON: get_app_path returns .../apps/appartement/appartement; file is appartement/workspace/sales/sales.json
	workspace_path = os.path.join(
		app_path,
		"appartement",
		"workspace",
		"sales",
		"sales.json",
	)

	if not os.path.exists(workspace_path):
		print(f"Sales workspace JSON not found at: {workspace_path}")
		return

	import_file_by_path(
		workspace_path,
		force=True,
		ignore_version=True,
	)
	frappe.db.commit()
	print("Sales workspace imported successfully.")


def build_sales_workspace_content(workspace_name="Sales"):
	"""
	Build content blocks from links and shortcuts for the Sales workspace.
	Use this if the workspace appears empty or you need to regenerate content.
	"""
	import json

	if not frappe.db.exists("Workspace", workspace_name):
		print(f"Workspace '{workspace_name}' not found.")
		return

	ws = frappe.get_doc("Workspace", workspace_name)
	content = []

	# Shortcuts section
	if ws.shortcuts:
		content.append({
			"type": "header",
			"data": {"text": "Quick Access", "level": 4, "col": 12},
		})
		for shortcut in ws.shortcuts:
			content.append({
				"type": "shortcut",
				"data": {"shortcut_name": shortcut.label, "col": 3},
			})

	# Number cards section
	if getattr(ws, "number_cards", None):
		content.append({"type": "spacer", "data": {"col": 12}})
		content.append({
			"type": "header",
			"data": {"text": "Sales Overview", "level": 4, "col": 12},
		})
		for nc in ws.number_cards:
			content.append({
				"type": "number_card",
				"data": {"number_card_name": nc.number_card_name, "col": 3},
			})

	# Charts section
	if getattr(ws, "charts", None):
		content.append({"type": "spacer", "data": {"col": 12}})
		content.append({
			"type": "header",
			"data": {"text": "Property Analytics", "level": 4, "col": 12},
		})
		for chart in ws.charts:
			content.append({
				"type": "chart",
				"data": {"chart_name": chart.get("label") or chart.get("chart_name"), "col": 6},
			})

	ws.content = json.dumps(content)
	ws.flags.ignore_links = True
	ws.save(ignore_permissions=True)
	frappe.db.commit()
	print(f"Workspace '{workspace_name}' content built successfully.")
