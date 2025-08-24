from email.mime.multipart import MIMEMultipart
from config.basic_config import BASIC_CONFIG
from email.mime.text import MIMEText
from dotenv import load_dotenv
import aiosmtplib
import logging
import os


async def send_email(
    message_receiver: str,
    message_body: str,
    message_subject: str
) -> bool:
    load_dotenv()

    success = False
    
    sender_email = BASIC_CONFIG.SENDER_EMAIL
    password = BASIC_CONFIG.EMAIL_PASSWORD.get_secret_value()
    smtp_server = BASIC_CONFIG.SMTP_SERVER
    smtp_port = BASIC_CONFIG.SMTP_PORT

    message = MIMEMultipart()
    message["From"] = sender_email
    message["To"] = message_receiver
    message["Subject"] = message_subject
    message.attach(MIMEText(message_body, "plain"))
    

    try:
        server = aiosmtplib.SMTP(hostname=smtp_server, port=smtp_port)
        await server.connect()
        await server.starttls()
        await server.login(sender_email, password)
        await server.send_message(message)
        logging.info(f"message has been sent to: {message_receiver}")
        success = True
    except Exception as e:
        logging.warning(str(e))
    finally:
        await server.quit()
    
    return success



