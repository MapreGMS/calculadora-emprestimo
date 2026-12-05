"""Exceções de regra de negócio para o componente CalculadoraEmprestimo."""


class RegraNegocioError(Exception):
    """Exceção base para violações de regras de negócio da biblioteca."""


class PendenciaEmprestimoError(RegraNegocioError):
    """Exceção lançada quando o usuário possui pendências financeiras ou atrasos."""


class LimiteEmprestimosExcedidoError(RegraNegocioError):
    """Exceção lançada quando a soma de livros ultrapassa o limite do perfil."""
