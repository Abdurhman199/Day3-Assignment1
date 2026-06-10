# Copyright (c) 2026, Abdurhman Alkhaldi and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class CourseCategory(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		category_name: DF.Data | None
	# end: auto-generated types

	_DOCTYPE_NAME = "Course Category"
