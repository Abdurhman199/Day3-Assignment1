import frappe


@frappe.whitelist()
def enroll_student(student: str, course: str):

    # 1. Check if course exists FIRST
    if not frappe.db.exists("Course", course):
        frappe.throw("Course does not exist or is not saved yet")

    # 2. Load course document
    course_doc = frappe.get_doc("Course", course)

    # 3. Count enrolled students
    enrolled_count = frappe.db.count("Student Enrollment", {
        "course": course
    })

    # 4. Check capacity
    if enrolled_count >= course_doc.maximum_students:
        frappe.throw("Course is full")

    # 5. Create enrollment
    enrollment = frappe.get_doc({
        "doctype": "Student Enrollment",
        "student": student,
        "course": course
    })

    enrollment.insert()
    return enrollment.name


@frappe.whitelist()
def get_course_stats(course: str):

    # 1. Get course
    course_doc = frappe.get_doc("Course", course)

    # 2. Count enrollments
    enrolled = frappe.db.count("Student Enrollment", {
        "course": course
    })

    # 3. Remaining seats
    remaining = course_doc.maximum_students - enrolled

    return {
        "max_students": course_doc.maximum_students,
        "current_enrolled": enrolled,
        "remaining": remaining,
        "lessons": course_doc.number_of_lessons,
        "duration": course_doc.duration
    }
