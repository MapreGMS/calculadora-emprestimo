"""Módulo de regras de negócio para elegibilidade de empréstimos e multas."""

from decimal import Decimal
from enum import Enum
from typing import NamedTuple

from src.excecoes import LimiteEmprestimosExcedidoError, PendenciaEmprestimoError


class PerfilUsuario(Enum):
    """Perfis de usuários atendidos pela biblioteca universitária."""

    GRADUACAO = "graduacao"
    POS_GRADUACAO = "pos_graduacao"
    PROFESSOR = "professor"


class RegraPerfil(NamedTuple):
    """Estrutura imutável com limite de livros simultâneos e prazo em dias."""

    limite_livros: int
    prazo_dias: int


REGRAS_PERFIL = {
    PerfilUsuario.GRADUACAO: RegraPerfil(limite_livros=3, prazo_dias=15),
    PerfilUsuario.POS_GRADUACAO: RegraPerfil(limite_livros=5, prazo_dias=30),
    PerfilUsuario.PROFESSOR: RegraPerfil(limite_livros=10, prazo_dias=45),
}

DIAS_TOLERANCIA = 3
LIMITE_DIAS_FAIXA_BASE = 10
VALOR_DIA_BASE = Decimal("2.50")
VALOR_BASE_10_DIAS = Decimal("25.00")
VALOR_DIA_EXCEDENTE = Decimal("5.00")
TETO_MAXIMO_MULTA = Decimal("150.00")
DUAS_CASAS = Decimal("0.01")


class CalculadoraEmprestimo:
    """Componente responsável por validar empréstimos e calcular multas por atraso."""

    @staticmethod
    def _validar_perfil(perfil: PerfilUsuario) -> None:
        if not isinstance(perfil, PerfilUsuario):
            raise ValueError("Perfil de usuário nulo ou desconhecido.")

    @staticmethod
    def _validar_inteiro(valor: int, nome_campo: str, minimo: int) -> None:
        if isinstance(valor, bool) or not isinstance(valor, int):
            raise ValueError(f"{nome_campo} deve ser um número inteiro.")
        if valor < minimo:
            raise ValueError(f"{nome_campo} não pode ser menor que {minimo}.")

    def validar_emprestimo(
        self,
        perfil: PerfilUsuario,
        livros_atuais: int,
        livros_solicitados: int,
        possui_pendencias: bool,
    ) -> int:
        """Valida a elegibilidade do empréstimo e retorna o prazo de devolução em dias."""
        self._validar_perfil(perfil)
        self._validar_inteiro(livros_atuais, "Quantidade de livros atuais", minimo=0)
        self._validar_inteiro(
            livros_solicitados, "Quantidade de livros solicitados", minimo=1
        )
        if not isinstance(possui_pendencias, bool):
            raise ValueError("Indicador de pendências deve ser um valor booleano.")

        if possui_pendencias:
            raise PendenciaEmprestimoError(
                "Empréstimo recusado: usuário possui pendências financeiras ou atrasos."
            )

        regra = REGRAS_PERFIL[perfil]
        total_livros = livros_atuais + livros_solicitados

        if total_livros > regra.limite_livros:
            raise LimiteEmprestimosExcedidoError(
                f"Empréstimo recusado: limite máximo de {regra.limite_livros} livros excedido."
            )

        return regra.prazo_dias

    def calcular_multa(self, dias_atraso: int, perfil: PerfilUsuario) -> Decimal:
        """Calcula o valor monetário da multa por atraso respeitando o teto máximo."""
        self._validar_perfil(perfil)
        self._validar_inteiro(dias_atraso, "Quantidade de dias de atraso", minimo=0)

        if dias_atraso <= DIAS_TOLERANCIA:
            return Decimal("0.00")

        if dias_atraso <= LIMITE_DIAS_FAIXA_BASE:
            multa = Decimal(dias_atraso) * VALOR_DIA_BASE
            return multa.quantize(DUAS_CASAS)

        dias_excedentes = dias_atraso - LIMITE_DIAS_FAIXA_BASE
        multa = VALOR_BASE_10_DIAS + (Decimal(dias_excedentes) * VALOR_DIA_EXCEDENTE)
        return min(multa, TETO_MAXIMO_MULTA).quantize(DUAS_CASAS)
