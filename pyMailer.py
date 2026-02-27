import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os
from dotenv import load_dotenv

load_dotenv()


class pyMailer:
    def __init__(self):
        self.smtp_server = os.getenv("SMTP_SERVER")
        self.smtp_port = int(os.getenv("SMTP_PORT"))
        self.from_email = os.getenv("EMAIL")
        self.password = os.getenv("PASSWORD")

    def sendEmail(
        self,
        to,
        subject,
        body,
        attachment=None,
    ):
        """
        Envía un correo electrónico usando SMTP.
        """
        smtp_server = self.smtp_server
        smtp_port = self.smtp_port
        from_email = self.from_email
        password = self.password

        if not all([smtp_server, smtp_port, from_email, password]):
            print("Error: Faltan variables de entorno requeridas")
            return

        message = MIMEMultipart("alternative")
        message["Subject"] = subject
        message["From"] = from_email
        message["To"] = to

        text_part = MIMEText(body, "html")
        message.attach(text_part)

        if attachment and os.path.isfile(attachment):
            try:
                with open(attachment, "rb") as attach_file:
                    attach_part = MIMEBase("application", "octet-stream")
                    attach_part.set_payload(attach_file.read())

                encoders.encode_base64(attach_part)
                file_name = os.path.basename(attachment)
                attach_part.add_header(
                    "Content-Disposition",
                    f"attachment; filename={file_name}",
                )
                message.attach(attach_part)
                print(f"Archivo adjuntado: {file_name}")
            except Exception as e:
                print(f"Error al adjuntar archivo: {e}")

        context_ssl = ssl.create_default_context()

        try:
            print(f"Conectando a {smtp_server}:{smtp_port} con SSL...")
            with smtplib.SMTP_SSL(
                smtp_server, int(smtp_port), context=context_ssl, timeout=30
            ) as server:
                server.ehlo()
                server.login(from_email, password)
                server.sendmail(from_email, to, message.as_string())

            print("¡Correo enviado exitosamente!")

        except smtplib.SMTPAuthenticationError as e:
            print(f"Error de autenticación: {e}")
        except smtplib.SMTPException as e:
            print(f"Error SMTP: {e}")
        except Exception as e:
            print(f"Error al enviar el correo: {e}")
