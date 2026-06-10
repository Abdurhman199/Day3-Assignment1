from frappe.model.document import Document
import frappe


class CourseLesson(Document):
    # begin: auto-generated types
    from typing import TYPE_CHECKING

    if TYPE_CHECKING:
        from frappe.types import DF

        duration: DF.Int
        lesson_title: DF.Data | None
        parent: DF.Data
        parentfield: DF.Data
        parenttype: DF.Data
        sequence: DF.Int
    # end: auto-generated types

    _DOCTYPE_NAME = "Course Lesson"

    def validate(self):
        if not self.duration:
            self.duration = frappe.db.get_single_value(
                "LMS Settings",
                "default_course_duration"
            )
