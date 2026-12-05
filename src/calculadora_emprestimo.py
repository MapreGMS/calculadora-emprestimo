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
        raise NotImplementedError("Método calcular_multa ainda não implementado.")
