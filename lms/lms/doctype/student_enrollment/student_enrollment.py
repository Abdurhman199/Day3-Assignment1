# Copyright (c) 2026, Abdurhman Alkhaldi and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import today, getdate


class StudentEnrollment(Document):
    # begin: auto-generated types
    # This code is auto-generated. Do not modify anything in this block.

    from typing import TYPE_CHECKING

    if TYPE_CHECKING:
        from frappe.types import DF

        course: DF.Link | None
        enrollment_date: DF.Date | None
        student: DF.Link | None
        invitation_code: DF.Link | None

    # end: auto-generated types

    _DOCTYPE_NAME = "Student Enrollment"

    def before_insert(self):
        self.enrollment_date = today()

    def validate(self):
        self.validate_course_capacity()
        self.validate_self_enrollment()
        self.validate_invitation_code()

    def validate_course_capacity(self):
        maximum_students = frappe.db.get_value(
            "Course",
            self.course,
            "maximum_students"
        )

        if not maximum_students:
            return

        enrollment_count = frappe.db.count(
            "Student Enrollment",
            {
                "course": self.course
            }
        )

        if enrollment_count >= maximum_students:
            frappe.throw(
                _("This course has reached its maximum enrollment limit.")
            )

    def validate_self_enrollment(self):
        allow_self_enrollment = frappe.db.get_single_value(
            "LMS Settings",
            "allow_self_enrollment"
        )

        if allow_self_enrollment:
            return

        if frappe.session.user == self.student:
            frappe.throw(
                _(
                    "Self enrollment is currently disabled. "
                    "Please contact an administrator."
                )
            )

    def validate_invitation_code(self):
        if not self.invitation_code:
            return

        invitation = frappe.get_doc(
            "Invitation Code",
            self.invitation_code
        )

        if invitation.course != self.course:
            frappe.throw(
                _("The selected Invitation Code does not belong to the selected Course.")
            )

        if invitation.status != "Available":
            frappe.throw(
                _("The selected Invitation Code is not available.")
            )

        if (
            invitation.valid_until
            and getdate(invitation.valid_until) < getdate()
        ):
            frappe.throw(
                _("The selected Invitation Code has expired.")
            )
