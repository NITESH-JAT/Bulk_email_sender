# Bulk Email Sender Web Application

A Flask-based web application for sending bulk emails with dynamic templates and attachments.

## Features

- **Bulk Email Sending**: Send emails to multiple recipients from an Excel file
- **Dynamic Templates**: Use Jinja2 template syntax to personalize emails with data from Excel
- **Attachments**: Optional file attachments for all emails
- **Web Interface**: Simple and intuitive Bootstrap-based UI
- **Error Handling**: Flash messages for success/error feedback

## Project Structure

```
email_sender_webapp/
├── app.py                    # Main Flask application
├── templates/
│   └── index.html           # Web interface
├── static/
│   └── style.css            # CSS styling
├── utils/
│   └── email_utils.py       # Email processing and sending logic
├── uploads/                 # Folder for uploaded files
├── venv/                    # Python virtual environment
└── README.md               # This file
```

## Prerequisites

- Python 3.10+
- pip (Python package manager)

## Installation

1. **Clone or navigate to the project directory**:
   ```powershell
   cd email_sender_webapp
   ```

2. **Create and activate a virtual environment** (if not already done):
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

   If you get an execution policy error:
   ```powershell
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   ```

3. **Install required packages**:
   ```powershell
   pip install flask pandas yagmail jinja2 openpyxl werkzeug
   ```

## Running the Application

1. **Ensure your virtual environment is activated**:
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

2. **Start the Flask server**:
   ```powershell
   python .\app.py
   ```

The application runs in debug mode and will automatically reload when you make code changes.

## How to Use

### Step 1: Prepare Your Files

**Excel File (.xlsx)**:
- Must contain at least an "Email" column with recipient email addresses
- Can include other columns like FirstName, LastName, Company, etc. that will be used in the template
- Example columns: Email, FirstName, LastName, Company

**Email Template (.txt)**:
- First line: `Subject: Your Email Subject`
- Second line: blank line
- Remaining lines: Email body

Use Jinja2 syntax to insert dynamic content:
```
Subject: Hello {{ FirstName }}!

Dear {{ FirstName }} {{ LastName }},

We're excited to connect with you at {{ Company }}.

Best regards,
The Team
```

### Step 2: Fill in the Form

1. Enter your **Email Address** (the sender email)
2. Enter your **Email App Password** (not your regular password - use an app-specific password if using Gmail)
3. Upload your **Excel File** (.xlsx)
4. Upload your **Email Template** (.txt)
5. Optionally upload an **Attachment** (optional)

### Step 3: Send Emails

Click the **"Send Emails"** button to send emails to all recipients.

You'll see a success or error message on the screen.

## Email Configuration

### Gmail Users

For Gmail, you need to use an **App Password**:

1. Enable 2-Factor Authentication on your Google Account
2. Go to https://myaccount.google.com/apppasswords
3. Select "Mail" and "Windows Computer"
4. Generate an app password
5. Use this app password in the application (not your Gmail password)

### Other Email Providers

- **Outlook**: Use your email address and password (or app password if available)
- **Yahoo**: Generate an app password from your account security settings
- **Custom SMTP**: Modify `utils/email_utils.py` to configure custom SMTP settings

## Important Notes

- All uploaded files are stored in the `uploads/` folder
- The application runs on `localhost:5000` by default
- Debug mode is enabled for development purposes
- For production, disable debug mode and use a production WSGI server like Gunicorn

## Troubleshooting

**Module not found errors**:
- Make sure your virtual environment is activated
- Reinstall packages: `pip install -r requirements.txt` (or install individually)

**"Connection refused" error**:
- The Flask server might not be running
- Try running `python .\app.py` again

**Email sending fails**:
- Verify your email credentials are correct
- Check if app password is being used (for Gmail)
- Ensure your Excel file has an "Email" column
- Check email provider's security settings

**Port 5000 already in use**:
- Modify `app.py` to use a different port: `app.run(debug=True, port=5001)`

## Dependencies

- **flask**: Web framework
- **pandas**: Excel file processing
- **yagmail**: Email sending via SMTP
- **jinja2**: Template rendering
- **openpyxl**: Excel file support
- **werkzeug**: WSGI utilities (included with Flask)

## License

This project is provided as-is for personal use.

## Support

For issues or questions, review the troubleshooting section or check the application logs in the terminal.
