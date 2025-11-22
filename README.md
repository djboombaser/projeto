# Sistema de Pagamento e Notificação — Simple Factory e Factory Method

Este projeto demonstra a aplicação dos padrões de projeto Simple Factory e Factory Method para desacoplar a criação de objetos de sua utilização, promovendo flexibilidade e extensibilidade.

## Visão Geral
- Pagamento: aplica Factory Method por meio de uma fábrica abstrata (`PagamentoFactory`) e criadores concretos (`FactoryPagamentoOnline`, `FactoryPagamentoOffline`).
- Notificação: demonstra duas abordagens: Simple Factory (`NotificacaoFactorySimple`) e Factory Method (`NotificacaoFactory` com `FactoryNotificacaoUrgente` e `FactoryNotificacaoNormal`).

## Requisitos
- Python 3.8+ (usa `typing.Literal` e anotações de tipo)
- Sem dependências externas

## Estrutura
```
pagamento/
  pagamento.py          # Produtos de pagamento (Cartão, Boleto, Pix)
  factory.py            # Fábrica abstrata e criadores concretos
notificacao/
  notificacao.py        # Produtos de notificação (Email, SMS, WhatsApp)
  simple_factory.py     # Simple Factory
  factory_method.py     # Factory Method
main.py                 # Script de demonstração
```

## Como Executar
- No diretório do projeto, execute:
```
python main.py
```

Saída esperada (exemplo):
```
=== Sistema de Pagamento (Factory Method) ===
Pagamento de R$ 150.00 aprovado no cartão
Pagamento de R$ 75.50 concluído via Pix
Boleto gerado no valor de R$ 299.90

=== Sistema de Notificação (Simple Factory e Factory Method) ===
WhatsApp enviado para +55 11 99999-9999: Mensagem urgente
SMS enviado para +55 21 98888-8888: Código de verificação
E-mail enviado para usuario@exemplo.com: Boas-vindas
WhatsApp enviado para +55 31 97777-7777: Ação necessária
E-mail enviado para contato@empresa.com: Relatório mensal
```

## Conceitos
- Simple Factory:
  - Centraliza a criação em um método estático baseado em um parâmetro de tipo.
  - Fácil de usar; pode concentrar lógica de decisão em um único ponto.
- Factory Method:
  - Define um contrato de fábrica abstrata e delega a decisão de criação a subclasses.
  - Facilita políticas diferentes de criação e extensão por herança sem alterar o cliente.

## Uso no Código
- Pagamentos (Factory Method):
```
from pagamento.factory import FactoryPagamentoOnline, FactoryPagamentoOffline

fabrica_online = FactoryPagamentoOnline()
pagamento_cartao = fabrica_online.criar_pagamento("cartao")
print(pagamento_cartao.pagar(150.0))

fabrica_offline = FactoryPagamentoOffline()
pagamento_boleto = fabrica_offline.criar_pagamento("boleto")
print(pagamento_boleto.pagar(299.9))
```

- Notificações (Simple Factory):
```
from notificacao.simple_factory import NotificacaoFactorySimple

notif = NotificacaoFactorySimple.criar("whatsapp", "+55 11 99999-9999", "Mensagem urgente")
print(notif.enviar())
```

- Notificações (Factory Method):
```
from notificacao.factory_method import FactoryNotificacaoUrgente, FactoryNotificacaoNormal

fabrica_urgente = FactoryNotificacaoUrgente(preferencia="whatsapp")
notif_urgente = fabrica_urgente.criar_notificacao("+55 31 97777-7777", "Ação necessária")
print(notif_urgente.enviar())

fabrica_normal = FactoryNotificacaoNormal()
notif_normal = fabrica_normal.criar_notificacao("contato@empresa.com", "Relatório mensal")
print(notif_normal.enviar())
```

## Extensão
- Adicionar novo meio de pagamento:
  - Criar uma classe que implemente `Pagamento.pagar(valor)`.
  - Ajustar as fábricas concretas para considerar o novo meio conforme a política.
- Adicionar novo canal de notificação:
  - Criar uma classe que implemente `Notificacao.enviar()`.
  - Simple Factory: adicionar o novo tipo no método `criar(...)`.
  - Factory Method: ajustar ou criar novas fábricas concretas que selecionem o canal.

## Referências de Arquivos
- Pagamento: `pagamento/pagamento.py`, `pagamento/factory.py`
- Notificação: `notificacao/notificacao.py`, `notificacao/simple_factory.py`, `notificacao/factory_method.py`
- Demonstração: `main.py`
