"""Orquestração do pipeline ETL."""


class PNCPPipeline:
    """Orquestra as etapas de extração, transformação e carga."""

    def __init__(self, extractor, transformer, loader):
        """
        Inicializa o pipeline com seus componentes.

        Args:
            extractor: Componente responsável pela extração.
            transformer: Componente responsável pela transformação.
            loader: Componente responsável pela carga.
        """
        self.extractor = extractor
        self.transformer = transformer
        self.loader = loader

    def run(
        self,
        data_final: str,
        codigo_modalidade_contratacao: int,
        uf: str,
        pagina: int = 1,
        tamanho_pagina: int = 50,
    ) -> int:
        """
        Executa o pipeline ETL completo.

        Args:
            data_final: Data final no formato YYYYMMDD.
            codigo_modalidade_contratacao: Código da modalidade.
            uf: Unidade federativa.
            pagina: Página da consulta.
            tamanho_pagina: Quantidade de registros por página.

        Returns:
            Quantidade de documentos carregados.
        """
        payload = self.extractor.fetch_propostas(
            data_final=data_final,
            codigo_modalidade_contratacao=codigo_modalidade_contratacao,
            uf=uf,
            pagina=pagina,
            tamanho_pagina=tamanho_pagina,
        )

        documents = self.transformer.transform_records(payload)
        return self.loader.insert_many(documents)
