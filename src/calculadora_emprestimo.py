from decimal import Decimal
from enum import Enum

from src.excecoes import LimiteEmprestimosExcedidoError, PendenciaEmprestimoError


class PerfilUsuario(Enum):
    GRADUACAO = "graduacao"
    POS_GRADUACAO = "pos_graduacao"
    PROFESSOR = "professor"


REGRAS_PERFIL = {
    PerfilUsuario.GRADUACAO: {"limite": 3, "prazo": 15},
    PerfilUsuario.POS_GRADUACAO: {"limite": 5, "prazo": 30},
    PerfilUsuario.PROFESSOR: {"limite": 10, "prazo": 45},
}

DIAS_TOLERANCIA = 3
LIMITE_DIAS_FAIXA_BASE = 10
VALOR_DIA_BASE = Decimal("2.50")
VALOR_BASE_10_DIAS = Decimal("25.00")
VALOR_DIA_EXCEDENTE = Decimal("5.00")
TETO_MAXIMO_MULTA = Decimal("150.00")
DUAS_CASAS = Decimal("0.01")


class CalculadoraEmprestimo:
    def validar_emprestimo(
        self,
        perfil: PerfilUsuario,
        livros_atuais: int,
        livros_solicitados: int,
        possui_pendencias: bool,
    ) -> int:
        if possui_pendencias:
            raise PendenciaEmprestimoError(
                "Empréstimo recusado: usuário possui pendências financeiras ou atrasos."
            )

        regras = REGRAS_PERFIL[perfil]
        total_livros = livros_atuais + livros_solicitados

        if total_livros > regras["limite"]:
            raise LimiteEmprestimosExcedidoError(
                f"Empréstimo recusado: limite máximo de {regras['limite']} livros excedido."
            )

        return regras["prazo"]

    def calcular_multa(self, dias_atraso: int, perfil: PerfilUsuario) -> Decimal:
        _ = perfil

        if dias_atraso <= DIAS_TOLERANCIA:
            return Decimal("0.00")

        if dias_atraso <= LIMITE_DIAS_FAIXA_BASE:
            multa = Decimal(dias_atraso) * VALOR_DIA_BASE
            return multa.quantize(DUAS_CASAS)

        dias_excedentes = dias_atraso - LIMITE_DIAS_FAIXA_BASE
        multa = VALOR_BASE_10_DIAS + (Decimal(dias_excedentes) * VALOR_DIA_EXCEDENTE)
        return min(multa, TETO_MAXIMO_MULTA).quantize(DUAS_CASAS)
