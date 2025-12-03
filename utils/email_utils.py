import pandas as pd
import yagmail
from jinja2 import Template

def process_and_send_emails(sender_email, password, excel_path, template_path, attachment_path=None):
    df = pd.read_excel(excel_path)
    yag = yagmail.SMTP(sender_email, password)

    with open(template_path, 'r', encoding='utf-8') as file:
        template_content = file.read()

    for _, row in df.iterrows():
        template = Template(template_content)
        filled = template.render(**row.to_dict())

        subject_line = filled.splitlines()[0].replace("Subject: ", "")
        body = "\n".join(filled.splitlines()[2:])

        contents = [body]
        if attachment_path:
            contents.append(attachment_path)

        yag.send(to=row['Email'], subject=subject_line, contents=contents)
