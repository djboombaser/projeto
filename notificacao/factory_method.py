from abc import ABC, abstractmethod

from .notificacao import Notificacao, NotificacaoEmail, NotificacaoSMS, NotificacaoWhatsApp


class NotificacaoFactory(ABC):
    """Fábrica abstrata para notificações.

    Aplica o padrão Factory Method. Subclasses decidem o canal
    apropriado com base em políticas distintas.
    """

    @abstractmethod
    def criar_notificacao(self, destino: str, mensagem: str) -> Notificacao:
        """Cria uma `Notificacao` para o destino e mensagem fornecidos."""
        raise NotImplementedError


class FactoryNotificacaoUrgente(NotificacaoFactory):
    """Fábrica para notificações urgentes.

    Prioriza canais de entrega imediata, como SMS ou WhatsApp.
    """

    def __init__(self, preferencia: str = "sms") -> None:
        self.preferencia = preferencia

    def criar_notificacao(self, destino: str, mensagem: str) -> Notificacao:
        if self.preferencia == "whatsapp":
            return NotificacaoWhatsApp(destino, mensagem)
        return NotificacaoSMS(destino, mensagem)


class FactoryNotificacaoNormal(NotificacaoFactory):
    """Fábrica para notificações não urgentes.

    Prioriza canais assíncronos como e-mail.
    """

    def criar_notificacao(self, destino: str, mensagem: str) -> Notificacao:
        return NotificacaoEmail(destino, mensagem)

