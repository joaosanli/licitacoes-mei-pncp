"""Camada de transformação dos dados do PNCP."""

from datetime import datetime, timezone
from typing import Any


class PNCPTransformer:
    """Classe responsável pela transformação dos dados extraídos do PNCP."""

    def transform_records(self, payload: dict[str, Any] | list[dict[str, Any]]) -> list[dict[str, Any]]:
        """
        Transforma o payload retornado pela API em uma lista de documentos.

        Args:
            payload: Dicionário ou lista retornada pela API do PNCP.

        Returns:
            Lista de documentos tratados para persistência.
        """
        registros = self._extract_records(payload)
        documentos = []

        for item in registros:
            documento = {
                "_id": self._build_document_id(item),
                "numero_controle_pncp": item.get("numeroControlePNCP"),
                "orgao_entidade": item.get("orgaoEntidade", {}),
                "unidade_orgao": item.get("unidadeOrgao", {}),
                "objeto_compra": item.get("objetoCompra"),
                "valor_total_estimado": self._to_float(item.get("valorTotalEstimado")),
                "uf": self._extract_uf(item),
                "municipio_nome": self._extract_municipio(item),
                "modalidade_nome": item.get("modalidadeNome"),
                "situacao_compra_nome": item.get("situacaoCompraNome"),
                "data_abertura_proposta": item.get("dataAberturaProposta"),
                "data_encerramento_proposta": item.get("dataEncerramentoProposta"),
                "link_sistema_origem": item.get("linkSistemaOrigem"),
                "compatibilidade_mei": self._classificar_mei(item),
                "data_extracao": datetime.now(timezone.utc).isoformat(),
                "raw": item,
            }
            documentos.append(documento)

        return documentos

    def _extract_records(self, payload: dict[str, Any] | list[dict[str, Any]]) -> list[dict[str, Any]]:
        """Extrai a lista de registros do payload, independentemente da estrutura retornada."""
        if isinstance(payload, list):
            return payload

        if not isinstance(payload, dict):
            return []

        for chave in ("data", "items", "content"):
            valor = payload.get(chave)
            if isinstance(valor, list):
                return valor

        return []

    def _build_document_id(self, item: dict[str, Any]) -> str:
        """Gera um identificador único para o documento."""
        numero = str(item.get("numeroControlePNCP", "sem_numero"))
        abertura = str(item.get("dataAberturaProposta", "sem_data"))
        return f"{numero}_{abertura}"

    def _extract_uf(self, item: dict[str, Any]) -> str | None:
        """Extrai a UF do registro."""
        unidade = item.get("unidadeOrgao", {}) or {}
        endereco = unidade.get("endereco", {}) or {}
        return endereco.get("ufSigla") or endereco.get("ufNome")

    def _extract_municipio(self, item: dict[str, Any]) -> str | None:
        """Extrai o município do registro."""
        unidade = item.get("unidadeOrgao", {}) or {}
        endereco = unidade.get("endereco", {}) or {}
        return endereco.get("municipioNome")

    def _to_float(self, valor: Any) -> float | None:
        """Converte valores numéricos para float, quando possível."""
        if valor is None:
            return None

        try:
            return float(valor)
        except (TypeError, ValueError):
            return None

    def _classificar_mei(self, item: dict[str, Any]) -> str:
        """
        Classifica de forma simples a aderência da oportunidade a MEI.

        Regras usadas:
        - até 81 mil: alta
        - até 200 mil: média
        - acima disso: baixa
        - sem valor válido: indefinida
        """
        valor = self._to_float(item.get("valorTotalEstimado"))

        if valor is None:
            return "indefinida"
        if valor <= 81000:
            return "alta"
        if valor <= 200000:
            return "media"
        return "baixa"
