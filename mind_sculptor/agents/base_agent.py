"""
Base Agent - Classe base para todos os agentes
Define interface comum e funcionalidades compartilhadas
"""

from typing import Dict, List, Optional, Any
from abc import ABC, abstractmethod
from datetime import datetime


class BaseAgent(ABC):
    """
    Classe base abstrata para todos os agentes da Mind Sculptor
    Cada agente especializado deve herdar desta classe
    """
    
    agent_type: str = "base"
    description: str = "Agente base"
    
    def __init__(self):
        self.created_at = datetime.now()
        self.tasks_completed = 0
        self.tasks_failed = 0
        self._client_context: Optional[Dict] = None
    
    def set_client_context(self, client_id: str, context: Dict) -> None:
        """Definir contexto do cliente atual"""
        self._client_context = {
            'client_id': client_id,
            **context
        }
    
    def get_client_context(self) -> Optional[Dict]:
        """Obter contexto do cliente atual"""
        return self._client_context
    
    @abstractmethod
    def execute(self, task: str, client_id: str, **kwargs) -> Any:
        """
        Executar tarefa do agente
        
        Args:
            task: Descrição da tarefa
            client_id: ID do cliente
            **kwargs: Parâmetros adicionais
            
        Returns:
            Resultado da execução
        """
        pass
    
    def _log_task_start(self, task: str, client_id: str) -> None:
        """Log de início de tarefa"""
        print(f"[{self.agent_type}] Iniciando tarefa para {client_id}: {task[:50]}...")
    
    def _log_task_complete(self, success: bool) -> None:
        """Log de conclusão de tarefa"""
        if success:
            self.tasks_completed += 1
            print(f"[{self.agent_type}] Tarefa completada com sucesso")
        else:
            self.tasks_failed += 1
            print(f"[{self.agent_type}] Tarefa falhou")
    
    def get_stats(self) -> Dict[str, Any]:
        """Obter estatísticas do agente"""
        return {
            'agent_type': self.agent_type,
            'description': self.description,
            'tasks_completed': self.tasks_completed,
            'tasks_failed': self.tasks_failed,
            'created_at': self.created_at.isoformat()
        }
    
    def _build_prompt(self, task: str, client_info: Optional[Dict] = None) -> str:
        """Construir prompt base para LLM"""
        prompt = f"""Você é um especialista em {self.agent_type.replace('_', ' ')} da agência Mind Sculptor.

Tarefa: {task}

"""
        if client_info:
            prompt += f"""
Informações do Cliente:
- Nome: {client_info.get('name', 'N/A')}
- Indústria: {client_info.get('industry', 'N/A')}
- Público-alvo: {client_info.get('target_audience', 'N/A')}
- Tom de voz: {client_info.get('brand_voice', 'N/A')}

"""
        
        prompt += """
Forneça uma resposta profissional, criativa e adequada ao contexto de marketing digital.
Seja específico e prático em suas recomendações.
"""
        
        return prompt
    
    def __repr__(self):
        return f"{self.__class__.__name__}(completed={self.tasks_completed}, failed={self.tasks_failed})"
