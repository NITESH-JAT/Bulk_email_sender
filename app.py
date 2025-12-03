from flask import Flask, render_template, request, redirect, flash
from werkzeug.utils import secure_filename
import os
from utils.email_utils import process_and_send_emails

app = Flask(__name__)
app.secret_key = "your_secret_key"

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        excel_file = request.files['excel']
        template_file = request.files['template']
        attachment_file = request.files.get('attachment')

        excel_path = os.path.join(app.config['UPLOAD_FOLDER'], secure_filename(excel_file.filename))
        template_path = os.path.join(app.config['UPLOAD_FOLDER'], secure_filename(template_file.filename))
        excel_file.save(excel_path)
        template_file.save(template_path)

        attachment_path = None
        if attachment_file and attachment_file.filename:
            attachment_path = os.path.join(app.config['UPLOAD_FOLDER'], secure_filename(attachment_file.filename))
            attachment_file.save(attachment_path)

        try:
            process_and_send_emails(email, password, excel_path, template_path, attachment_path)
            flash("All emails sent successfully!", "success")
        except Exception as e:
            flash(str(e), "danger")

        return redirect('/')

    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
