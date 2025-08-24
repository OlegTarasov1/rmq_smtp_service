from pydantic_settings import BaseSettings
from pydantic import (
    EmailStr,
    SecretStr
)
from pika import (
    ConnectionParameters,
    PlainCredentials
)


class MailConfig(BaseSettings):
    SENDER_EMAIL: EmailStr
    EMAIL_PASSWORD: SecretStr
    SMTP_SERVER: str
    SMTP_PORT: str

    RMQ_NAME: str
    RMQ_PASSWORD: SecretStr
    RMQ_HOST: str
    RMQ_PORT: int = 5672
    RMQ_VHOST: str | None = None
    RMQ_QUEUE: str

    rmq_url: str | None = None

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        if not self.rmq_url:
            self.rmq_url = self.__create_custom_rmq_url()

    def __create_custom_rmq_url(
        self,
        name: str | None = None,
        host: str | None = None,
        port: int | None = None,
        password: str | None = None,
        v_host: str | None = None
    ) -> str:
        name = name if name else self.RMQ_NAME
        password = password if password else self.RMQ_PASSWORD
        host = host if host else self.RMQ_HOST
        port = port if port else self.RMQ_PORT
        v_host = v_host if v_host else self.RMQ_VHOST

        url = f"amqp://{name}:{password}@{host}:{port}/{v_host}"

        return url

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        extra = "ignore"


BASIC_CONFIG = MailConfig()