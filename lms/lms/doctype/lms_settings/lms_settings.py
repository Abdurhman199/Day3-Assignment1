# Copyright (c) 2026, Abdurhman Alkhaldi and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class LMSSettings(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		allow_self_enrollment: DF.Check
		default_course_duration: DF.Int
	# end: auto-generated types

	_DOCTYPE_NAME = "LMS Settings"
