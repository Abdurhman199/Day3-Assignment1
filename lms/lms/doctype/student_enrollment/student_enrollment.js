frappe.ui.form.on('Student Enrollment', {

    course(frm) {
        if (!frm.doc.course) return;

        frappe.call({
        method: "lms.api.get_course_stats",
            args: {
                course: frm.doc.course
            },
            callback(r) {
                let data = r.message;

                frm.set_value("maximum_students", data.max_students);
                frm.set_value("current_enrolled", data.current_enrolled);
                frm.set_value("remaining_seats", data.remaining);
            }
        });
    },

    validate(frm) {
        if (frm.doc.remaining_seats <= 0) {
            frappe.msgprint({
                title: "Validation Error",
                message: "This course is full",
                indicator: "red"
            });

            frappe.validated = false;
        }
    }

});
