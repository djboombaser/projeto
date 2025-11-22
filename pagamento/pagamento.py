from abc import ABC, abstractmethod


class Pagamento(ABC):
    """Contrato para meios de pagamento.

    Define a operação principal de um pagamento. Subclasses concretas
    implementam o comportamento específico de cada meio.
    """

    @abstractmethod
    def pagar(self, valor: float) -> str:
        """Executa o pagamento do valor informado.

        Retorna uma mensagem de confirmação para fins de demonstração.
        """
        raise NotImplementedError


class PagamentoCartao(Pagamento):
    """Pagamento realizado com cartão.

    Simula a autorização de uma transação de cartão.
    """

    def pagar(self, valor: float) -> str:
        return f"Pagamento de R$ {valor:.2f} aprovado no cartão"


class PagamentoBoleto(Pagamento):
    """Pagamento realizado por boleto bancário.

    Simula a geração de um boleto para pagamento posterior.
    """

    def pagar(self, valor: float) -> str:
        return f"Boleto gerado no valor de R$ {valor:.2f}"


class PagamentoPix(Pagamento):
    """Pagamento realizado via Pix.

    Simula a liquidação imediata de uma transferência.
    """

    def pagar(self, valor: float) -> str:
        return f"Pagamento de R$ {valor:.2f} concluído via Pix"

