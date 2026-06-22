// Copyright (c) 2026, Osama Othman and contributors

frappe.ui.form.on("Real Estate Project", {
	refresh(frm) {
		if (!frm.is_new() && frm.doc.website_link) {
			frm.add_custom_button(__("Open Website"), () => {
				window.open(frm.doc.website_link, "_blank");
			});
		}
	},
	erpnext_project(frm) {
		if (!frm.doc.erpnext_project || frm.doc.project_code) {
			return;
		}
		frappe.call({
			method: "appartement.appartement.unit_naming.erpnext_project_to_code",
			args: { erpnext_project: frm.doc.erpnext_project },
			callback(r) {
				if (r.message) {
					frm.set_value("project_code", r.message);
				}
			},
		});
	},
});
