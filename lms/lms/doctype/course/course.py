import frappe
from frappe import _
from frappe.model.document import Document


class Course(Document):

    # begin: auto-generated types
    from typing import TYPE_CHECKING

    if TYPE_CHECKING:
        from frappe.types import DF
        from lms.lms.doctype.course_lesson.course_lesson import CourseLesson

        course_category: DF.Link | None
        course_title: DF.Data | None
        description: DF.SmallText | None
        lessons: DF.Table[CourseLesson]
        published_date: DF.Date | None
        status: DF.Literal["Draft", "Published", "Archived"]
    # end: auto-generated types

    _DOCTYPE_NAME = "Course"

    def validate(self):
        self.validate_maximum_students()

    def validate_maximum_students(self):
        if self.maximum_students is None or self.maximum_students <= 0:
            frappe.throw(
                _("Maximum Students must be greater than zero.")
            )
