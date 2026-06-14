frappe.ui.form.on('Course', {
    refresh(frm) {
        frm.add_custom_button(__('Enroll Student'), function () {
            open_enrollment_dialog(frm);
        });
    }
});

function open_enrollment_dialog(frm) {
    let dialog = new frappe.ui.Dialog({
        title: 'Enroll Student',
        fields: [
            {
                fieldname: 'student',
                fieldtype: 'Link',
                label: 'Student',
                options: 'User', // Using User as Student
                reqd: 1
            }
        ],
        primary_action_label: 'Enroll',
        primary_action(values) {

            frappe.call({
                method: "lms.api.enroll_student",
                args: {
                    student: values.student,
                    course: frm.doc.name
                },

                callback(r) {
                    console.log("Server Response:", r);

                    if (r.exc) {
                        frappe.msgprint({
                            title: __('Server Error'),
                            message: r.exc,
                            indicator: 'red'
                        });
                        return;
                    }

                    frappe.msgprint({
                        title: __('Success'),
                        message: __('Student enrolled successfully'),
                        indicator: 'green'
                    });

                    dialog.hide();
                    frm.reload_doc();
                },

                error(err) {
                    console.error("Enroll Error:", err);

                    frappe.msgprint({
                        title: __('Error'),
                        message: __('Could not enroll student. Check browser console and server logs.'),
                        indicator: 'red'
                    });
                }
            });

        }
    });

    dialog.show();
}
