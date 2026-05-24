"""
Copywriter Agent - Criação de texto e copy para marketing
Especialista em criar textos persuasivos para imagens, posts e campanhas
"""

from typing import Dict, List, Optional, Any
from .base_agent import BaseAgent


class CopywriterAgent(BaseAgent):
    """
    Agente especializado em criação de copy para marketing digital
    - Textos para imagens de redes sociais
    - Legendas para posts
    - Headlines e chamadas para ação
    - Roteiros para vídeos
    - Email marketing
    """
    
    agent_type = "copywriter"
    description = "Criador de textos e copy para marketing digital"
    
    def __init__(self):
        super().__init__()
        self.specialties = [
            "social_media_copy",
            "ad_copy",
            "email_marketing",
            "video_scripts",
            "blog_posts",
            "product_descriptions"
        ]
    
    def execute(self, task: str, client_id: str, **kwargs) -> Dict[str, Any]:
        """
        Executar tarefa de copywriting
        
        Args:
            task: Descrição do que precisa ser criado
            client_id: ID do cliente
            **kwargs: Parâmetros como platform, tone, length, etc.
            
        Returns:
            Dicionário com o copy gerado e metadados
        """
        self._log_task_start(task, client_id)
        
        try:
            platform = kwargs.get('platform', 'instagram')
            tone = kwargs.get('tone', 'professional')
            length = kwargs.get('length', 'medium')
            post_number = kwargs.get('post_number', 1)
            
            # Gerar copy baseado no tipo de plataforma
            if platform in ['instagram', 'facebook', 'linkedin']:
                result = self._create_social_media_copy(
                    task, platform, tone, length, post_number
                )
            elif platform in ['google_ads', 'meta_ads']:
                result = self._create_ad_copy(task, platform, tone)
            elif platform == 'email':
                result = self._create_email_copy(task, tone, length)
            else:
                result = self._create_general_copy(task, tone, length)
            
            self._log_task_complete(True)
            return {
                'success': True,
                'client_id': client_id,
                'platform': platform,
                'copy': result['copy'],
                'variations': result.get('variations', []),
                'hashtags': result.get('hashtags', []),
                'metadata': result.get('metadata', {})
            }
            
        except Exception as e:
            self._log_task_complete(False)
            return {
                'success': False,
                'error': str(e),
                'client_id': client_id
            }
    
    def _create_social_media_copy(self, task: str, platform: str, 
                                   tone: str, length: str, post_num: int) -> Dict:
        """Criar copy para redes sociais"""
        
        # Templates base para diferentes plataformas
        templates = {
            'instagram': {
                'short': "🎯 {hook}\n\n{body}\n\n{cta}",
                'medium': "✨ {hook}\n\n{body}\n\n💡 {value_proposition}\n\n{cta}\n\n{hashtags}",
                'long': "🔥 {hook}\n\n{story}\n\n✅ {benefits}\n\n💬 {cta}\n\n{hashtags}"
            },
            'facebook': {
                'short': "{hook}\n\n{body}\n\n{cta}",
                'medium': "{hook}\n\n{body}\n\n👉 {cta}",
                'long': "{hook}\n\n{story}\n\n{proof}\n\n{cta}"
            },
            'linkedin': {
                'short': "{hook}\n\n{insight}\n\n{cta}",
                'medium': "{hook}\n\n{content}\n\n💼 {professional_cta}",
                'long': "{hook}\n\n{story}\n\n{lessons}\n\n{discussion_cta}"
            }
        }
        
        # Gerar conteúdo baseado na tarefa
        copy_content = self._generate_copy_content(task, tone, platform)
        
        template = templates.get(platform, templates['instagram'])[length]
        
        copy = template.format(
            hook=copy_content.get('hook', 'Descubra algo incrível hoje!'),
            body=copy_content.get('body', ''),
            story=copy_content.get('story', ''),
            value_proposition=copy_content.get('value_prop', ''),
            benefits=copy_content.get('benefits', ''),
            cta=copy_content.get('cta', 'Saiba mais!'),
            hashtags=copy_content.get('hashtags', ''),
            insight=copy_content.get('insight', ''),
            proof=copy_content.get('proof', ''),
            professional_cta=copy_content.get('pro_cta', 'Conecte-se conosco!'),
            lessons=copy_content.get('lessons', ''),
            discussion_cta=copy_content.get('discuss_cta', 'Compartilhe sua opinião!')
        )
        
        return {
            'copy': copy,
            'variations': [
                self._create_variation(copy_content, i) for i in range(2)
            ],
            'hashtags': copy_content.get('hashtags_list', []),
            'metadata': {
                'platform': platform,
                'tone': tone,
                'length': length,
                'post_number': post_num
            }
        }
    
    def _create_ad_copy(self, task: str, platform: str, tone: str) -> Dict:
        """Criar copy para anúncios pagos"""
        
        ad_formats = {
            'google_ads': {
                'headlines': self._generate_headlines(task, 3),
                'descriptions': self._generate_descriptions(task, 2),
                'extensions': self._generate_extensions(task)
            },
            'meta_ads': {
                'primary_text': self._generate_primary_text(task, tone),
                'headline': self._generate_headline(task),
                'description': self._generate_description(task),
                'cta': self._suggest_cta(task)
            }
        }
        
        return {
            'copy': ad_formats.get(platform, {}),
            'metadata': {'platform': platform, 'tone': tone}
        }
    
    def _create_email_copy(self, task: str, tone: str, length: str) -> Dict:
        """Criar copy para email marketing"""
        
        return {
            'copy': {
                'subject': self._generate_subject_line(task, tone),
                'preview': self._generate_preview_text(task),
                'body': self._generate_email_body(task, tone, length),
                'cta': self._suggest_cta(task)
            },
            'metadata': {'tone': tone, 'length': length}
        }
    
    def _create_general_copy(self, task: str, tone: str, length: str) -> Dict:
        """Criar copy genérico"""
        
        content = self._generate_copy_content(task, tone, 'general')
        
        return {
            'copy': content.get('body', ''),
            'variations': [],
            'hashtags': [],
            'metadata': {'tone': tone, 'length': length}
        }
    
    def _generate_copy_content(self, task: str, tone: str, platform: str) -> Dict:
        """Gerar conteúdo base para copy"""
        # Em produção, isso usaria um LLM
        # Aqui criamos conteúdo simulado baseado na tarefa
        
        hooks = [
            f"Você sabia que {task.lower()} pode transformar seu negócio?",
            f"Descubra o segredo por trás de {task.lower()}",
            f"{task} nunca foi tão importante!",
            f"Está pronto para revolucionar {task.lower()}?"
        ]
        
        hashtags_map = {
            'marketing': ['#marketing', '#digital', '#business', '#growth'],
            'produto': ['#produto', '#inovacao', '#qualidade', '#sucesso'],
            'servico': ['#servico', '#excelencia', '#profissional', '#resultado']
        }
        
        # Selecionar hashtags baseado na tarefa
        selected_hashtags = []
        for keyword, tags in hashtags_map.items():
            if keyword in task.lower():
                selected_hashtags.extend(tags[:3])
        
        if not selected_hashtags:
            selected_hashtags = ['#mindsculptor', '#marketing', '#digital']
        
        return {
            'hook': hooks[hash(task) % len(hooks)],
            'body': f"Conteúdo envolvente sobre {task}. Nossa abordagem única garante resultados excepcionais.",
            'story': f"História inspiradora relacionada a {task}...",
            'value_prop': f"Valor único: transformamos {task} em resultados reais",
            'benefits': "• Benefício 1\n• Benefício 2\n• Benefício 3",
            'cta': "Clique no link da bio ou envie uma mensagem!",
            'hashtags': ' '.join(selected_hashtags[:5]),
            'hashtags_list': selected_hashtags[:10]
        }
    
    def _generate_headlines(self, task: str, count: int) -> List[str]:
        """Gerar headlines para Google Ads"""
        base = task.split()[:3]
        return [
            f"{task[:30]} - Saiba Mais",
            f"Melhor {task[:25]} Aqui",
            f"Oferta Especial: {task[:28]}"
        ][:count]
    
    def _generate_descriptions(self, task: str, count: int) -> List[str]:
        """Gerar descrições para Google Ads"""
        return [
            f"Descubra soluções incríveis para {task}. Resultados garantidos.",
            f"Especialistas em {task}. Entre em contato hoje mesmo!"
        ][:count]
    
    def _generate_extensions(self, task: str) -> List[str]:
        """Gerar extensões de anúncio"""
        return [
            "Ligue agora",
            "Visite nosso site",
            "Solicite orçamento"
        ]
    
    def _generate_primary_text(self, task: str, tone: str) -> str:
        """Gerar texto principal para Meta Ads"""
        return f"🚀 Transforme seus resultados com {task}!\n\nSoluções personalizadas para seu negócio.\n\n👉 Clique e saiba mais!"
    
    def _generate_headline(self, task: str) -> str:
        """Gerar headline curta"""
        return f"{task[:40]} - Comece Agora"
    
    def _generate_description(self, task: str) -> str:
        """Gerar descrição curta"""
        return "Resultados comprovados"
    
    def _suggest_cta(self, task: str) -> str:
        """Sugerir Call-to-Action"""
        ctas = [
            "Saiba Mais",
            "Comece Agora",
            "Fale Conosco",
            "Solicite Orçamento",
            "Baixe Grátis"
        ]
        return ctas[hash(task) % len(ctas)]
    
    def _generate_subject_line(self, task: str, tone: str) -> str:
        """Gerar assunto de email"""
        subjects = [
            f"🎯 Descubra como {task} pode mudar seu jogo",
            f"Convite especial: {task}",
            f"[Importante] Novidades sobre {task}",
            f"Você precisa ver isso: {task}"
        ]
        return subjects[hash(task) % len(subjects)]
    
    def _generate_preview_text(self, task: str) -> str:
        """Gerar texto de preview do email"""
        return f"Conteúdo exclusivo sobre {task} esperando por você..."
    
    def _generate_email_body(self, task: str, tone: str, length: str) -> str:
        """Gerar corpo de email"""
        return f"""Olá,

Temos novidades incríveis sobre {task} para compartilhar com você!

[Conteúdo principal aqui...]

Atenciosamente,
Equipe Mind Sculptor"""
    
    def _create_variation(self, content: Dict, variation_num: int) -> str:
        """Criar variação do copy"""
        base_copy = content.get('body', '')
        variations = [
            base_copy.replace("incríveis", "extraordinárias"),
            base_copy.replace("únicos", "exclusivos"),
            base_copy.replace("resultados", "conquistas")
        ]
        return variations[variation_num % len(variations)]
