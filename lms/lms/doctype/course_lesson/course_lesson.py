# Copyright (c) 2026, Abdurhman Alkhaldi and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class CourseLesson(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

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
