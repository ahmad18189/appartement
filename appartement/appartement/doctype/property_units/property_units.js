// Copyright (c) 2026, Osama Othman and contributors

frappe.ui.form.on("Property Units", {
	onload(frm) {
		if (frm.is_new()) {
			frm.trigger("suggest_unit_number");
		}
	},
	project(frm) {
		frm.trigger("suggest_unit_number");
		frm.trigger("update_pfn_preview");
	},
	floor(frm) {
		if (frm.doc.floor === undefined || frm.doc.floor === null) {
			frm.set_value("floor", 0);
		}
		frm.trigger("suggest_unit_number");
		frm.trigger("update_pfn_preview");
	},
	unit_number(frm) {
		frm.trigger("update_pfn_preview");
	},
	suggest_unit_number(frm) {
		if (!frm.doc.project || frm.doc.unit_number) {
			return;
		}
		frappe.call({
			method: "appartement.appartement.unit_naming.suggest_unit_number",
			args: {
				project: frm.doc.project,
				floor: frm.doc.floor || 0,
			},
			callback(r) {
				if (r.message?.unit_number) {
					frm.set_value("unit_number", r.message.unit_number);
				}
			},
		});
	},
	update_pfn_preview(frm) {
		if (!frm.doc.project || frm.doc.unit_number === undefined) {
			return;
		}
		frappe.call({
			method: "appartement.appartement.unit_naming.preview_unit_code",
			args: {
				project: frm.doc.project,
				floor: frm.doc.floor || 0,
				unit_number: frm.doc.unit_number,
			},
			callback(r) {
				if (!r.message?.code) {
					return;
				}
				frm.set_value("pfn_preview", r.message.code);
			},
		});
	},
});
