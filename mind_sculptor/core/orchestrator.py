"""
Orchestrator - Orquestrador de agentes
Coordena a execução dos diferentes agentes especializados
"""

from typing import Dict, List, Optional, Any, Callable
from datetime import datetime
import asyncio


class AgentTask:
    """Tarefa para ser executada por um agente"""
    
    def __init__(self, agent_type: str, task: str, client_id: str, 
                 priority: int = 1, metadata: Optional[Dict] = None):
        self.agent_type = agent_type
        self.task = task
        self.client_id = client_id
        self.priority = priority
        self.metadata = metadata or {}
        self.created_at = datetime.now()
        self.status = "pending"
        self.result = None
    
    def __repr__(self):
        return f"AgentTask({self.agent_type}, {self.status})"


class Orchestrator:
    """
    Orquestra a execução de múltiplos agentes
    Gerencia filas de tarefas e coordenação entre agentes
    """
    
    def __init__(self):
        self._agents: Dict[str, Any] = {}
        self._task_queue: List[AgentTask] = []
        self._running_tasks: Dict[str, AgentTask] = {}
        self._completed_tasks: List[AgentTask] = []
    
    def register_agent(self, agent_type: str, agent_instance: Any) -> None:
        """Registrar um agente no orquestrador"""
        self._agents[agent_type] = agent_instance
    
    def get_agent(self, agent_type: str) -> Optional[Any]:
        """Obter instância de um agente"""
        return self._agents.get(agent_type)
    
    def list_agents(self) -> List[str]:
        """Listar todos os agentes registrados"""
        return list(self._agents.keys())
    
    def add_task(self, agent_type: str, task: str, client_id: str,
                 priority: int = 1, metadata: Optional[Dict] = None) -> AgentTask:
        """Adicionar tarefa à fila"""
        if agent_type not in self._agents:
            raise ValueError(f"Agente '{agent_type}' não registrado")
        
        agent_task = AgentTask(
            agent_type=agent_type,
            task=task,
            client_id=client_id,
            priority=priority,
            metadata=metadata
        )
        
        # Inserir na fila mantendo ordem de prioridade
        self._task_queue.append(agent_task)
        self._task_queue.sort(key=lambda x: (-x.priority, x.created_at))
        
        return agent_task
    
    async def execute_task(self, task: AgentTask) -> Any:
        """Executar uma tarefa específica"""
        agent = self._agents.get(task.agent_type)
        if not agent:
            raise ValueError(f"Agente '{task.agent_type}' não encontrado")
        
        task.status = "running"
        self._running_tasks[id(task)] = task
        
        try:
            # Verificar se o agente é async
            if asyncio.iscoroutinefunction(agent.execute):
                result = await agent.execute(task.task, task.client_id, **task.metadata)
            else:
                result = agent.execute(task.task, task.client_id, **task.metadata)
            
            task.result = result
            task.status = "completed"
            self._completed_tasks.append(task)
            return result
        except Exception as e:
            task.status = "failed"
            task.result = str(e)
            raise
        finally:
            if id(task) in self._running_tasks:
                del self._running_tasks[id(task)]
    
    async def process_queue(self, max_concurrent: int = 5) -> List[Any]:
        """Processar fila de tarefas com concorrência limitada"""
        tasks_to_run = self._task_queue[:max_concurrent]
        
        if not tasks_to_run:
            return []
        
        # Remover da fila
        self._task_queue = self._task_queue[max_concurrent:]
        
        # Executar em paralelo
        results = await asyncio.gather(
            *[self.execute_task(task) for task in tasks_to_run],
            return_exceptions=True
        )
        
        return results
    
    def get_task_status(self, client_id: Optional[str] = None) -> Dict[str, List[AgentTask]]:
        """Obter status das tarefas"""
        status = {
            "pending": [],
            "running": [],
            "completed": [],
            "failed": []
        }
        
        all_tasks = (
            self._task_queue + 
            list(self._running_tasks.values()) + 
            self._completed_tasks
        )
        
        for task in all_tasks:
            if client_id and task.client_id != client_id:
                continue
            status[task.status].append(task)
        
        return status
    
    def clear_completed(self, older_than_minutes: int = 60) -> int:
        """Limpar tarefas completadas antigas"""
        cutoff = datetime.now()
        initial_count = len(self._completed_tasks)
        
        self._completed_tasks = [
            task for task in self._completed_tasks
            if (cutoff - task.created_at).total_seconds() < older_than_minutes * 60
        ]
        
        return initial_count - len(self._completed_tasks)
