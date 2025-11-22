from pagamento.factory import FactoryPagamentoOnline, FactoryPagamentoOffline
from notificacao.simple_factory import NotificacaoFactorySimple
from notificacao.factory_method import FactoryNotificacaoUrgente, FactoryNotificacaoNormal


def demo_pagamentos() -> None:
    """Demonstra criação e uso de pagamentos via fábricas concretas.

    Exemplo de aplicação do padrão Factory Method no módulo de pagamento.
    """

    fabrica_online = FactoryPagamentoOnline()
    fabrica_offline = FactoryPagamentoOffline()

    pagamento_cartao = fabrica_online.criar_pagamento("cartao")
    pagamento_pix = fabrica_online.criar_pagamento("pix")
    pagamento_boleto = fabrica_offline.criar_pagamento("boleto")

    print(pagamento_cartao.pagar(150.0))
    print(pagamento_pix.pagar(75.5))
    print(pagamento_boleto.pagar(299.9))


def demo_notificacoes() -> None:
    """Demonstra criação e envio de notificações.

    Mostra a abordagem Simple Factory e a abordagem Factory Method
    no módulo de notificação.
    """

    notif_wp = NotificacaoFactorySimple.criar("whatsapp", "+55 11 99999-9999", "Mensagem urgente")
    notif_sms = NotificacaoFactorySimple.criar("sms", "+55 21 98888-8888", "Código de verificação")
    notif_email = NotificacaoFactorySimple.criar("email", "usuario@exemplo.com", "Boas-vindas")

    print(notif_wp.enviar())
    print(notif_sms.enviar())
    print(notif_email.enviar())

    fabrica_urgente = FactoryNotificacaoUrgente(preferencia="whatsapp")
    fabrica_normal = FactoryNotificacaoNormal()

    notif_urgente = fabrica_urgente.criar_notificacao("+55 31 97777-7777", "Ação necessária")
    notif_normal = fabrica_normal.criar_notificacao("contato@empresa.com", "Relatório mensal")

    print(notif_urgente.enviar())
    print(notif_normal.enviar())


def main() -> None:
    """Executa as demonstrações de pagamento e notificação."""

    print("=== Sistema de Pagamento (Factory Method) ===")
    demo_pagamentos()
    print("\n=== Sistema de Notificação (Simple Factory e Factory Method) ===")
    demo_notificacoes()


if __name__ == "__main__":
    main()

