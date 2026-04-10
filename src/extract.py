"""Camada de extração da API do PNCP."""

import requests


class PNCPExtractor:
    """Classe responsável pela extração de dados da API do PNCP."""

    def __init__(self, base_url: str, timeout: int = 30):
        """
        Inicializa o extrator.

        Args:
            base_url: URL base da API do PNCP.
            timeout: Tempo máximo da requisição em segundos.
        """
        self.base_url = base_url
        self.timeout = timeout

    def fetch_propostas(
        self,
        data_final: str,
        codigo_modalidade_contratacao: int,
        uf: str,
        pagina: int = 1,
        tamanho_pagina: int = 50,
    ) -> dict | list:
        """
        Consulta a API do PNCP para obter propostas de contratação.

        Args:
            data_final: Data final no formato YYYYMMDD.
            codigo_modalidade_contratacao: Código da modalidade.
            uf: Unidade federativa.
            pagina: Número da página.
            tamanho_pagina: Quantidade de registros por página.

        Returns:
            Resposta da API em formato dicionário ou lista.

        Raises:
            requests.HTTPError: Se a API retornar erro HTTP.
        """
        params = {
            "dataFinal": data_final,
            "codigoModalidadeContratacao": codigo_modalidade_contratacao,
            "uf": uf.lower(),
            "pagina": pagina,
            "tamanhoPagina": tamanho_pagina,
        }

        response = requests.get(
            self.base_url,
            params=params,
            timeout=self.timeout,
        )
        response.raise_for_status()
        return response.json()
