from pyMailer import pyMailer


def main(to, subject, body, attachment=None):
    mailer = pyMailer()
    mailer.sendEmail(to, subject, body, attachment)


if __name__ == "__main__":

    main(
        to="user@mail.com",
        subject="Test email",
        body="""
        <p>Hi!</p>
        <p> This is a test email.</p>
        <p>Thanks</p>
        """,
    )
