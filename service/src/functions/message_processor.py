from functions.utils.smtp_message import send_email
from schemas.mail_schema import MailTemplate
import aio_pika
import json
import logging



async def process_message(
    message: aio_pika.abc.AbstractIncomingMessage
) -> None:
    
    data_raw = message.body.decode("utf-8")
    data = json.loads(data_raw)
    
    logging.info(data)

    try:
        MailTemplate.model_validate(data)
    except Exception as e:
        logging.warning(str(data))
        logging.warning(str(e))

    await send_email(
        **data
    )
    