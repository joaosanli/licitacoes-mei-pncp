"""Ponto de entrada da aplicação."""

from config.settings import Settings
from src import PNCPExtractor, PNCPTransformer, MongoLoader, PNCPPipeline


def main() -> None:
    """Executa o pipeline ETL do PNCP."""
    extractor = PNCPExtractor(Settings.PNCP_BASE_URL)
    transformer = PNCPTransformer()
    loader = MongoLoader(
        uri=Settings.MONGO_URI,
        db_name=Settings.MONGO_DB,
        collection_name=Settings.MONGO_COLLECTION,
    )

    pipeline = PNCPPipeline(extractor, transformer, loader)

    inserted = pipeline.run(
        data_final="20260430",
        codigo_modalidade_contratacao=8,
        uf="PE",
        pagina=1,
        tamanho_pagina=50,
    )

    print(f"{inserted} documentos processados com sucesso.")


if __name__ == "__main__":
    main()
