import frappe
import random
from frappe import _

def get_job_applicant_permission_query(user):
    if not user: user = frappe.session.user
    
    # If System Manager or HR User, don't restrict
    roles = frappe.get_roles(user)
    if any(role in roles for role in ["System Manager", "HR Manager", "HR User"]):
        return ""
        
    # Start with condition: user can see their own application
    conditions = [f"`tabJob Applicant`.email_id = {frappe.db.escape(user)}"]
    
    # If user is an Employee, let them see applicants they referred
    if "Employee" in roles:
        referring_employees = frappe.get_all("Employee", filters={"user_id": user}, pluck="name")
        if referring_employees:
            emp_list = ", ".join([frappe.db.escape(e) for e in referring_employees])
            conditions.append(f"`tabJob Applicant`.source_name IN ({emp_list})")
            
    return f"({' OR '.join(conditions)})"

def get_interview_permission_query(user):
    if not user: user = frappe.session.user
    
    # If System Manager or HR User, don't restrict
    roles = frappe.get_roles(user)
    if any(role in roles for role in ["System Manager", "HR Manager", "HR User"]):
        return ""
        
    # Get all job applicant names for this user's email
    applicants = frappe.get_all("Job Applicant", filters={"email_id": user}, pluck="name")
    
    if not applicants:
        return "1=0" # Deny access if no application found
        
    applicants_str = ", ".join([frappe.db.escape(a) for a in applicants])
    return f"(`tabInterview`.job_applicant IN ({applicants_str}))"

@frappe.whitelist(allow_guest=True)
def create_applicant_user(email):
    if not email:
        frappe.throw(_("Email is required"))
    
    # Check if applicant exists
    applicant = frappe.db.get_value("Job Applicant", {"email_id": email}, ["name", "applicant_name"], as_dict=True)
    if not applicant:
        frappe.throw(_("No application found for this email address."))

    # Create User if not exists
    if not frappe.db.exists("User", email):
        user = frappe.get_doc({
            "doctype": "User",
            "email": email,
            "first_name": applicant.applicant_name,
            "enabled": 1,
            "user_type": "System User",
            "send_welcome_email": 0
        })
        user.insert(ignore_permissions=True)
    else:
        user = frappe.get_doc("User", email)
    
    # Add Job Applicant role
    user.add_roles("Job Applicant")
    
    # Generate OTP
    otp = "".join([str(random.randint(0, 9)) for _ in range(6)])
    frappe.cache().set_value(f"otp:{email}", otp, expires_in_sec=600)
    
    # Send Email
    frappe.sendmail(
        recipients=email,
        subject=_("Your Kenexai Dashboard Login Code"),
        content=f"""
            <div style="font-family: sans-serif; padding: 20px; border: 1px solid #eee; border-radius: 10px; max-width: 500px; margin: auto;">
                <h2 style="color: #1b46f4;">Kenexai</h2>
                <p>Hello {applicant.applicant_name},</p>
                <p>Use the code below to login to your dashboard and track your applications:</p>
                <div style="font-size: 32px; font-weight: bold; letter-spacing: 5px; text-align: center; padding: 20px; background: #f4f7ff; color: #1b46f4; border-radius: 8px;">
                    {otp}
                </div>
                <p style="color: #666; font-size: 13px; text-align: center; margin-top: 20px;">
                    This code will expire in 10 minutes.
                </p>
            </div>
        """
    )
    
    return True

@frappe.whitelist(allow_guest=True)
def verify_otp_and_login(email, otp):
    cached_otp = frappe.cache().get_value(f"otp:{email}")
    
    if not cached_otp or str(cached_otp) != str(otp):
        frappe.throw(_("Invalid or expired OTP code."), frappe.AuthenticationError)
    
    # Clear OTP
    frappe.cache().delete_value(f"otp:{email}")
    
    # Login
    frappe.local.login_manager.login_as(email)
    
    return {
        "success": True,
    }
