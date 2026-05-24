"""
Agency - Classe principal da agência
Integra todos os componentes e fornece interface unificada
"""

from typing import Dict, List, Optional, Any
from datetime import datetime

from .client_manager import ClientManager, ClientProfile
from .orchestrator import Orchestrator


class Agency:
    """
    Agência Mind Sculptor - Sistema completo de automação
    Gerencia múltiplos clientes e coordena todos os agentes
    """
    
    def __init__(self, name: str = "Mind Sculptor"):
        self.name = name
        self.created_at = datetime.now()
        
        # Componentes principais
        self.client_manager = ClientManager()
        self.orchestrator = Orchestrator()
        
        # Agentes (serão inicializados conforme necessário)
        self._agents_initialized = False
    
    def initialize_agents(self) -> None:
        """Inicializar e registrar todos os agentes"""
        if self._agents_initialized:
            return
        
        from ..agents import (
            CopywriterAgent,
            GraphicDesignerAgent,
            VideoEditorAgent,
            LeadProspectorAgent,
            CustomerServiceAgent,
            TrafficManagerAgent,
            WebDeveloperAgent,
            ProgrammerAgent,
            BrandingAnalystAgent
        )
        
        # Registrar todos os agentes
        agents = [
            ("copywriter", CopywriterAgent()),
            ("graphic_designer", GraphicDesignerAgent()),
            ("video_editor", VideoEditorAgent()),
            ("lead_prospector", LeadProspectorAgent()),
            ("customer_service", CustomerServiceAgent()),
            ("traffic_manager", TrafficManagerAgent()),
            ("web_developer", WebDeveloperAgent()),
            ("programmer", ProgrammerAgent()),
            ("branding_analyst", BrandingAnalystAgent()),
        ]
        
        for agent_type, agent_instance in agents:
            self.orchestrator.register_agent(agent_type, agent_instance)
        
        self._agents_initialized = True
    
    def add_client(self, name: str, industry: str, **kwargs) -> ClientProfile:
        """Adicionar novo cliente à agência"""
        profile = self.client_manager.add_client(name, industry, **kwargs)
        print(f"Cliente '{name}' adicionado com ID: {profile.id}")
        return profile
    
    def get_client(self, client_id: str) -> Optional[ClientProfile]:
        """Obter informações de um cliente"""
        return self.client_manager.get_client(client_id)
    
    def list_clients(self) -> List[ClientProfile]:
        """Listar todos os clientes"""
        return self.client_manager.list_clients()
    
    def request_task(self, agent_type: str, task: str, client_id: str,
                     priority: int = 1, **metadata) -> Any:
        """Solicitar tarefa a um agente específico"""
        if not self._agents_initialized:
            self.initialize_agents()
        
        # Adicionar tarefa à fila
        agent_task = self.orchestrator.add_task(
            agent_type=agent_type,
            task=task,
            client_id=client_id,
            priority=priority,
            metadata=metadata
        )
        
        return agent_task
    
    async def execute_task(self, agent_type: str, task: str, client_id: str,
                           **metadata) -> Any:
        """Executar tarefa imediatamente"""
        if not self._agents_initialized:
            self.initialize_agents()
        
        from .orchestrator import AgentTask
        
        agent_task = AgentTask(
            agent_type=agent_type,
            task=task,
            client_id=client_id,
            metadata=metadata
        )
        
        return await self.orchestrator.execute_task(agent_task)
    
    def run_campaign(self, client_id: str, campaign_type: str, 
                     **kwargs) -> Dict[str, Any]:
        """
        Executar campanha completa para um cliente
        Tipos: social_media, google_ads, meta_ads, branding, web_launch
        """
        if not self._agents_initialized:
            self.initialize_agents()
        
        results = {}
        
        # Validar cliente
        client = self.client_manager.get_client(client_id)
        if not client:
            raise ValueError(f"Cliente '{client_id}' não encontrado")
        
        if campaign_type == "social_media":
            results = self._run_social_media_campaign(client_id, **kwargs)
        elif campaign_type == "google_ads":
            results = self._run_google_ads_campaign(client_id, **kwargs)
        elif campaign_type == "meta_ads":
            results = self._run_meta_ads_campaign(client_id, **kwargs)
        elif campaign_type == "branding":
            results = self._run_branding_campaign(client_id, **kwargs)
        elif campaign_type == "web_launch":
            results = self._run_web_launch_campaign(client_id, **kwargs)
        else:
            raise ValueError(f"Tipo de campanha desconhecido: {campaign_type}")
        
        return results
    
    def _run_social_media_campaign(self, client_id: str, **kwargs) -> Dict:
        """Campanha de redes sociais"""
        posts = kwargs.get('posts', 5)
        platforms = kwargs.get('platforms', ['instagram', 'facebook', 'linkedin'])
        
        results = {
            'copywriting': [],
            'design': [],
            'scheduled': []
        }
        
        # Gerar copy para posts
        for i in range(posts):
            copy_task = self.request_task(
                "copywriter",
                f"Crie um post para rede social sobre {kwargs.get('topic', 'produto/serviço')}",
                client_id,
                platform=platforms[0],
                post_number=i+1
            )
            results['copywriting'].append(copy_task)
        
        # Gerar designs
        for i in range(posts):
            design_task = self.request_task(
                "graphic_designer",
                f"Crie imagem para post {i+1} de {posts}",
                client_id,
                style=kwargs.get('style', 'modern')
            )
            results['design'].append(design_task)
        
        return results
    
    def _run_google_ads_campaign(self, client_id: str, **kwargs) -> Dict:
        """Campanha Google Ads"""
        return {
            'status': 'queued',
            'agent': 'traffic_manager',
            'type': 'google_ads',
            'client_id': client_id
        }
    
    def _run_meta_ads_campaign(self, client_id: str, **kwargs) -> Dict:
        """Campanha Meta Ads"""
        return {
            'status': 'queued',
            'agent': 'traffic_manager',
            'type': 'meta_ads',
            'client_id': client_id
        }
    
    def _run_branding_campaign(self, client_id: str, **kwargs) -> Dict:
        """Campanha de branding"""
        briefing_task = self.request_task(
            "branding_analyst",
            "Criar análise completa de branding",
            client_id,
            include_competitors=True
        )
        
        return {
            'status': 'queued',
            'briefing': briefing_task
        }
    
    def _run_web_launch_campaign(self, client_id: str, **kwargs) -> Dict:
        """Lançamento de website"""
        return {
            'status': 'queued',
            'agents': ['web_developer', 'graphic_designer', 'copywriter'],
            'client_id': client_id
        }
    
    def get_status(self) -> Dict[str, Any]:
        """Obter status geral da agência"""
        clients = self.list_clients()
        agents = self.orchestrator.list_agents()
        tasks = self.orchestrator.get_task_status()
        
        return {
            'agency_name': self.name,
            'total_clients': len(clients),
            'active_agents': len(agents),
            'pending_tasks': len(tasks['pending']),
            'running_tasks': len(tasks['running']),
            'completed_tasks': len(tasks['completed']),
            'failed_tasks': len(tasks['failed'])
        }
    
    def __repr__(self):
        return f"Agency('{self.name}', clients={len(self.list_clients())})"
