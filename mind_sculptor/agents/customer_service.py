"""
Customer Service Agent - Atendimento ao cliente
Especialista em gerenciar comunicação e suporte aos clientes
"""

from typing import Dict, List, Optional, Any
from datetime import datetime
from .base_agent import BaseAgent


class CustomerServiceAgent(BaseAgent):
    """
    Agente especializado em atendimento ao cliente
    - Resposta a mensagens
    - Suporte técnico
    - Gestão de reclamações
    - FAQ automatizado
    - Follow-up com clientes
    """
    
    agent_type = "customer_service"
    description = "Atendimento e suporte ao cliente"
    
    def __init__(self):
        super().__init__()
        self.specialties = [
            "message_response",
            "technical_support",
            "complaint_handling",
            "faq_management",
            "client_followup"
        ]
        self._conversation_history: Dict[str, List[Dict]] = {}
    
    def execute(self, task: str, client_id: str, **kwargs) -> Dict[str, Any]:
        """Executar tarefa de atendimento"""
        self._log_task_start(task, client_id)
        
        try:
            channel = kwargs.get('channel', 'email')
            priority = kwargs.get('priority', 'normal')
            customer_name = kwargs.get('customer_name', '')
            
            result = self._handle_customer_request(
                task, channel, priority, customer_name
            )
            
            self._log_task_complete(True)
            return {
                'success': True,
                'client_id': client_id,
                'response': result['response'],
                'suggested_actions': result.get('actions', []),
                'sentiment': result.get('sentiment', 'neutral'),
                'metadata': result.get('metadata', {})
            }
            
        except Exception as e:
            self._log_task_complete(False)
            return {'success': False, 'error': str(e), 'client_id': client_id}
    
    def _handle_customer_request(self, task: str, channel: str, 
                                 priority: str, customer_name: str) -> Dict:
        """Processar solicitação do cliente"""
        
        # Analisar sentimento
        sentiment = self._analyze_sentiment(task)
        
        # Categorizar solicitação
        category = self._categorize_request(task)
        
        # Gerar resposta apropriada
        response = self._generate_response(
            task, category, sentiment, channel, customer_name
        )
        
        # Sugerir ações
        actions = self._suggest_actions(category, sentiment)
        
        return {
            'response': response,
            'actions': actions,
            'sentiment': sentiment,
            'category': category,
            'metadata': {
                'channel': channel,
                'priority': priority,
                'timestamp': datetime.now().isoformat()
            }
        }
    
    def _analyze_sentiment(self, text: str) -> str:
        """Analisar sentimento da mensagem"""
        
        positive_words = ['bom', 'ótimo', 'excelente', 'parabéns', 'adorei', 'feliz']
        negative_words = ['ruim', 'péssimo', 'problema', 'erro', 'reclamação', 'insatisfeito']
        
        text_lower = text.lower()
        
        pos_count = sum(1 for word in positive_words if word in text_lower)
        neg_count = sum(1 for word in negative_words if word in text_lower)
        
        if pos_count > neg_count:
            return 'positive'
        elif neg_count > pos_count:
            return 'negative'
        else:
            return 'neutral'
    
    def _categorize_request(self, text: str) -> str:
        """Categorizar tipo de solicitação"""
        
        categories = {
            'support': ['ajuda', 'suporte', 'dúvida', 'como fazer', 'problema'],
            'sales': ['preço', 'orçamento', 'comprar', 'contratar', 'plano'],
            'feedback': ['elogio', 'crítica', 'sugestão', 'opinião'],
            'billing': ['pagamento', 'fatura', 'cobrança', 'boleto'],
            'technical': ['erro', 'bug', 'não funciona', 'técnico']
        }
        
        text_lower = text.lower()
        
        for category, keywords in categories.items():
            if any(keyword in text_lower for keyword in keywords):
                return category
        
        return 'general'
    
    def _generate_response(self, task: str, category: str, sentiment: str,
                          channel: str, customer_name: str) -> str:
        """Gerar resposta para o cliente"""
        
        greeting = self._get_greeting(channel, customer_name)
        
        templates = {
            'support': f"""{greeting}

Obrigado pelo contato. Entendemos sua dúvida sobre: "{task[:100]}"

Nossa equipe está analisando seu caso e retornaremos em até 24 horas úteis com uma solução completa.

Enquanto isso, você pode consultar nosso FAQ em [link].

Atenciosamente,
Equipe Mind Sculptor""",
            
            'sales': f"""{greeting}

Agradecemos seu interesse nos serviços da Mind Sculptor!

Para fornecer um orçamento personalizado, precisamos entender melhor suas necessidades. 

Podemos agendar uma reunião rápida de 15 minutos?

Ficamos no aguardo!
Equipe Mind Sculptor""",
            
            'feedback': f"""{greeting}

Muito obrigado por compartilhar seu feedback!

Sua opinião é extremamente valiosa para nós e nos ajuda a melhorar continuamente nossos serviços.

{self._get_feedback_acknowledgment(sentiment)}

Atenciosamente,
Equipe Mind Sculptor""",
            
            'billing': f"""{greeting}

Recebemos sua mensagem sobre questões de pagamento.

Para agilizar o atendimento, por favor nos envie:
- Número do contrato ou pedido
- Período de referência
- Detalhes da situação

Retornaremos em até 4 horas úteis.

Equipe Financeira - Mind Sculptor""",
            
            'technical': f"""{greeting}

Identificamos que você está enfrentando um problema técnico.

Já abrimos um chamado prioritário para nossa equipe técnica.

Número do protocolo: {self._generate_protocol()}

Retornaremos em até 2 horas com atualizações.

Equipe Técnica - Mind Sculptor""",
            
            'general': f"""{greeting}

Obrigado pelo seu contato!

Recebemos sua mensagem: "{task[:50]}..."

Um de nossos especialistas entrará em contato em breve.

Horário de atendimento: Seg-Sex, 9h às 18h

Equipe Mind Sculptor"""
        }
        
        return templates.get(category, templates['general'])
    
    def _get_greeting(self, channel: str, customer_name: str) -> str:
        """Obter saudação apropriada"""
        
        greetings = {
            'email': f"Prezado(a){' ' + customer_name if customer_name else ''},",
            'whatsapp': f"Olá{' ' + customer_name if customer_name else ''}! Tudo bem?",
            'chat': f"Oi{' ' + customer_name if customer_name else ''}, bem-vindo ao atendimento Mind Sculptor!",
            'phone': f"Bom dia/Boa tarde{' ' + customer_name if customer_name else ''},"
        }
        
        return greetings.get(channel, f"Olá{customer_name and ' ' + customer_name or ''},")
    
    def _get_feedback_acknowledgment(self, sentiment: str) -> str:
        """Obter reconhecimento baseado no sentimento"""
        
        acknowledgments = {
            'positive': "Ficamos muito felizes em saber que está satisfeito com nossos serviços!",
            'negative': "Lamentamos que sua experiência não tenha sido ideal. Gostaríamos de resolver isso o quanto antes.",
            'neutral': "Agradecemos suas observações e vamos considerá-las em nossas melhorias."
        }
        
        return acknowledgments.get(sentiment, acknowledgments['neutral'])
    
    def _generate_protocol(self) -> str:
        """Gerar número de protocolo"""
        import random
        timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
        random_code = random.randint(1000, 9999)
        return f"{timestamp}-{random_code}"
    
    def _suggest_actions(self, category: str, sentiment: str) -> List[Dict]:
        """Sugerir ações baseadas na categoria e sentimento"""
        
        actions = {
            'support': [
                {'action': 'create_ticket', 'priority': 'medium'},
                {'action': 'send_faq_link', 'auto': True}
            ],
            'sales': [
                {'action': 'schedule_meeting', 'priority': 'high'},
                {'action': 'send_proposal_template', 'auto': True}
            ],
            'technical': [
                {'action': 'create_urgent_ticket', 'priority': 'high'},
                {'action': 'notify_tech_team', 'auto': True}
            ],
            'billing': [
                {'action': 'forward_to_finance', 'priority': 'high'},
                {'action': 'request_documents', 'auto': True}
            ]
        }
        
        # Adicionar ação especial para sentimento negativo
        if sentiment == 'negative':
            actions.setdefault(category, []).append({
                'action': 'escalate_to_manager',
                'priority': 'urgent'
            })
        
        return actions.get(category, [{'action': 'manual_review', 'priority': 'normal'}])
    
    def add_to_conversation_history(self, client_id: str, 
                                    message: Dict) -> None:
        """Adicionar mensagem ao histórico da conversa"""
        
        if client_id not in self._conversation_history:
            self._conversation_history[client_id] = []
        
        self._conversation_history[client_id].append({
            'message': message,
            'timestamp': datetime.now().isoformat()
        })
        
        # Manter apenas últimas 50 mensagens
        if len(self._conversation_history[client_id]) > 50:
            self._conversation_history[client_id] = \
                self._conversation_history[client_id][-50:]
    
    def get_conversation_context(self, client_id: str) -> List[Dict]:
        """Obter contexto da conversa"""
        return self._conversation_history.get(client_id, [])
