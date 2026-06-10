# Copyright (c) 2026, Abdurhman Alkhaldi and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Course(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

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
