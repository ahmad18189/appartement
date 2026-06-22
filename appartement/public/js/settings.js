// Copyright (c) 2026, Osama Othman and contributors

frappe.ui.form.on("Settings", {
	refresh(frm) {
		if (!frappe.user.has_role("System Manager") && !frappe.user.has_role("Website Manager")) {
			return;
		}

		frm.add_custom_button(__("معاينة تقرير الوحدات"), () => {
			preview_unit_status_email(frm, false);
		}, __("Unit Status Email"));

		frm.add_custom_button(__("إرسال تقرير الوحدات"), () => {
			preview_unit_status_email(frm, true);
		}, __("Unit Status Email"));
	},
});

function preview_unit_status_email(frm, allow_send) {
	frappe.call({
		method: "appartement.appartement.unit_status_email.preview_unit_status_email",
		freeze: true,
		freeze_message: __("جاري تجهيز المعاينة..."),
		callback(r) {
			if (!r.message) return;

			const {
				subject,
				message,
				recipients,
				recipient_options,
			} = r.message;

			const fields = [];

			if (allow_send) {
				fields.push({
					fieldtype: "MultiCheck",
					fieldname: "recipients",
					label: __("اختر المستلمين"),
					options: recipient_options || [],
					columns: 2,
				});
			}

			fields.push({
				fieldtype: "HTML",
				fieldname: "preview_html",
			});

			const d = new frappe.ui.Dialog({
				title: allow_send
					? __("إرسال بريد حالة الوحدات")
					: __("معاينة بريد حالة الوحدات"),
				size: "extra-large",
				fields,
				primary_action_label: allow_send ? __("إرسال") : __("إغلاق"),
				primary_action() {
					if (!allow_send) {
						d.hide();
						return;
					}
					const selected = d.get_value("recipients") || [];
					if (!selected.length) {
						frappe.msgprint(__("يرجى اختيار مستلم واحد على الأقل."));
						return;
					}
					frappe.confirm(
						__("هل تريد إرسال هذا البريد إلى {0} مستخدم؟", [
							selected.length,
						]),
						() => send_unit_status_email(d, selected)
					);
				},
			});

			if (allow_send) {
				d.set_value("recipients", recipients || []);
			}

			const recipient_list =
				!allow_send && recipients.length
					? `<p style="margin-bottom:12px;"><strong>${__(
							"المستلمون المتاحون"
					  )} (${recipients.length}):</strong> ${recipients.join(
							", "
					  )}</p>`
					: "";

			d.fields_dict.preview_html.$wrapper.html(`
				<div style="margin-bottom:16px;direction:rtl;text-align:right;">
					<p><strong>${__("الموضوع")}:</strong> ${frappe.utils.escape_html(
				subject
			)}</p>
					${recipient_list}
				</div>
				<div style="border:1px solid #d1d8dd;border-radius:6px;padding:16px;max-height:60vh;overflow:auto;background:#fff;">
					${message}
				</div>
			`);

			if (!allow_send) {
				d.set_secondary_action_label(__("إرسال"));
				d.set_secondary_action(() => {
					d.hide();
					preview_unit_status_email(frm, true);
				});
			}

			d.show();
		},
	});
}

function send_unit_status_email(dialog, recipients) {
	frappe.call({
		method: "appartement.appartement.unit_status_email.send_unit_status_email",
		args: { recipients },
		freeze: true,
		freeze_message: __("جاري الإرسال..."),
		callback(r) {
			if (!r.message) return;
			dialog.hide();
			frappe.show_alert({
				message: __("تم الإرسال إلى {0} من {1} مستخدم", [
					r.message.sent,
					r.message.total,
				]),
				indicator: "green",
			});
		},
	});
}
