"""
Lead Prospector Agent - Prospecção de leads
Especialista em identificar e qualificar potenciais clientes
"""

from typing import Dict, List, Optional, Any
from .base_agent import BaseAgent


class LeadProspectorAgent(BaseAgent):
    """
    Agente especializado em prospecção de leads
    - Identificação de potenciais clientes
    - Qualificação de leads
    - Pesquisa de mercado
    - Análise de concorrência
    """
    
    agent_type = "lead_prospector"
    description = "Prospecção e qualificação de leads"
    
    def __init__(self):
        super().__init__()
        self.specialties = [
            "lead_identification",
            "lead_qualification",
            "market_research",
            "competitor_analysis",
            "outreach_strategy"
        ]
    
    def execute(self, task: str, client_id: str, **kwargs) -> Dict[str, Any]:
        """Executar tarefa de prospecção"""
        self._log_task_start(task, client_id)
        
        try:
            industry = kwargs.get('industry', 'general')
            company_size = kwargs.get('company_size', 'all')
            location = kwargs.get('location', 'Brazil')
            
            result = self._generate_lead_strategy(task, industry, company_size, location)
            
            self._log_task_complete(True)
            return {
                'success': True,
                'client_id': client_id,
                'strategy': result['strategy'],
                'lead_criteria': result.get('criteria', {}),
                'outreach_templates': result.get('templates', []),
                'metadata': result.get('metadata', {})
            }
            
        except Exception as e:
            self._log_task_complete(False)
            return {'success': False, 'error': str(e), 'client_id': client_id}
    
    def _generate_lead_strategy(self, task: str, industry: str, 
                                company_size: str, location: str) -> Dict:
        """Gerar estratégia de prospecção"""
        
        strategy = {
            'target_industry': industry,
            'company_size_focus': company_size,
            'geographic_focus': location,
            'channels': self._identify_channels(industry),
            'qualification_criteria': self._define_qualification_criteria(),
            'volume_targets': self._set_volume_targets(company_size)
        }
        
        criteria = {
            'BANT': {
                'Budget': 'Orçamento disponível para marketing',
                'Authority': 'Tomador de decisão',
                'Need': 'Necessidade clara de marketing digital',
                'Timeline': 'Prazo para implementação'
            },
            'additional': [
                'Presença digital atual',
                'Concorrência ativa',
                'Growth stage da empresa'
            ]
        }
        
        templates = self._generate_outreach_templates(task, industry)
        
        return {
            'strategy': strategy,
            'criteria': criteria,
            'templates': templates,
            'metadata': {'industry': industry, 'location': location}
        }
    
    def _identify_channels(self, industry: str) -> List[Dict]:
        """Identificar canais de prospecção"""
        
        channels = {
            'tech': [
                {'name': 'LinkedIn', 'priority': 'high', 'approach': 'InMail + conexão'},
                {'name': 'Email', 'priority': 'high', 'approach': 'Cold email personalizado'},
                {'name': 'Events', 'priority': 'medium', 'approach': 'Networking em eventos'}
            ],
            'retail': [
                {'name': 'Instagram', 'priority': 'high', 'approach': 'DM + engajamento'},
                {'name': 'Email', 'priority': 'medium', 'approach': 'Sequência de emails'},
                {'name': 'Phone', 'priority': 'medium', 'approach': 'Cold call'}
            ],
            'services': [
                {'name': 'LinkedIn', 'priority': 'high', 'approach': 'Content + outreach'},
                {'name': 'Referrals', 'priority': 'high', 'approach': 'Programa de indicações'},
                {'name': 'Email', 'priority': 'medium', 'approach': 'Newsletter + CTA'}
            ]
        }
        
        return channels.get(industry.lower(), [
            {'name': 'LinkedIn', 'priority': 'high', 'approach': 'Outreach geral'},
            {'name': 'Email', 'priority': 'medium', 'approach': 'Campanha de emails'}
        ])
    
    def _define_qualification_criteria(self) -> Dict:
        """Definir critérios de qualificação"""
        
        return {
            'score_ranges': {
                'hot_lead': '80-100 pontos',
                'warm_lead': '60-79 pontos',
                'cold_lead': '40-59 pontos',
                'unqualified': '0-39 pontos'
            },
            'scoring_factors': {
                'budget_confirmed': 25,
                'decision_maker': 25,
                'urgent_need': 20,
                'timeline_defined': 15,
                'company_size_match': 10,
                'engagement_level': 5
            }
        }
    
    def _set_volume_targets(self, company_size: str) -> Dict:
        """Definir metas de volume"""
        
        targets = {
            'small': {'daily_outreach': 50, 'weekly_goal': 250, 'conversion_target': '5%'},
            'medium': {'daily_outreach': 30, 'weekly_goal': 150, 'conversion_target': '8%'},
            'enterprise': {'daily_outreach': 10, 'weekly_goal': 50, 'conversion_target': '15%'}
        }
        
        return targets.get(company_size.lower(), targets['medium'])
    
    def _generate_outreach_templates(self, task: str, industry: str) -> List[Dict]:
        """Gerar templates de abordagem"""
        
        templates = [
            {
                'channel': 'email',
                'type': 'initial_contact',
                'subject': f'Oportunidade para {industry}',
                'body': f"""Olá,

Vi que sua empresa atua no setor de {industry} e tenho uma proposta que pode acelerar seus resultados.

A Mind Sculptor já ajudou empresas similares a aumentarem em até 3x seu ROI em marketing.

Podemos conversar 15 minutos essa semana?

Atenciosamente,
Equipe Mind Sculptor"""
            },
            {
                'channel': 'linkedin',
                'type': 'connection_request',
                'message': f"Olá! Vi seu perfil e fiquei impressionado com seu trabalho em {industry}. Adoraria conectar!"
            },
            {
                'channel': 'linkedin',
                'type': 'follow_up',
                'message': "Obrigado pela conexão! Trabalhamos com soluções de marketing que têm gerado ótimos resultados para empresas do seu setor. Topa uma conversa rápida?"
            }
        ]
        
        return templates
    
    def analyze_lead(self, lead_data: Dict) -> Dict[str, Any]:
        """Analisar e pontuar um lead específico"""
        
        score = 0
        
        if lead_data.get('budget_confirmed'):
            score += 25
        if lead_data.get('is_decision_maker'):
            score += 25
        if lead_data.get('urgent_need'):
            score += 20
        if lead_data.get('timeline'):
            score += 15
        if lead_data.get('company_size_match'):
            score += 10
        if lead_data.get('engagement_score', 0) > 50:
            score += 5
        
        qualification = 'cold_lead'
        if score >= 80:
            qualification = 'hot_lead'
        elif score >= 60:
            qualification = 'warm_lead'
        elif score >= 40:
            qualification = 'cold_lead'
        
        return {
            'score': score,
            'qualification': qualification,
            'next_action': self._recommend_next_action(qualification),
            'lead_data': lead_data
        }
    
    def _recommend_next_action(self, qualification: str) -> str:
        """Recomendar próxima ação baseada na qualificação"""
        
        actions = {
            'hot_lead': 'Agendar reunião imediatamente (24-48h)',
            'warm_lead': 'Nutrir com conteúdo + follow-up em 3-5 dias',
            'cold_lead': 'Adicionar à sequência de nutrição (newsletter)',
            'unqualified': 'Arquivar ou remover da lista'
        }
        
        return actions.get(qualification, 'Avaliar manualmente')
