frappe.ui.form.on('Job Applicant', {
	refresh: function (frm) {
		if (frappe.user_roles.includes("Employee") &&
			!frappe.user_roles.includes("HR User") &&
			!frappe.user_roles.includes("HR Manager") &&
			!frappe.user_roles.includes("System Manager")) {

			setTimeout(() => {
				// Hide the Create dropdown button
				frm.page.wrapper.find('[data-label="Create"]').hide();

				// Fallback: hide by button text content
				frm.page.wrapper.find('.btn-primary').filter(function () {
					return $(this).text().trim().includes('Create');
				}).hide();
			}, 100);
		}

		// Override HRMS Shortlist button: set status to Technical Interview instead of Shortlisted
		if (!frm.doc.__islocal && frm.doc.status === "Open") {
			const shortlist_btn = frm.custom_buttons[__("Shortlist")];
			if (shortlist_btn) {
				shortlist_btn.off("click").on("click", function () {
					frm.set_value("status", "Technical Interview");
					frm.save();
					frm.refresh();
				});
			}
		}
	}
});