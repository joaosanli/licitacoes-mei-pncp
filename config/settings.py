"""Configurações centrais do projeto."""

from dotenv import load_dotenv
import os

load_dotenv()


class Settings:
    """Centraliza as configurações de ambiente da aplicação."""

    MONGO_URI = os.getenv("MONGO_URI")
    MONGO_DB = os.getenv("MONGO_DB", "pncp")
    MONGO_COLLECTION = os.getenv("MONGO_COLLECTION", "propostas")
    PNCP_BASE_URL = "https://pncp.gov.br/api/consulta/v1/contratacoes/proposta"
