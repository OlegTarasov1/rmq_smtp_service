from config.basic_config import BASIC_CONFIG
from config.logging_config import LOG_CONFIG #noqa
from functions.message_processor import process_message
import asyncio
import logging

import aio_pika


logging.basicConfig(level=logging.info)

async def main(
) -> None:
    try:
        connection = await aio_pika.connect_robust(
            url = BASIC_CONFIG.rmq_url
        )
        queue_name = BASIC_CONFIG.RMQ_QUEUE
        async with connection:
            channel = await connection.channel()
            await channel.set_qos(prefetch_count = 10)

            queue = await channel.declare_queue(
                queue_name,
                auto_delete = False
            )
            
            await queue.consume(process_message)


    except Exception as e:
        logging.warning(str(e))


if __name__ == "__main__":
    asyncio.run(main())