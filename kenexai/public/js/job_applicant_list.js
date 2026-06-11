frappe.listview_settings['Job Applicant'] = {
	refresh: function (listview) {
		// Hide "Add Job Applicant" button for Employees who are not HR or System Managers
		if (frappe.user_roles.includes("Employee") &&
			!frappe.user_roles.includes("HR User") &&
			!frappe.user_roles.includes("HR Manager") &&
			!frappe.user_roles.includes("System Manager")) {

			// Use standard Frappe page methods to hide the button
			if (listview.page) {
				listview.page.btn_primary.hide();
			}
		}
	}
};