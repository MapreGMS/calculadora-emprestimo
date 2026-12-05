from decimal import Decimal
from enum import Enum


class PerfilUsuario(Enum):
    GRADUACAO = "graduacao"
    POS_GRADUACAO = "pos_graduacao"
    PROFESSOR = "professor"


class CalculadoraEmprestimo:
    def validar_emprestimo(
        self,
        perfil: PerfilUsuario,
        livros_atuais: int,
        livros_solicitados: int,
        possui_pendencias: bool,
    ) -> int:
        raise NotImplementedError("Método validar_emprestimo ainda não implementado.")

    def calcular_multa(self, dias_atraso: int, perfil: PerfilUsuario) -> Decimal:
        raise NotImplementedError("Método calcular_multa ainda não implementado.")
