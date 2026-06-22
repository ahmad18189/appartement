"""Build and send Arabic unit status summary emails from Settings template."""

import json
from datetime import datetime

import frappe
from frappe.utils import escape_html, get_url, validate_email_address

STATUS_AR = {
	"Available / متوفرة": "متوفرة",
	"Not Available / غير متوفرة": "غير متوفرة",
	"Reserved / محجوزة": "محجوزة",
	"Sold / مباعة": "مباعة",
	"Under Construction/ تحت الإنشاء": "تحت الإنشاء",
}

TYPE_AR = {
	"For Sell / للبيع": "للبيع",
	"For Rent / للأجار": "للإيجار",
}

PROJECT_STATUS_AR = {
	"Available / متوفر": "متوفر",
	"Under construction / قيد الأنشاء": "قيد الإنشاء",
}

BADGE_STYLE = (
	"display:inline-block;padding:3px 10px;border-radius:12px;"
	"font-size:12px;font-weight:600;line-height:1.4;white-space:nowrap;"
)

TYPE_COLORS = {
	"For Sell / للبيع": ("#1565c0", "#e3f2fd"),
	"For Rent / للأجار": ("#6a1b9a", "#f3e5f5"),
}

STATUS_COLORS = {
	"Available / متوفرة": ("#2e7d32", "#e8f5e9"),
	"Not Available / غير متوفرة": ("#c62828", "#ffebee"),
	"Reserved / محجوزة": ("#ef6c00", "#fff3e0"),
	"Sold / مباعة": ("#546e7a", "#eceff1"),
	"Under Construction/ تحت الإنشاء": ("#f57f17", "#fff8e1"),
}

REASON_COLORS = {
	"rented": ("#c62828", "#ffebee"),
	"under_construction": ("#f57f17", "#fff8e1"),
	"reserved": ("#ef6c00", "#fff3e0"),
	"sold": ("#546e7a", "#eceff1"),
}

DEFAULT_SUBJECT = "تقرير حالة الوحدات العقارية — {website_name} — {date}"
DEFAULT_TITLE = "تقرير حالة وحدات العقارات"
DEFAULT_INTRO = (
	"مرحباً،\n\n"
	"فيما يلي ملخص حالة {unit_count} وحدة على الموقع ضمن {project_count} مشاريع بتاريخ {date}:"
)
DEFAULT_SUMMARY_TITLE = "ملخص سريع"
DEFAULT_FOOTER = "عرض الوحدات: {grid_url}"

COUNT_AR = {
	1: "الواحدة",
	2: "الاثنتين",
	3: "الثلاث",
	4: "الأربعة",
	5: "الخمس",
	6: "الست",
	7: "السبع",
	8: "الثمان",
	9: "التسع",
	10: "العشر",
}


def _feature_labels(unit_feature):
	feature = (unit_feature or "").lower()
	if "warehouse" in feature or "مستودع" in feature:
		return {
			"sg": "المستودع",
			"du": "المستودعان",
			"pl": "المستودعات",
			"unit": "مستودعاً",
		}
	if "shop" in feature or "متجر" in feature:
		return {
			"sg": "المعرض",
			"du": "المعرضان",
			"pl": "المعارض",
			"unit": "معرضاً",
		}
	return {
		"sg": "الشقة",
		"du": "الشقتان",
		"pl": "الشقق",
		"unit": "شقة",
	}


def _count_with_plural(plural, count):
	if count in COUNT_AR:
		return f"{plural} {COUNT_AR[count]}"
	return f"{count} {plural}"


def _single_type_label(units):
	types = sorted({_type_label_ar(u.type) for u in units})
	return types[0] if len(types) == 1 else " / ".join(types)


def _describe_all_available(units, available):
	count = len(available)
	labels = _feature_labels(available[0].get("unit_feature"))
	type_label = _single_type_label(available)

	if count == 1:
		return f"{labels['sg']} متوفرة {type_label}"
	if count == 2:
		return f"{labels['du']} متوفرتان {type_label}"
	if count == len(units):
		return f"جميع {labels['pl']} متوفرة {type_label}"
	if count <= 10:
		return f"{_count_with_plural(labels['pl'], count)} متوفرة {type_label}"
	return f"جميع {labels['pl']} ({count}) متوفرة {type_label}"


def _describe_all_unavailable(units, unavailable):
	count = len(unavailable)
	labels = _feature_labels(unavailable[0].get("unit_feature"))
	reasons = {_reason_text(u) for u in unavailable}
	reason = next(iter(reasons)) if len(reasons) == 1 else None

	if reason == "مؤجرة":
		if count == 1:
			return f"{labels['sg']} مؤجر حالياً وغير متاح للعرض"
		if count == 2:
			return f"{labels['du']} مؤجران حالياً وغير متاحين للعرض"
		if count <= 10:
			return f"{_count_with_plural(labels['pl'], count)} مؤجرة حالياً وغير متاحة للعرض"
		return f"جميع {labels['pl']} ({count}) مؤجرة حالياً وغير متاحة للعرض"

	if reason:
		if count == 1:
			return f"{labels['sg']} غير متوفرة ({reason})"
		if count == 2:
			return f"{labels['du']} غير متوفرتان ({reason})"
		return f"{_count_with_plural(labels['pl'], count)} غير متوفرة ({reason})"

	parts = [
		f"{escape_html(_unit_label(u))} ({escape_html(_reason_text(u))})"
		for u in unavailable
	]
	return f"{count} غير متوفرة: {'؛ '.join(parts)}"


def _describe_mixed_units(units, available, unavailable, other):
	parts = []
	if available:
		labels = _feature_labels(available[0].get("unit_feature"))
		type_label = _single_type_label(available)
		parts.append(f"{len(available)} {labels['unit']} متوفرة {type_label}")
	if unavailable:
		if len(unavailable) == len(units):
			parts.append(_describe_all_unavailable(units, unavailable))
		else:
			reason_parts = [
				f"{escape_html(_unit_label(u))} ({escape_html(_reason_text(u))})"
				for u in unavailable
			]
			parts.append(f"{len(unavailable)} غير متوفرة: {'؛ '.join(reason_parts)}")
	if other:
		other_parts = [
			f"{escape_html(_unit_label(u))} ({_status_label_ar(u.status)})"
			for u in other
		]
		parts.append("؛ ".join(other_parts))
	return "، ".join(parts)


def _summarize_project_natural(project, units):
	"""One-line Arabic summary per project from live unit data."""
	project_name = project.get("project_name__ar_") or units[0].project_name__ar_
	project_status = PROJECT_STATUS_AR.get(project.get("status"), "")

	available = [u for u in units if _is_available(u.status)]
	unavailable = [u for u in units if _is_unavailable(u.status)]
	other = [u for u in units if u not in available and u not in unavailable]

	body_parts = []
	if project_status == "قيد الإنشاء":
		body_parts.append("المشروع قيد الإنشاء")

	total = len(units)
	if len(available) == total:
		body_parts.append(_describe_all_available(units, available))
	elif len(unavailable) == total:
		body_parts.append(_describe_all_unavailable(units, unavailable))
	else:
		body_parts.append(_describe_mixed_units(units, available, unavailable, other))

	if len(body_parts) == 2 and body_parts[0] == "المشروع قيد الإنشاء":
		summary_text = f"{body_parts[0]}، و{body_parts[1]}"
	else:
		summary_text = "، ".join(body_parts)

	return f"<strong>{escape_html(project_name)}</strong>: {summary_text}."


def _build_dynamic_summary_html(grouped, projects):
	"""Build natural Arabic summary bullets from live unit data."""
	items = []
	for project_id, project_units in grouped.items():
		project = projects.get(project_id, {})
		items.append(
			f"<li>{_summarize_project_natural(project, project_units)}</li>"
		)

	if not items:
		return "<p style='color:#888;'>لا توجد وحدات نشطة حالياً.</p>"

	return (
		"<ul style='direction:rtl;text-align:right;color:#444;line-height:1.9;"
		"margin:0;padding-right:20px;'>"
		+ "".join(items)
		+ "</ul>"
	)


def _build_dynamic_summary_text(grouped, projects):
	lines = []
	for project_id, project_units in grouped.items():
		project = projects.get(project_id, {})
		line = _summarize_project_natural(project, project_units)
		lines.append(line.replace("<strong>", "").replace("</strong>", ""))
	return "\n".join(lines)


def _email_context(settings, units, grouped, projects):
	today = datetime.now().strftime("%Y-%m-%d")
	site_url = get_url()
	summary_html = _build_dynamic_summary_html(grouped, projects)
	summary_text = _build_dynamic_summary_text(grouped, projects)
	tables_html = _build_project_tables_html(grouped, projects)
	return {
		"website_name": settings.get("website_name__ar_") or "ذا مايلستون بروبرتيز",
		"date": today,
		"unit_count": len(units),
		"project_count": len(grouped),
		"grid_url": f"{site_url}/grid",
		"dynamic_summary": summary_html,
		"dynamic_summary_text": summary_text.replace("\n", "<br>"),
		"dynamic_tables": tables_html,
	}


def _get_active_units():
	return frappe.get_all(
		"Property Units",
		filters={"property_status": "Submitted / فعال"},
		fields=[
			"name",
			"title__ar_",
			"title__en_",
			"project",
			"project_name",
			"project_name__ar_",
			"unit_feature",
			"status",
			"type",
			"reason__ar_",
			"unavailability_reason",
		],
		order_by="project_name asc, name asc",
	)


def _get_projects_map():
	projects = frappe.get_all(
		"Real Estate Project",
		filters={"website_visible": 1},
		fields=["name", "project_name", "project_name__ar_", "status", "website_link"],
	)
	return {p.name: p for p in projects}


def _status_label_ar(status):
	return STATUS_AR.get(status, (status or "").split("/")[-1].strip())


def _type_label_ar(unit_type):
	return TYPE_AR.get(unit_type, (unit_type or "").split("/")[-1].strip())


def _badge(label, color, background, muted=False):
	text = escape_html(label or "—")
	if muted or not label or label == "—":
		return (
			f'<span style="{BADGE_STYLE}background:#f5f5f5;color:#9e9e9e;">'
			f"{text}</span>"
		)
	return (
		f'<span style="{BADGE_STYLE}background:{background};color:{color};">'
		f"{text}</span>"
	)


def _type_badge(unit_type):
	label = _type_label_ar(unit_type)
	colors = TYPE_COLORS.get(unit_type)
	if colors:
		return _badge(label, colors[0], colors[1])
	return _badge(label, "#424242", "#eeeeee")


def _status_badge(status):
	label = _status_label_ar(status)
	colors = STATUS_COLORS.get(status)
	if colors:
		return _badge(label, colors[0], colors[1])
	if _is_available(status):
		return _badge(label, "#2e7d32", "#e8f5e9")
	if _is_unavailable(status):
		return _badge(label, "#c62828", "#ffebee")
	return _badge(label, "#424242", "#eeeeee")


def _reason_badge(unit):
	reason_code = unit.get("unavailability_reason")
	reason_text = _reason_text(unit)
	colors = REASON_COLORS.get(reason_code)
	if colors:
		return _badge(reason_text, colors[0], colors[1])
	if not reason_text or reason_text == "—":
		return _badge(reason_text, "#9e9e9e", "#f5f5f5", muted=True)
	return _badge(reason_text, "#5d4037", "#efebe9")


def _is_available(status):
	return status and status.startswith("Available")


def _is_unavailable(status):
	return status and status.startswith("Not Available")


def _reason_text(unit):
	if unit.get("reason__ar_"):
		return unit.reason__ar_
	if unit.get("unavailability_reason"):
		return frappe.db.get_value(
			"Unit Unavailability Reason", unit.unavailability_reason, "reason__ar_"
		)
	return "—"


def _unit_code(unit):
	return unit.title__ar_ or unit.title__en_ or unit.name


def _unit_label(unit):
	return _unit_code(unit)


def _render_template(text, context):
	if not text:
		return ""
	result = text
	for key, value in context.items():
		result = result.replace("{" + key + "}", str(value or ""))
	return result.replace("\n", "<br>")


def _build_project_tables_html(grouped, projects):
	sections = []
	for project_id, project_units in grouped.items():
		project = projects.get(project_id, {})
		project_name = escape_html(
			project.get("project_name__ar_") or project_units[0].project_name__ar_
		)
		project_status = escape_html(
			PROJECT_STATUS_AR.get(project.get("status"), project.get("status", "")) or "—"
		)

		unit_rows = ""
		for unit in project_units:
			unit_rows += f"""
			<tr>
				<td style="padding:8px;border:1px solid #ddd;">{escape_html(_unit_code(unit))}</td>
				<td style="padding:8px;border:1px solid #ddd;">{_type_badge(unit.type)}</td>
				<td style="padding:8px;border:1px solid #ddd;">{_status_badge(unit.status)}</td>
				<td style="padding:8px;border:1px solid #ddd;">{_reason_badge(unit)}</td>
			</tr>"""

		sections.append(f"""
		<h3 style="color:#a97c41;margin-top:24px;">{project_name}</h3>
		<p style="margin:4px 0 12px;color:#555;">حالة المشروع: <strong>{project_status}</strong></p>
		{(
			f'<p style="margin:0 0 12px;font-size:13px;">'
			f'<a href="{escape_html(project.get("website_link"))}" style="color:#a97c41;">'
			f'عرض المشروع على الموقع</a></p>'
		) if project.get("website_link") else ""}
		<table style="width:100%;border-collapse:collapse;font-size:14px;direction:rtl;text-align:right;">
			<thead>
				<tr style="background:#f5f5f5;">
					<th style="padding:8px;border:1px solid #ddd;">الوحدة</th>
					<th style="padding:8px;border:1px solid #ddd;">النوع</th>
					<th style="padding:8px;border:1px solid #ddd;">الحالة</th>
					<th style="padding:8px;border:1px solid #ddd;">السبب</th>
				</tr>
			</thead>
			<tbody>{unit_rows}</tbody>
		</table>
		""")
	return "".join(sections)


def build_unit_status_email_html():
	"""Return Arabic HTML email body from Settings template + live unit data."""
	settings = frappe.get_single("Settings")
	units = _get_active_units()
	projects = _get_projects_map()

	grouped = {}
	for unit in units:
		grouped.setdefault(unit.project, []).append(unit)

	context = _email_context(settings, units, grouped, projects)

	title = _render_template(
		settings.get("unit_status_email_title__ar_") or DEFAULT_TITLE, context
	)
	intro_template = settings.get("unit_status_email_intro__ar_") or DEFAULT_INTRO
	intro = _render_template(intro_template, context)
	footer = _render_template(
		settings.get("unit_status_email_footer__ar_") or DEFAULT_FOOTER, context
	)
	summary_title = escape_html(
		settings.get("unit_status_email_summary_title__ar_") or DEFAULT_SUMMARY_TITLE
	)

	tables_html = (
		context["dynamic_tables"]
		if "{dynamic_tables}" not in intro_template
		else ""
	)
	summary_block = ""
	if settings.get("unit_status_email_include_summary", 1):
		if "{dynamic_summary}" in intro_template:
			pass
		else:
			summary_block = f"""
		<h3 style="margin-top:28px;color:#333;">{summary_title}</h3>
		{context["dynamic_summary"]}
		"""

	return f"""
	<div style="font-family:'Segoe UI',Tahoma,Arial,sans-serif;max-width:760px;margin:0 auto;direction:rtl;text-align:right;">
		<h2 style="color:#333;">{title}</h2>
		<p style="color:#666;">{context['website_name']} — {context['date']}</p>
		<div style="color:#333;line-height:1.8;">{intro}</div>
		{tables_html}
		{summary_block}
		<p style="margin-top:24px;color:#888;font-size:13px;line-height:1.7;">{footer}</p>
	</div>
	"""


def build_unit_status_email_subject():
	settings = frappe.get_single("Settings")
	units = _get_active_units()
	grouped = {}
	for unit in units:
		grouped.setdefault(unit.project, []).append(unit)
	projects = _get_projects_map()
	context = _email_context(settings, units, grouped, projects)
	template = settings.get("unit_status_email_subject__ar_") or DEFAULT_SUBJECT
	return _render_template(template, context).replace("<br>", "")


@frappe.whitelist()
def preview_unit_status_email():
	"""Return email subject, HTML body, and recipient options for preview."""
	frappe.only_for(("System Manager", "Website Manager"))
	recipient_users = _get_recipient_users()
	recipients = [row["email"] for row in recipient_users]
	return {
		"subject": build_unit_status_email_subject(),
		"message": build_unit_status_email_html(),
		"recipients": recipients,
		"recipient_count": len(recipients),
		"recipient_options": [
			{
				"label": f"{row['full_name']} ({row['email']})",
				"value": row["email"],
			}
			for row in recipient_users
		],
	}


@frappe.whitelist()
def send_unit_status_email(recipients=None):
	"""Send Arabic unit status email to selected enabled users."""
	frappe.only_for(("System Manager", "Website Manager"))

	subject = build_unit_status_email_subject()
	message = build_unit_status_email_html()
	recipient_list = _parse_selected_recipients(recipients)

	if not recipient_list:
		frappe.throw("يرجى اختيار مستلم واحد على الأقل ببريد إلكتروني صالح.")

	sent = 0
	for email in recipient_list:
		try:
			frappe.sendmail(
				recipients=[email],
				subject=subject,
				message=message,
				delayed=False,
			)
			sent += 1
		except Exception:
			frappe.log_error(title=f"Unit status email failed for {email}")

	return {
		"sent": sent,
		"total": len(recipient_list),
		"subject": subject,
	}


def _get_recipient_users():
	users = frappe.get_all(
		"User",
		filters={"enabled": 1},
		fields=["name", "email", "full_name"],
		order_by="full_name asc",
	)
	rows = []
	for user in users:
		email = (user.email or "").strip()
		if email and validate_email_address(email, throw=False):
			rows.append(
				{
					"user": user.name,
					"email": email,
					"full_name": user.full_name or user.name,
				}
			)
	return rows


def _get_recipient_emails():
	return [row["email"] for row in _get_recipient_users()]


def _parse_selected_recipients(recipients):
	allowed = set(_get_recipient_emails())
	if not recipients:
		return sorted(allowed)

	if isinstance(recipients, str):
		recipients = json.loads(recipients)

	selected = []
	for email in recipients:
		email = (email or "").strip()
		if email in allowed:
			selected.append(email)
	return sorted(set(selected))
