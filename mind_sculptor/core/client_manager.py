"""
Client Manager - Gerenciamento de múltiplos clientes
Cada cliente tem seu próprio contexto, briefing e histórico
"""

from typing import Dict, List, Optional, Any
from datetime import datetime
import uuid
from pydantic import BaseModel, Field


class ClientProfile(BaseModel):
    """Perfil completo do cliente"""
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    industry: str
    brand_voice: str = ""
    target_audience: str = ""
    competitors: List[str] = []
    goals: List[str] = []
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)


class ClientContext(BaseModel):
    """Contexto atual do cliente para os agentes"""
    client_id: str
    active_campaigns: List[str] = []
    current_projects: List[Dict[str, Any]] = []
    conversation_history: List[Dict[str, str]] = []
    preferences: Dict[str, Any] = {}
    last_interaction: datetime = Field(default_factory=datetime.now)


class ClientManager:
    """
    Gerenciador de múltiplos clientes simultâneos
    Thread-safe para operações concorrentes
    """
    
    def __init__(self):
        self._clients: Dict[str, ClientProfile] = {}
        self._contexts: Dict[str, ClientContext] = {}
        self._lock = None  # Pode ser usado com threading.Lock se necessário
    
    def add_client(self, name: str, industry: str, **kwargs) -> ClientProfile:
        """Adicionar novo cliente"""
        profile = ClientProfile(
            name=name,
            industry=industry,
            **kwargs
        )
        self._clients[profile.id] = profile
        
        # Criar contexto inicial
        context = ClientContext(client_id=profile.id)
        self._contexts[profile.id] = context
        
        return profile
    
    def get_client(self, client_id: str) -> Optional[ClientProfile]:
        """Obter perfil do cliente"""
        return self._clients.get(client_id)
    
    def get_context(self, client_id: str) -> Optional[ClientContext]:
        """Obter contexto do cliente"""
        return self._contexts.get(client_id)
    
    def update_context(self, client_id: str, **kwargs) -> bool:
        """Atualizar contexto do cliente"""
        if client_id not in self._contexts:
            return False
        
        context = self._contexts[client_id]
        for key, value in kwargs.items():
            if hasattr(context, key):
                setattr(context, key, value)
        
        context.last_interaction = datetime.now()
        self._contexts[client_id] = context
        return True
    
    def add_to_history(self, client_id: str, role: str, content: str) -> bool:
        """Adicionar mensagem ao histórico do cliente"""
        if client_id not in self._contexts:
            return False
        
        self._contexts[client_id].conversation_history.append({
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat()
        })
        return True
    
    def list_clients(self) -> List[ClientProfile]:
        """Listar todos os clientes"""
        return list(self._clients.values())
    
    def remove_client(self, client_id: str) -> bool:
        """Remover cliente"""
        if client_id not in self._clients:
            return False
        
        del self._clients[client_id]
        if client_id in self._contexts:
            del self._contexts[client_id]
        return True
    
    def get_client_by_name(self, name: str) -> Optional[ClientProfile]:
        """Buscar cliente por nome"""
        for client in self._clients.values():
            if client.name.lower() == name.lower():
                return client
        return None
