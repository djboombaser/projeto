from abc import ABC, abstractmethod


class Notificacao(ABC):
    """Contrato para envio de notificações.

    Subclasses concretas representam canais específicos de entrega.
    """

    def __init__(self, destino: str, mensagem: str) -> None:
        self.destino = destino
        self.mensagem = mensagem

    @abstractmethod
    def enviar(self) -> str:
        """Realiza o envio da notificação.

        Retorna uma mensagem de confirmação para fins de demonstração.
        """
        raise NotImplementedError


class NotificacaoEmail(Notificacao):
    """Notificação por e-mail."""

    def enviar(self) -> str:
        return f"E-mail enviado para {self.destino}: {self.mensagem}"


class NotificacaoSMS(Notificacao):
    """Notificação por SMS."""

    def enviar(self) -> str:
        return f"SMS enviado para {self.destino}: {self.mensagem}"


class NotificacaoWhatsApp(Notificacao):
    """Notificação por WhatsApp."""

    def enviar(self) -> str:
        return f"WhatsApp enviado para {self.destino}: {self.mensagem}"

