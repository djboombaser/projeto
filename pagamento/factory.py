from abc import ABC, abstractmethod
from typing import Literal

from .pagamento import Pagamento, PagamentoCartao, PagamentoBoleto, PagamentoPix


MeioPagamento = Literal["cartao", "boleto", "pix"]


class PagamentoFactory(ABC):
    """Fábrica abstrata para criação de pagamentos.

    Aplica o padrão Factory Method. Subclasses decidem qual produto
    concreto instanciar com base em políticas específicas.
    """

    @abstractmethod
    def criar_pagamento(self, meio: MeioPagamento) -> Pagamento:
        """Cria uma instância de `Pagamento` conforme o meio solicitado.
        """
        raise NotImplementedError


class FactoryPagamentoOnline(PagamentoFactory):
    """Fábrica para ambiente online.

    Prioriza meios com confirmação imediata, como cartão e Pix.
    """

    def criar_pagamento(self, meio: MeioPagamento) -> Pagamento:
        if meio == "cartao":
            return PagamentoCartao()
        if meio == "pix":
            return PagamentoPix()
        return PagamentoBoleto()


class FactoryPagamentoOffline(PagamentoFactory):
    """Fábrica para ambiente offline.

    Prioriza meios assíncronos como boleto quando apropriado.
    """

    def criar_pagamento(self, meio: MeioPagamento) -> Pagamento:
        if meio == "boleto":
            return PagamentoBoleto()
        if meio == "pix":
            return PagamentoPix()
        return PagamentoCartao()

