"""Testes unitários de elegibilidade e prazo de empréstimo (RF01)."""

import pytest

from src.calculadora_emprestimo import CalculadoraEmprestimo, PerfilUsuario
from src.excecoes import (
    LimiteEmprestimosExcedidoError,
    PendenciaEmprestimoError,
    RegraNegocioError,
)


def test_graduacao_sem_livros_atuais_retorna_prazo_15_dias():
    """Verifica prazo de 15 dias para graduação sem empréstimos ativos."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act
    prazo = calculadora.validar_emprestimo(
        perfil=PerfilUsuario.GRADUACAO,
        livros_atuais=0,
        livros_solicitados=1,
        possui_pendencias=False,
    )

    # Assert
    assert prazo == 15


def test_graduacao_abaixo_do_limite_soma_2_livros():
    """Verifica aprovação para graduação abaixo do limite (soma = 2)."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act
    prazo = calculadora.validar_emprestimo(
        perfil=PerfilUsuario.GRADUACAO,
        livros_atuais=1,
        livros_solicitados=1,
        possui_pendencias=False,
    )

    # Assert
    assert prazo == 15


def test_graduacao_no_limite_exato_soma_3_livros():
    """Verifica aprovação para graduação no limite exato (soma = 3)."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act
    prazo = calculadora.validar_emprestimo(
        perfil=PerfilUsuario.GRADUACAO,
        livros_atuais=1,
        livros_solicitados=2,
        possui_pendencias=False,
    )

    # Assert
    assert prazo == 15


def test_graduacao_acima_do_limite_soma_4_livros_lanca_excecao():
    """Verifica recusa para graduação acima do limite (soma = 4)."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act & Assert
    with pytest.raises(LimiteEmprestimosExcedidoError) as exc_info:
        calculadora.validar_emprestimo(
            perfil=PerfilUsuario.GRADUACAO,
            livros_atuais=2,
            livros_solicitados=2,
            possui_pendencias=False,
        )

    assert isinstance(exc_info.value, RegraNegocioError)


def test_graduacao_ja_no_limite_solicitando_mais_um_lanca_excecao():
    """Verifica recusa para graduação já no limite solicitando mais um livro."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act & Assert
    with pytest.raises(LimiteEmprestimosExcedidoError):
        calculadora.validar_emprestimo(
            perfil=PerfilUsuario.GRADUACAO,
            livros_atuais=3,
            livros_solicitados=1,
            possui_pendencias=False,
        )


def test_pos_graduacao_abaixo_do_limite_soma_4_livros():
    """Verifica aprovação para pós-graduação abaixo do limite (soma = 4)."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act
    prazo = calculadora.validar_emprestimo(
        perfil=PerfilUsuario.POS_GRADUACAO,
        livros_atuais=2,
        livros_solicitados=2,
        possui_pendencias=False,
    )

    # Assert
    assert prazo == 30


def test_pos_graduacao_no_limite_exato_soma_5_livros():
    """Verifica aprovação para pós-graduação no limite exato (soma = 5)."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act
    prazo = calculadora.validar_emprestimo(
        perfil=PerfilUsuario.POS_GRADUACAO,
        livros_atuais=2,
        livros_solicitados=3,
        possui_pendencias=False,
    )

    # Assert
    assert prazo == 30


def test_pos_graduacao_acima_do_limite_soma_6_livros_lanca_excecao():
    """Verifica recusa para pós-graduação acima do limite (soma = 6)."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act & Assert
    with pytest.raises(LimiteEmprestimosExcedidoError):
        calculadora.validar_emprestimo(
            perfil=PerfilUsuario.POS_GRADUACAO,
            livros_atuais=3,
            livros_solicitados=3,
            possui_pendencias=False,
        )


def test_pos_graduacao_ja_no_limite_solicitando_mais_um_lanca_excecao():
    """Verifica recusa para pós-graduação já no limite solicitando mais um livro."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act & Assert
    with pytest.raises(LimiteEmprestimosExcedidoError):
        calculadora.validar_emprestimo(
            perfil=PerfilUsuario.POS_GRADUACAO,
            livros_atuais=5,
            livros_solicitados=1,
            possui_pendencias=False,
        )


def test_professor_abaixo_do_limite_soma_9_livros():
    """Verifica aprovação para professor abaixo do limite (soma = 9)."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act
    prazo = calculadora.validar_emprestimo(
        perfil=PerfilUsuario.PROFESSOR,
        livros_atuais=5,
        livros_solicitados=4,
        possui_pendencias=False,
    )

    # Assert
    assert prazo == 45


def test_professor_no_limite_exato_soma_10_livros():
    """Verifica aprovação para professor no limite exato (soma = 10)."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act
    prazo = calculadora.validar_emprestimo(
        perfil=PerfilUsuario.PROFESSOR,
        livros_atuais=5,
        livros_solicitados=5,
        possui_pendencias=False,
    )

    # Assert
    assert prazo == 45


def test_professor_acima_do_limite_soma_11_livros_lanca_excecao():
    """Verifica recusa para professor acima do limite (soma = 11)."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act & Assert
    with pytest.raises(LimiteEmprestimosExcedidoError):
        calculadora.validar_emprestimo(
            perfil=PerfilUsuario.PROFESSOR,
            livros_atuais=6,
            livros_solicitados=5,
            possui_pendencias=False,
        )


def test_professor_ja_no_limite_solicitando_mais_um_lanca_excecao():
    """Verifica recusa para professor já no limite solicitando mais um livro."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act & Assert
    with pytest.raises(LimiteEmprestimosExcedidoError):
        calculadora.validar_emprestimo(
            perfil=PerfilUsuario.PROFESSOR,
            livros_atuais=10,
            livros_solicitados=1,
            possui_pendencias=False,
        )


@pytest.mark.parametrize(
    "perfil",
    [
        PerfilUsuario.GRADUACAO,
        PerfilUsuario.POS_GRADUACAO,
        PerfilUsuario.PROFESSOR,
    ],
)
def test_usuario_com_pendencias_tem_emprestimo_recusado(perfil):
    """Verifica bloqueio por pendências financeiras ou atrasos em todos os perfis."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act & Assert
    with pytest.raises(PendenciaEmprestimoError) as exc_info:
        calculadora.validar_emprestimo(
            perfil=perfil,
            livros_atuais=0,
            livros_solicitados=1,
            possui_pendencias=True,
        )

    assert isinstance(exc_info.value, RegraNegocioError)


def test_usuario_com_pendencia_e_limite_excedido_lanca_erro_pendencia():
    """Verifica prioridade do bloqueio por pendência quando limite também é excedido."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act & Assert
    with pytest.raises(PendenciaEmprestimoError):
        calculadora.validar_emprestimo(
            perfil=PerfilUsuario.GRADUACAO,
            livros_atuais=3,
            livros_solicitados=2,
            possui_pendencias=True,
        )


@pytest.mark.parametrize("perfil_invalido", [None, "VISITANTE", "", 123])
def test_validar_emprestimo_perfil_invalido_lanca_value_error(perfil_invalido):
    """Verifica ValueError ao informar perfil nulo ou desconhecido."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act & Assert
    with pytest.raises(ValueError):
        calculadora.validar_emprestimo(
            perfil=perfil_invalido,
            livros_atuais=0,
            livros_solicitados=1,
            possui_pendencias=False,
        )


@pytest.mark.parametrize("livros_atuais_invalido", [-1, -5, 1.5, "1", None, True, False])
def test_validar_emprestimo_livros_atuais_invalido_lanca_value_error(
    livros_atuais_invalido,
):
    """Verifica ValueError para quantidade inválida de livros atuais."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act & Assert
    with pytest.raises(ValueError):
        calculadora.validar_emprestimo(
            perfil=PerfilUsuario.GRADUACAO,
            livros_atuais=livros_atuais_invalido,
            livros_solicitados=1,
            possui_pendencias=False,
        )


@pytest.mark.parametrize(
    "livros_solicitados_invalido", [0, -1, -2, 1.5, "1", None, True, False]
)
def test_validar_emprestimo_livros_solicitados_invalido_lanca_value_error(
    livros_solicitados_invalido,
):
    """Verifica ValueError para quantidade inválida ou nula de livros solicitados."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act & Assert
    with pytest.raises(ValueError):
        calculadora.validar_emprestimo(
            perfil=PerfilUsuario.GRADUACAO,
            livros_atuais=0,
            livros_solicitados=livros_solicitados_invalido,
            possui_pendencias=False,
        )


@pytest.mark.parametrize("pendencia_invalida", ["nao", 1, 0, None])
def test_validar_emprestimo_indicador_pendencias_invalido_lanca_value_error(
    pendencia_invalida,
):
    """Verifica ValueError para indicador de pendências não booleano."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act & Assert
    with pytest.raises(ValueError):
        calculadora.validar_emprestimo(
            perfil=PerfilUsuario.GRADUACAO,
            livros_atuais=0,
            livros_solicitados=1,
            possui_pendencias=pendencia_invalida,
        )


@pytest.mark.parametrize(
    "perfil, limite, prazo_esperado",
    [
        (PerfilUsuario.GRADUACAO, 3, 15),
        (PerfilUsuario.POS_GRADUACAO, 5, 30),
        (PerfilUsuario.PROFESSOR, 10, 45),
    ],
)
def test_usuario_sem_livros_atuais_pode_solicitar_limite_maximo_de_uma_vez(
    perfil, limite, prazo_esperado
):
    """Verifica aprovação ao solicitar o limite completo partindo de zero livros atuais."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act
    prazo = calculadora.validar_emprestimo(
        perfil=perfil,
        livros_atuais=0,
        livros_solicitados=limite,
        possui_pendencias=False,
    )

    # Assert
    assert prazo == prazo_esperado


def test_validar_emprestimo_perfil_invalido_tem_prioridade_sobre_pendencia():
    """Verifica que a validação de perfil ocorre antes das regras de negócio."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act & Assert
    with pytest.raises(ValueError):
        calculadora.validar_emprestimo(
            perfil=None,
            livros_atuais=0,
            livros_solicitados=1,
            possui_pendencias=True,
        )
