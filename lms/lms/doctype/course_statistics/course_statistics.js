frappe.ui.form.on('Course Statistics', {
    refresh(frm) {
        frm.disable_save();

        if (frm.doc.course) {
            frm.trigger("load_stats");
        }
    },

    course(frm) {
        frm.trigger("load_stats");
    },

    load_stats(frm) {
        frappe.call({
            method: "your_app.api.get_course_stats",
            args: {
                course: frm.doc.course
            },
            callback(r) {
                let d = r.message;

                frm.set_value("maximum_students", d.max_students);
                frm.set_value("enrolled_students", d.current_enrolled);
                frm.set_value("remaining_seats", d.remaining);
                frm.set_value("number_of_lessons", d.lessons);
                frm.set_value("duration", d.duration);
            }
        });
    }
});
