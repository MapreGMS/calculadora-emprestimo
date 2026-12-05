from decimal import Decimal

import pytest

from src.calculadora_emprestimo import CalculadoraEmprestimo, PerfilUsuario


@pytest.mark.parametrize(
    "dias_atraso, perfil",
    [
        (0, PerfilUsuario.GRADUACAO),
        (1, PerfilUsuario.GRADUACAO),
        (2, PerfilUsuario.POS_GRADUACAO),
        (3, PerfilUsuario.PROFESSOR),
    ],
)
def test_multa_faixa_isencao_ate_3_dias_retorna_zero(dias_atraso, perfil):
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act
    multa = calculadora.calcular_multa(dias_atraso=dias_atraso, perfil=perfil)

    # Assert
    assert multa == Decimal("0.00")
    assert isinstance(multa, Decimal)


@pytest.mark.parametrize(
    "dias_atraso, perfil, valor_esperado",
    [
        (4, PerfilUsuario.GRADUACAO, Decimal("10.00")),
        (5, PerfilUsuario.POS_GRADUACAO, Decimal("12.50")),
        (6, PerfilUsuario.POS_GRADUACAO, Decimal("15.00")),
        (9, PerfilUsuario.PROFESSOR, Decimal("22.50")),
        (10, PerfilUsuario.GRADUACAO, Decimal("25.00")),
    ],
)
def test_multa_faixa_4_a_10_dias_cobra_2_50_por_dia_desde_o_primeiro(
    dias_atraso, perfil, valor_esperado
):
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act
    multa = calculadora.calcular_multa(dias_atraso=dias_atraso, perfil=perfil)

    # Assert
    assert multa == valor_esperado
    assert isinstance(multa, Decimal)


@pytest.mark.parametrize(
    "dias_atraso, perfil, valor_esperado",
    [
        (11, PerfilUsuario.POS_GRADUACAO, Decimal("30.00")),
        (12, PerfilUsuario.PROFESSOR, Decimal("35.00")),
        (20, PerfilUsuario.PROFESSOR, Decimal("75.00")),
        (34, PerfilUsuario.GRADUACAO, Decimal("145.00")),
    ],
)
def test_multa_acima_de_10_dias_cobra_25_mais_5_por_dia_excedente(
    dias_atraso, perfil, valor_esperado
):
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act
    multa = calculadora.calcular_multa(dias_atraso=dias_atraso, perfil=perfil)

    # Assert
    assert multa == valor_esperado
    assert isinstance(multa, Decimal)


@pytest.mark.parametrize(
    "dias_atraso, perfil",
    [
        (35, PerfilUsuario.POS_GRADUACAO),
        (36, PerfilUsuario.PROFESSOR),
        (50, PerfilUsuario.GRADUACAO),
        (100, PerfilUsuario.PROFESSOR),
    ],
)
def test_multa_respeita_teto_maximo_de_150_reais(dias_atraso, perfil):
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act
    multa = calculadora.calcular_multa(dias_atraso=dias_atraso, perfil=perfil)

    # Assert
    assert multa == Decimal("150.00")
    assert isinstance(multa, Decimal)


@pytest.mark.parametrize(
    "perfil",
    [
        PerfilUsuario.GRADUACAO,
        PerfilUsuario.POS_GRADUACAO,
        PerfilUsuario.PROFESSOR,
    ],
)
def test_multa_nao_aplica_desconto_ou_acrescimo_por_perfil(perfil):
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act
    multa = calculadora.calcular_multa(dias_atraso=12, perfil=perfil)

    # Assert
    assert multa == Decimal("35.00")


@pytest.mark.parametrize("dias_invalidos", [-1, -5, 2.5, "4", None, True, False])
def test_calcular_multa_dias_atraso_invalidos_lanca_value_error(dias_invalidos):
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act & Assert
    with pytest.raises(ValueError):
        calculadora.calcular_multa(
            dias_atraso=dias_invalidos, perfil=PerfilUsuario.GRADUACAO
        )


@pytest.mark.parametrize(
    "dias_atraso, perfil_invalido",
    [
        (0, None),
        (1, ""),
        (2, "DESCONHECIDO"),
        (3, 999),
        (5, None),
        (15, "EXTERNO"),
    ],
)
def test_calcular_multa_perfil_invalido_lanca_value_error_mesmo_na_isencao(
    dias_atraso, perfil_invalido
):
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act & Assert
    with pytest.raises(ValueError):
        calculadora.calcular_multa(dias_atraso=dias_atraso, perfil=perfil_invalido)
