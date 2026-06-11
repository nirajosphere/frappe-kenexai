import frappe
from frappe import _
from frappe.utils import get_url_to_form

# ──────────────────────────────────────────────
# HTML WRAPPER (wraps any body content in a
# polished, branded email shell)
# ──────────────────────────────────────────────
def _wrap_html(body_html: str, company: str, accent: str = "#4F46E5") -> str:
    """Wrap body_html inside a full, styled email template."""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Email from {company}</title>
</head>
<body style="margin:0;padding:0;background-color:#F3F4F6;font-family:'Segoe UI',Arial,sans-serif;">
  <table width="100%" cellpadding="0" cellspacing="0" style="background-color:#F3F4F6;padding:40px 0;">
    <tr>
      <td align="center">
        <table width="600" cellpadding="0" cellspacing="0" style="max-width:600px;width:100%;">
          <!-- Header Banner -->
          <tr>
            <td style="background:linear-gradient(135deg,{accent} 0%,#7C3AED 100%); border-radius:12px 12px 0 0;padding:36px 40px;text-align:center;">
              <h1 style="margin:0;color:#ffffff;font-size:22px;font-weight:700; letter-spacing:0.5px;">{company}</h1>
              <p style="margin:6px 0 0;color:rgba(255,255,255,0.8);font-size:13px;">
                Talent Acquisition Team
              </p>
            </td>
          </tr>
          <!-- Body Card -->
          <tr>
            <td style="background:#ffffff;padding:40px 40px 32px; border-left:1px solid #E5E7EB;border-right:1px solid #E5E7EB;">
              {body_html}
            </td>
          </tr>
          <!-- Footer -->
          <tr>
            <td style="background:#F9FAFB;border:1px solid #E5E7EB; border-top:none;border-radius:0 0 12px 12px; padding:20px 40px;text-align:center;">
              <p style="margin:0;color:#9CA3AF;font-size:12px;line-height:1.6;">
                This is an automated notification from <strong>{company}</strong>.<br/>
                Please do not reply directly to this email.
              </p>
            </td>
          </tr>
        </table>
      </td>
    </tr>
  </table>
</body>
</html>"""


# ──────────────────────────────────────────────
# SHARED STYLE HELPERS
# ──────────────────────────────────────────────
_GREETING = (
    "<p style='margin:0 0 20px;color:#111827;font-size:16px;font-weight:600;'>"
    "Dear {candidate_name},</p>"
)
_DIVIDER = "<hr style='border:none;border-top:1px solid #E5E7EB;margin:24px 0;'/>"
_SIGNATURE = """
<p style='margin:24px 0 0;color:#374151;font-size:14px;line-height:1.7;'>
  Warm regards,<br/>
  <strong style='color:#111827;'>Team Kenexai</strong>
</p>
"""


def _p(text: str) -> str:
    return (
        f"<p style='margin:0 0 16px;color:#374151;font-size:15px;"
        f"line-height:1.7;'>{text}</p>"
    )


def _badge(label: str, color: str = "#4F46E5") -> str:
    return (
        f"<span style='display:inline-block;background:{color};"
        f"color:#fff;font-size:12px;font-weight:700;letter-spacing:0.5px;"
        f"padding:4px 14px;border-radius:20px;'>{label}</span>"
    )


def _callout(text: str, color: str = "#EEF2FF", border: str = "#4F46E5") -> str:
    return (
        f"<div style='background:{color};border-left:4px solid {border};"
        f"border-radius:6px;padding:16px 20px;margin:20px 0;'>"
        f"<p style='margin:0;color:#374151;font-size:14px;line-height:1.6;'>{text}</p>"
        f"</div>"
    )


# ──────────────────────────────────────────────
# STATUS → SUBJECT & BODY TEMPLATES
# ──────────────────────────────────────────────
def _body_in_progress(ctx):
    return (
        _GREETING.format(**ctx)
        + _badge("Application In Progress", "#2563EB")
        + "<br/><br/>"
        + _p(f"Thank you for applying to <strong>{ctx['company']}</strong> for the "
             f"<strong>{ctx['job_title']}</strong> position.")
        + _p("We would like to inform you that your application is currently under review "
             "by our hiring team. We appreciate your patience and will keep you updated "
             "on the next steps.")
        + _callout("Thank you for your continued interest in Kenexai.",
                   "#EFF6FF", "#2563EB")
        + _DIVIDER
        + _SIGNATURE
    )


def _body_email_sent(ctx):
    return (
        _GREETING.format(**ctx)
        + _badge("Email Sent", "#0891B2")
        + "<br/><br/>"
        + _p(f"We have sent you an email regarding your application for "
             f"<strong>{ctx['job_title']}</strong> at <strong>{ctx['company']}</strong>.")
        + _p("Please check your inbox carefully — and don't forget to look in your "
             "<strong>spam or junk folder</strong> if you don't see it in your primary inbox.")
        + _callout("📬 Can't find the email? Contact your recruiter or reach out to our "
                   "HR team for assistance.", "#ECFEFF", "#0891B2")
        + _DIVIDER
        + _SIGNATURE
    )


def _body_technical_interview(ctx):
    return (
        _GREETING.format(**ctx)
        + _badge("🎉 Technical Interview", "#059669")
        + "<br/><br/>"
        + _p(f"Congratulations! We are pleased to invite you for a "
             f"<strong>Technical Interview</strong> for the role of "
             f"<strong>{ctx['job_title']}</strong> at <strong>{ctx['company']}</strong>.")
        + _p("This is a great opportunity to showcase your skills and experience. "
             "Our team will reach out shortly with the date, time, and format of the interview.")
        + _callout("📅 <strong>Preparation Tip:</strong> Review the job description, brush up on "
                   "core technical concepts, and prepare a few examples of past projects. "
                   "You've got this!", "#F0FDF4", "#059669")
        + _DIVIDER
        + _SIGNATURE
    )


def _body_managerial_interview(ctx):
    return (
        _GREETING.format(**ctx)
        + _badge("🏆 Managerial Interview", "#7C3AED")
        + "<br/><br/>"
        + _p(f"We are happy to inform you that you have been shortlisted for a "
             f"<strong>Managerial Interview</strong> for the position of "
             f"<strong>{ctx['job_title']}</strong> at <strong>{ctx['company']}</strong>.")
        + _p("This is an exciting milestone in your application journey! "
             "Our HR team will share the interview schedule with you very shortly.")
        + _callout("💡 <strong>Preparation Tip:</strong> Be ready to discuss your leadership "
                   "philosophy, cross-functional collaboration, and strategic thinking. "
                   "We look forward to speaking with you!", "#F5F3FF", "#7C3AED")
        + _DIVIDER
        + _SIGNATURE
    )


def _body_hired(ctx):
    return (
        _GREETING.format(**ctx)
        + _badge("🎊 Selected — Welcome Aboard!", "#D97706")
        + "<br/><br/>"
        + _p(f"We are pleased to inform you that you have been selected for the role of "
             f"<strong>{ctx['job_title']}</strong> at <strong>{ctx['company']}</strong>.")
        + _p("Your performance throughout the hiring process has been impressive, and we are "
             "excited about the opportunity to have you join our team.")
        + _callout("📋 Our team will connect with you shortly regarding the next steps.",
                   "#FFFBEB", "#D97706")
        + _DIVIDER
        + "<p style='margin:0 0 8px;font-size:20px;text-align:center;'>🎉</p>"
        + "<p style='margin:0 0 24px;text-align:center;color:#374151;font-size:15px;'>"
        + "<strong>Congratulations and welcome to Kenexai!</strong></p>"
        + _SIGNATURE
    )


def _body_joined(ctx):
    return (
        _GREETING.format(**ctx)
        + _badge("👋 Welcome to the Team!", "#059669")
        + "<br/><br/>"
        + _p(f"We are absolutely delighted to have you join us as "
             f"<strong>{ctx['job_title']}</strong> at <strong>{ctx['company']}</strong>.")
        + _p("Your journey with us starts today, and we are excited about everything you "
             "will bring to the team. Please connect with your HR point of contact "
             "for your onboarding schedule and first-day details.")
        + _callout("🗓️ <strong>Day One Reminder:</strong> Please carry a valid photo ID and "
                   "any documents requested by HR. Your manager and team are looking forward "
                   "to meeting you!", "#F0FDF4", "#059669")
        + _DIVIDER
        + _SIGNATURE
    )


STATUS_TEMPLATES = {
    "In Progress":          {"subject": "Update on Your Application – Kenexai",
                             "body_fn": _body_in_progress},
    "Email Sent":           {"subject": "We've Reached Out – {job_title}",
                             "body_fn": _body_email_sent},
    "Technical Interview":  {"subject": "Technical Interview Invitation – {job_title} at {company}",
                             "body_fn": _body_technical_interview},
    "Managerial Interview": {"subject": "Managerial Interview Invitation – {job_title} at {company}",
                             "body_fn": _body_managerial_interview},
    "Hired":                {"subject": "Application Update – Kenexai",
                             "body_fn": _body_hired},
    "Joined":               {"subject": "Welcome to {company} – {job_title}",
                             "body_fn": _body_joined},
}


# ──────────────────────────────────────────────
# REJECTION REASON TEMPLATES
# ──────────────────────────────────────────────
def _rejection_shell(ctx, specific_paragraph: str) -> str:
    return (
        _GREETING.format(**ctx)
        + _badge("Application Status Update", "#DC2626")
        + "<br/><br/>"
        + specific_paragraph
        + _callout("🌟 We sincerely appreciate your interest in Kenexai and encourage you to "
                   "apply for future roles that match your experience and aspirations.",
                   "#FEF2F2", "#DC2626")
        + _DIVIDER
        + _SIGNATURE
    )


def _body_screen_reject(ctx):
    return _rejection_shell(
        ctx,
        _p(f"Thank you for your interest in opportunities at <strong>{ctx['company']}</strong> "
           f"and for taking the time to submit your application for the "
           f"<strong>{ctx['job_title']}</strong> position.")
        + _p("After a careful review of your profile, we regret to inform you that we will not "
             "be moving forward at this stage, as your application does not fully align with "
             "our current screening requirements.")
        + _p("We wish you all the very best in your career journey.")
    )


def _body_high_salary(ctx):
    return _rejection_shell(
        ctx,
        _p(f"Thank you for your interest in <strong>{ctx['company']}</strong> and for your time "
           f"throughout the hiring process for the <strong>{ctx['job_title']}</strong> position.")
        + _p("After careful consideration, we regret to inform you that we are unable to proceed "
             "further, as your salary expectations are currently beyond the budget allocated "
             "for this role.")
        + _p("We genuinely appreciate your interest in Kenexai and hope to connect again in the "
             "future under more aligned circumstances. Wishing you success in your career ahead.")
    )


def _body_expertise_not_aligned(ctx):
    return _rejection_shell(
        ctx,
        _p(f"Thank you for your interest in <strong>{ctx['company']}</strong> and for engaging "
           f"with us during the hiring process for the <strong>{ctx['job_title']}</strong> position.")
        + _p("After a careful review, we found that your area of expertise does not fully match "
             "the current requirements of this role. However, we sincerely value your experience "
             "and the strengths reflected in your profile.")
        + _p("We encourage you to stay connected and apply for future opportunities at Kenexai "
             "that better match your skill set. Wishing you all the best ahead.")
    )


def _body_technical_reject(ctx):
    return _rejection_shell(
        ctx,
        _p(f"Thank you for taking the time to participate in the Technical Interview for the "
           f"<strong>{ctx['job_title']}</strong> position at <strong>{ctx['company']}</strong>. "
           f"We appreciate the effort and preparation you put into the process.")
        + _p("After careful evaluation, we regret to inform you that we will not be moving "
             "forward with your application at this time.")
        + _p("It was a pleasure interacting with you, and we wish you the very best for "
             "your future endeavors.")
    )


def _body_others_reject(ctx):
    return _rejection_shell(
        ctx,
        _p(f"Thank you for your interest in <strong>{ctx['company']}</strong> and for the time "
           f"and effort you have invested in the hiring process for the "
           f"<strong>{ctx['job_title']}</strong> position.")
        + _p("After careful consideration, we regret to inform you that we will not be proceeding "
             "with your application at this time.")
        + _p("We wish you all the very best in your career journey.")
    )


REJECTION_TEMPLATES = {
    # ── Screen / profile mismatch ──
    "Screen Reject":            {"subject": "Application Update – {job_title} at {company}",
                                 "body_fn": _body_screen_reject},
    # ── Salary related ──
    "High Salary":              {"subject": "Application Update – {job_title} at {company}",
                                 "body_fn": _body_high_salary},
    # ── Skills / expertise mismatch ──
    "Expertise Not Aligned":    {"subject": "Application Update – {job_title} at {company}",
                                 "body_fn": _body_expertise_not_aligned},
    # ── Technical interview rejection – all known key variants ──
    "Technical Reject":         {"subject": "Application Update – {job_title} at {company}",
                                 "body_fn": _body_technical_reject},
    "Technical I/w Reject":     {"subject": "Application Update – {job_title} at {company}",
                                 "body_fn": _body_technical_reject},
    "Technical Interview Reject": {"subject": "Application Update – {job_title} at {company}",
                                   "body_fn": _body_technical_reject},
    # ── Catchall ──
    "Others":                   {"subject": "Application Update – {job_title} at {company}",
                                 "body_fn": _body_others_reject},
}


# ──────────────────────────────────────────────
# REFERRER PORTAL SHARING
# ──────────────────────────────────────────────
def _get_referrer_user(doc) -> str | None:
    """
    Resolve the source_name Employee to their linked User (email).
    Returns the user ID (email) or None if not found.
    """
    source_name = (doc.get("source_name") or "").strip()
    if not source_name:
        return None

    try:
        # Employee.user_id stores the linked Frappe User
        user_id = frappe.db.get_value("Employee", source_name, "user_id")
        if user_id:
            return user_id

        # Fallback: try matching by employee name → company email
        company_email = frappe.db.get_value("Employee", source_name, "company_email")
        if company_email:
            return company_email

        personal_email = frappe.db.get_value("Employee", source_name, "personal_email")
        if personal_email:
            return personal_email

    except Exception:
        frappe.log_error(frappe.get_traceback(), f"[KenexaI] Could not resolve User for Employee {source_name!r}")

    return None


def _share_with_referrer(doc) -> None:
    """
    Grant the referring employee's User account read access to this
    Job Applicant document so they can see it in the portal.

    - Permission level: read=1, write=0, share=0, everyone=0
    - Idempotent: will not create a duplicate share if one already exists.
    """
    referrer_user = _get_referrer_user(doc)
    if not referrer_user:
        return

    # Check if share already exists to keep this idempotent
    existing = frappe.db.exists("DocShare", {
        "share_doctype": doc.doctype,
        "share_name": doc.name,
        "user": referrer_user,
    })

    if not existing:
        share = frappe.new_doc("DocShare")
        share.share_doctype = doc.doctype
        share.share_name     = doc.name
        share.user           = referrer_user
        share.read           = 1
        share.write          = 0
        share.share          = 0
        share.everyone       = 0
        share.insert(ignore_permissions=True)
        frappe.logger().info(
            f"[KenexaI] Shared {doc.name} with referrer {referrer_user!r}"
        )
    else:
        frappe.logger().info(
            f"[KenexaI] Share already exists for {doc.name} → {referrer_user!r}, skipping."
        )


def create_employee_referral_bg(applicant_id: str, source_name: str) -> None:
    """
    Background-job entry point called via frappe.enqueue.
    Runs AFTER the Job Applicant transaction commits, eliminating
    the "Job Applicant not found" error that occurs when creation
    is attempted inline during the web form save.
    """
    # Idempotency guard
    if frappe.db.exists("Employee Referral", {"job_applicant": applicant_id}):
        frappe.logger().info(
            f"[KenexaI] Employee Referral already exists for {applicant_id}, skipping."
        )
        return

    # Fetch applicant — guaranteed committed by the time this bg job runs
    try:
        applicant = frappe.get_doc("Job Applicant", applicant_id)
    except frappe.DoesNotExistError:
        frappe.log_error(
            f"Job Applicant {applicant_id!r} not found when creating Employee Referral.",
            "[KenexaI] Employee Referral creation failed"
        )
        return

    # Split candidate name
    full_name = (applicant.get("applicant_name") or applicant.get("candidate_name") or "").strip()
    name_parts = full_name.split(" ", 1)
    first_name = name_parts[0] if name_parts else full_name
    last_name  = name_parts[1] if len(name_parts) > 1 else ""

    # Resolve job title
    job_title = ""
    job_opening_id = applicant.get("job_title") or applicant.get("job_opening")
    if job_opening_id:
        try:
            job_title = frappe.db.get_value("Job Opening", job_opening_id, "job_title") or job_opening_id
        except Exception:
            job_title = job_opening_id

    # Company
    company = (
        applicant.get("company")
        or frappe.defaults.get_defaults().get("company")
        or ""
    )

    try:
        referral = frappe.new_doc("Employee Referral")
        referral.referrer    = source_name
        referral.first_name  = first_name
        referral.last_name   = last_name
        referral.email       = applicant.get("email_id") or applicant.get("candidate_email") or ""
        referral.designation = job_title
        referral.company     = company
        referral.status      = "In Process"
        # job_applicant intentionally omitted: HRMS validate() fetches it from DB
        # and would raise DoesNotExist if the row is not yet committed.
        # We link it after submit via db_set() to bypass validate entirely.

        # Step 1 — insert (docstatus = 0)
        referral.insert(ignore_permissions=True)
        frappe.db.commit()

        # Step 2 — submit (docstatus = 1)
        referral.reload()
        referral.submit()
        frappe.db.commit()

        # Step 3 — link Job Applicant via db_set, bypassing validate()
        frappe.db.set_value(
            "Employee Referral",
            referral.name,
            "job_applicant",
            applicant_id,
            update_modified=False,
        )
        frappe.db.commit()

        frappe.logger().info(
            f"[KenexaI] Employee Referral {referral.name!r} created and submitted "
            f"for applicant {applicant_id!r} referred by {source_name!r}"
        )

    except Exception:
        frappe.log_error(
            frappe.get_traceback(),
            f"[KenexaI] Failed to create Employee Referral for {applicant_id}"
        )



# ──────────────────────────────────────────────
# CORE SEND FUNCTION
# ──────────────────────────────────────────────
def send_status_email(doc, method=None):
    """
    Called on every save of the Job Applicant doctype.
    Checks if status changed and sends the appropriate styled email.
    """
    # Only trigger when status actually changed
    if doc.status == doc.get_db_value("status"):
        return

    candidate_email = doc.get("email_id") or doc.get("candidate_email")
    if not candidate_email:
        frappe.log_error(
            f"No email found for applicant {doc.name}. Mail not sent.",
            "KenexaI Mail Notification"
        )
        return

    context = _build_context(doc)
    template = None

    # ── Only (re-)share with the referrer if the document is NOT new ──
    # New documents are handled by on_job_applicant_creation (after_insert)
    if not doc.is_new():
        _share_with_referrer(doc)

    # ── Rejection: pick rejection-reason template ──
    if doc.status == "Rejected":
        rejection_reason = (doc.get("custom_rejection_reason") or "").strip() or "Others"

        # Log the exact value so mismatches are immediately visible
        frappe.logger().info(
            f"[KenexaI] Rejection lookup | doc.rejection_reason={doc.get('custom_rejection_reason')!r} "
            f"| normalised={rejection_reason!r} | available keys={list(REJECTION_TEMPLATES.keys())}"
        )
        template = REJECTION_TEMPLATES.get(rejection_reason, REJECTION_TEMPLATES["Others"])
        if rejection_reason not in REJECTION_TEMPLATES:
            frappe.logger().warning(
                f"[KenexaI] rejection_reason {rejection_reason!r} not found in REJECTION_TEMPLATES "
                f"– falling back to 'Others'. Update the dict key to fix this."
            )

    # ── All other statuses ──
    else:
        template = STATUS_TEMPLATES.get(doc.status)
        if not template:
            return  # Status not in our list – do nothing

    subject = template["subject"].format(**context)
    body_raw = template["body_fn"](context)
    body = _wrap_html(body_raw, context["company"])

    try:
        frappe.sendmail(
            recipients=[candidate_email],
            subject=subject,
            message=body,
            now=True,
            reference_doctype=doc.doctype,
            reference_name=doc.name,
        )
        frappe.logger().info(
            f"[KenexaI] Mail sent to {candidate_email} | Status: {doc.status}"
            + (f" | Reason: {doc.get('custom_rejection_reason')}" if doc.status == "Rejected" else "")
        )
    except Exception:
        frappe.log_error(
            frappe.get_traceback(),
            f"KenexaI Mail Error – {doc.name}"
        )


# ──────────────────────────────────────────────
# CONTEXT BUILDER
# ──────────────────────────────────────────────
def _build_context(doc):
    """
    Build the template context, always resolving link-field IDs to human-readable titles.
    """
    # ── Job Title: resolve from Job Opening if it's a link, else use stored value ──
    job_title = doc.get("job_title") or doc.get("designation") or ""
    job_opening_id = doc.get("job_title") or doc.get("job_opening")

    # If the value looks like an ID (no spaces, mixed case) try fetching the real title
    if job_opening_id and " " not in str(job_opening_id).strip():
        try:
            fetched = frappe.db.get_value("Job Opening", job_opening_id, "job_title")
            if fetched:
                job_title = fetched
        except Exception:
            pass  # Fall back to whatever we already have

    if not job_title:
        job_title = "the applied position"

    # ── Company: resolve from Company doctype if needed ──
    company = doc.get("company") or frappe.defaults.get_defaults().get("company") or "Our Company"
    if company:
        try:
            fetched_company = frappe.db.get_value("Company", company, "company_name")
            if fetched_company:
                company = fetched_company
        except Exception:
            pass

    # ── HR name: use full name of logged-in user ──
    hr_name = frappe.session.user
    try:
        full_name = frappe.db.get_value("User", frappe.session.user, "full_name")
        if full_name:
            hr_name = full_name
    except Exception:
        pass

    return {
        "candidate_name": doc.get("applicant_name") or doc.get("candidate_name") or "Candidate",
        "job_title": job_title,
        "company": company,
        "hr_name": hr_name,
        "doc_link": get_url_to_form(doc.doctype, doc.name),
        "rejection_reason": doc.get("custom_rejection_reason") or "",
    }


@frappe.whitelist()
def custom_update_job_applicant_status(status: str, job_applicant: str):
    """
    Override of hrms.hr.doctype.interview.interview.update_job_applicant_status
    to also copy custom_rejection_reason from Interview to Job Applicant.
    """
    try:
        if not job_applicant:
            frappe.throw(_("Please specify the job applicant to be updated."))

        applicant = frappe.get_doc("Job Applicant", job_applicant)
        applicant.status = status

        if status == "Rejected":
            # Search for the latest Rejected interview for this applicant
            # Normally this is triggered by clicking "Mark as Rejected" on the Interview screen
            latest_interview = frappe.db.get_value(
                "Interview",
                filters={"job_applicant": job_applicant, "status": "Rejected", "docstatus": 1},
                fieldname=["custom_rejection_reason"],
                as_dict=True,
                order_by="modified desc"
            )
            if latest_interview and latest_interview.custom_rejection_reason:
                applicant.custom_rejection_reason = latest_interview.custom_rejection_reason
                frappe.logger().info(
                    f"[KenexaI] Synced rejection reason from Interview to {job_applicant}: "
                    f"{applicant.custom_rejection_reason}"
                )

        applicant.save()
        frappe.msgprint(
            _("Updated the Job Applicant status to {0}").format(status),
            alert=True, indicator="green"
        )

    except Exception:
        frappe.log_error(frappe.get_traceback(), "Failed to update Job Applicant status from Interview")
        frappe.msgprint(_("Failed to update the Job Applicant status"), alert=True, indicator="red")


def set_source_for_web_form(doc, method=None):
    if not frappe.flags.in_web_form:
        return

    referral_name = (doc.get("source_name") or "").strip()
    if referral_name:
        doc.source = "Employee Referral"
        frappe.logger().info(f"[KenexaI] Source set to 'Employee Referral' for new applicant {doc.email_id}")
    else:
        doc.source = "Website"
        frappe.logger().info(f"[KenexaI] Source set to 'Website' for new applicant {doc.email_id}")


def on_job_applicant_creation(doc, method=None):
    """
    Called after_insert. Handles sharing and referral creation
    now that the document has a stable database ID.
    """
    if not frappe.flags.in_web_form:
        return

    # Always (re-)share with the referrer so they see the application in portal
    _share_with_referrer(doc)

    referral_name = (doc.get("source_name") or "").strip()
    if referral_name:
        frappe.enqueue(
            "kenexai.notifications.notification.create_employee_referral_bg",
            applicant_id=doc.name,
            source_name=referral_name,
            queue="short",
            now=frappe.flags.in_test,
        )
        frappe.logger().info(f"[KenexaI] Enqueued Employee Referral creation for {doc.name}")

@frappe.whitelist()
def custom_create_job_applicant(source_name, target_doc=None):
	"""
	Override of hrms.hr.doctype.employee_referral.employee_referral.create_job_applicant
	to include custom_job_opening mapping.
	"""
	emp_ref = frappe.get_doc("Employee Referral", source_name)

	# Original logic from HRMS
	status = emp_ref.status
	if emp_ref.status in ["Pending", "In process"]:
		status = "Open"

	job_applicant = frappe.new_doc("Job Applicant")
	job_applicant.source = "Employee Referral"
	job_applicant.employee_referral = emp_ref.name
	job_applicant.status = status
	
	# Mappings
	job_applicant.designation = emp_ref.for_designation
	job_applicant.applicant_name = emp_ref.full_name
	job_applicant.email_id = emp_ref.email
	job_applicant.phone_number = emp_ref.contact_no
	job_applicant.resume_attachment = emp_ref.resume
	job_applicant.resume_link = emp_ref.resume_link
	
	# Custom mapping
	job_applicant.job_title = emp_ref.custom_job_opening
	# job_applicant.custom_position = emp_ref.custom_job_opening
	
	job_applicant.insert(ignore_permissions=True)

	frappe.msgprint(
		_("Job Applicant {0} created successfully.").format(
			get_url_to_form("Job Applicant", job_applicant.name)
		),
		title=_("Success"),
		indicator="green",
	)

	emp_ref.db_set("status", "In Process")

	return job_applicant