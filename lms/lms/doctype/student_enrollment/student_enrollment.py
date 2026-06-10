# Copyright (c) 2026, Abdurhman Alkhaldi and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import today


class StudentEnrollment(Document):
    # begin: auto-generated types
    # This code is auto-generated. Do not modify anything in this block.

    from typing import TYPE_CHECKING

    if TYPE_CHECKING:
        from frappe.types import DF

        course: DF.Link | None
        enrollment_date: DF.Date | None
        student: DF.Link | None
    # end: auto-generated types

    _DOCTYPE_NAME = "Student Enrollment"

    def before_insert(self):
        self.enrollment_date = today()

    def validate(self):
        self.validate_course_capacity()
        self.validate_self_enrollment()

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
