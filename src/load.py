"""Camada de carga para o MongoDB Atlas."""

from pymongo import MongoClient
from pymongo.server_api import ServerApi


class MongoLoader:
    """Classe responsável pela carga dos dados no MongoDB Atlas."""

    def __init__(self, uri: str, db_name: str, collection_name: str):
        """
        Inicializa a configuração do loader.

        Args:
            uri: String de conexão do MongoDB Atlas.
            db_name: Nome do banco.
            collection_name: Nome da coleção.
        """
        self.uri = uri
        self.db_name = db_name
        self.collection_name = collection_name

    def insert_many(self, documents: list[dict]) -> int:
        """
        Insere ou atualiza vários documentos na coleção.

        Args:
            documents: Lista de documentos tratados.

        Returns:
            Quantidade de documentos processados.

        Raises:
            ValueError: Se a URI do MongoDB não estiver configurada.
        """
        if not self.uri:
            raise ValueError("A variável MONGO_URI não foi configurada.")

        if not documents:
            return 0

        client = MongoClient(self.uri, server_api=ServerApi("1"))
        db = client[self.db_name]
        collection = db[self.collection_name]

        for doc in documents:
            collection.update_one(
                {"_id": doc["_id"]},
                {"$set": doc},
                upsert=True,
            )

        client.close()
        return len(documents)
