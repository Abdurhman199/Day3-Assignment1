import frappe

def after_insert(doc, method):
    if doc.invitation_code:
        frappe.db.set_value(
            "Invitation Code",
            doc.invitation_code,
            "status",
            "Used"
        )
