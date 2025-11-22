from typing import Literal

from .notificacao import (
    Notificacao,
    NotificacaoEmail,
    NotificacaoSMS,
    NotificacaoWhatsApp,
)


TipoNotificacao = Literal["email", "sms", "whatsapp"]


class NotificacaoFactorySimple:
    """Fábrica simples de notificações.

    Aplica o padrão Simple Factory, encapsulando a lógica de criação
    em um único ponto baseado em `tipo`.
    """

    @staticmethod
    def criar(tipo: TipoNotificacao, destino: str, mensagem: str) -> Notificacao:
        """Cria uma `Notificacao` conforme o tipo informado."""
        if tipo == "email":
            return NotificacaoEmail(destino, mensagem)
        if tipo == "sms":
            return NotificacaoSMS(destino, mensagem)
        if tipo == "whatsapp":
            return NotificacaoWhatsApp(destino, mensagem)
        raise ValueError("Tipo de notificação inválido")

