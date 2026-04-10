"""Testes básicos da camada de transformação."""

from src.transform import PNCPTransformer


def test_transform_records_with_list_payload() -> None:
    """Valida a transformação de um payload em lista."""
    transformer = PNCPTransformer()
    payload = [
        {
            "numeroControlePNCP": "123",
            "objetoCompra": "Serviço de manutenção",
            "valorTotalEstimado": 50000,
            "modalidadeNome": "Pregão",
            "situacaoCompraNome": "Aberta",
            "dataAberturaProposta": "2026-04-01T08:00:00",
            "dataEncerramentoProposta": "2026-04-10T18:00:00",
            "linkSistemaOrigem": "https://exemplo.gov.br",
            "unidadeOrgao": {
                "endereco": {
                    "ufSigla": "PE",
                    "municipioNome": "Recife",
                }
            },
            "orgaoEntidade": {
                "razaoSocial": "Órgão Exemplo"
            },
        }
    ]

    resultado = transformer.transform_records(payload)

    assert len(resultado) == 1
    assert resultado[0]["numero_controle_pncp"] == "123"
    assert resultado[0]["compatibilidade_mei"] == "alta"
    assert resultado[0]["uf"] == "PE"
    assert resultado[0]["municipio_nome"] == "Recife"
