/**
 * apps/kenexai/kenexai/public/js/desk.js
 * 
 * Custom Desk UI restrictions for candidates (Job Applicant role).
 */

$(document).on('app_ready', function() {
    if (frappe.user.has_role('Job Applicant') && !frappe.user.has_role('System Manager')) {
        
        // 1. Inject CSS for immediate hiding
        const style = document.createElement('style');
        style.innerHTML = `
            /* Hide Edit Sidebar */
            .sidebar-item-container[data-sidebar-item="Edit Sidebar"],
            .sidebar-item-container:has(.sidebar-item-label:contains("Edit Sidebar")),
            
            /* Hide unauthorized Workspaces */
            .sidebar-item-container[data-sidebar-item="Desktop"],
            .sidebar-item-container[data-sidebar-item="Website"],
            .sidebar-item-container[data-sidebar-item="Users"],
            .sidebar-item-container[data-sidebar-item="Build"],
            
            /* Hide admin-related sidebar sections */
            .sidebar-section-label:contains("Administration"),
            .sidebar-admin-item {
                display: none !important;
            }
        `;
        document.head.appendChild(style);

        // 2. Observer to catch dynamically added sidebar items
        const hideUnwanted = () => {
            $('.sidebar-item-container').each(function() {
                const label = $(this).find('.sidebar-item-label').text().trim();
                const allowedWorkspaces = ["Applications"];
                
                if (label && !allowedWorkspaces.includes(label)) {
                    // Check if it's an action item like Reload/Logout (usually at the bottom)
                    const isAction = $(this).find('.sidebar-item-icon').length > 0;
                    if (!isAction || ["Edit Sidebar", "Desktop", "Website"].includes(label)) {
                         $(this).hide();
                    }
                }
            });
            
            // Strictly hide the "Edit Sidebar" button which often has a specific class
            $('.edit-sidebar-link, .sidebar-item-container:contains("Edit Sidebar")').hide();
        };

        // Run immediately and observe DOM changes
        hideUnwanted();
        
        const observer = new MutationObserver(hideUnwanted);
        observer.observe(document.body, { childList: true, subtree: true });
    }
});
