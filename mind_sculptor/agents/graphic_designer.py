"""
Graphic Designer Agent - Criação de conteúdo visual
Especialista em criar posts, imagens e designs para redes sociais
"""

from typing import Dict, List, Optional, Any
from .base_agent import BaseAgent


class GraphicDesignerAgent(BaseAgent):
    """
    Agente especializado em design gráfico para marketing digital
    - Posts para redes sociais
    - Banners e anúncios visuais
    - Identidade visual
    - Mockups e apresentações
    """
    
    agent_type = "graphic_designer"
    description = "Criador de posts e conteúdo visual para marketing"
    
    def __init__(self):
        super().__init__()
        self.specialties = [
            "social_media_posts",
            "ad_creatives",
            "brand_identity",
            "infographics",
            "presentations"
        ]
    
    def execute(self, task: str, client_id: str, **kwargs) -> Dict[str, Any]:
        """
        Executar tarefa de design gráfico
        
        Args:
            task: Descrição do que precisa ser criado
            client_id: ID do cliente
            **kwargs: Parâmetros como style, format, platform, etc.
            
        Returns:
            Dicionário com especificações do design e/ou imagem gerada
        """
        self._log_task_start(task, client_id)
        
        try:
            style = kwargs.get('style', 'modern')
            format_type = kwargs.get('format', 'square')
            platform = kwargs.get('platform', 'instagram')
            colors = kwargs.get('colors', [])
            
            # Gerar design baseado no tipo
            if platform in ['instagram', 'facebook', 'linkedin']:
                result = self._create_social_post(
                    task, platform, style, format_type, colors
                )
            elif platform in ['google_ads', 'meta_ads']:
                result = self._create_ad_creative(task, platform, style, colors)
            else:
                result = self._create_general_design(task, style, format_type)
            
            self._log_task_complete(True)
            return {
                'success': True,
                'client_id': client_id,
                'design_specs': result['specs'],
                'prompt': result.get('prompt', ''),
                'variations': result.get('variations', []),
                'metadata': result.get('metadata', {})
            }
            
        except Exception as e:
            self._log_task_complete(False)
            return {
                'success': False,
                'error': str(e),
                'client_id': client_id
            }
    
    def _create_social_post(self, task: str, platform: str, style: str,
                            format_type: str, colors: List[str]) -> Dict:
        """Criar post para rede social"""
        
        # Dimensões por plataforma
        dimensions = {
            'instagram': {
                'square': (1080, 1080),
                'portrait': (1080, 1350),
                'landscape': (1080, 566),
                'story': (1080, 1920)
            },
            'facebook': {
                'square': (1200, 1200),
                'landscape': (1200, 628),
                'story': (1080, 1920)
            },
            'linkedin': {
                'square': (1200, 1200),
                'landscape': (1200, 627),
                'portrait': (1080, 1350)
            }
        }
        
        # Estilos de design
        styles = {
            'modern': {
                'description': 'Design limpo e minimalista com tipografia moderna',
                'elements': ['geometric_shapes', 'bold_typography', 'white_space']
            },
            'bold': {
                'description': 'Cores vibrantes e elementos impactantes',
                'elements': ['bright_colors', 'large_text', 'dynamic_layout']
            },
            'elegant': {
                'description': 'Design sofisticado e refinado',
                'elements': ['serif_fonts', 'muted_colors', 'refined_details']
            },
            'playful': {
                'description': 'Visual divertido e descontraído',
                'elements': ['illustrations', 'rounded_shapes', 'colorful_palette']
            }
        }
        
        selected_style = styles.get(style, styles['modern'])
        selected_dims = dimensions.get(platform, dimensions['instagram']).get(
            format_type, (1080, 1080)
        )
        
        # Criar prompt para geração de imagem
        prompt = self._build_image_prompt(task, selected_style, platform, colors)
        
        specs = {
            'platform': platform,
            'format': format_type,
            'dimensions': {
                'width': selected_dims[0],
                'height': selected_dims[1]
            },
            'style': style,
            'style_description': selected_style['description'],
            'elements': selected_style['elements'],
            'recommended_colors': colors or self._suggest_colors(style),
            'layout_suggestions': self._suggest_layout(task, platform)
        }
        
        return {
            'specs': specs,
            'prompt': prompt,
            'variations': [
                self._create_design_variation(prompt, i) for i in range(2)
            ],
            'metadata': {
                'task': task,
                'platform': platform,
                'style': style
            }
        }
    
    def _create_ad_creative(self, task: str, platform: str, 
                           style: str, colors: List[str]) -> Dict:
        """Criar criativo para anúncio"""
        
        ad_specs = {
            'google_ads': {
                'display': {'width': 300, 'height': 250},
                'leaderboard': {'width': 728, 'height': 90},
                'mobile_banner': {'width': 320, 'height': 50}
            },
            'meta_ads': {
                'feed': {'width': 1080, 'height': 1080},
                'story': {'width': 1080, 'height': 1920},
                'reels': {'width': 1080, 'height': 1920}
            }
        }
        
        specs = {
            'platform': platform,
            'type': 'ad_creative',
            'available_formats': ad_specs.get(platform, {}),
            'style': style,
            'colors': colors or self._suggest_colors(style),
            'cta_placement': 'bottom_right',
            'text_overlay_limit': '20%'
        }
        
        prompt = f"Crie um anúncio profissional para {platform} sobre: {task}. " \
                 f"Estilo: {style}. Inclua espaço para CTA claro."
        
        return {
            'specs': specs,
            'prompt': prompt,
            'metadata': {'platform': platform, 'style': style}
        }
    
    def _create_general_design(self, task: str, style: str, format_type: str) -> Dict:
        """Criar design genérico"""
        
        specs = {
            'type': 'general',
            'format': format_type,
            'style': style,
            'colors': self._suggest_colors(style),
            'suggestions': self._suggest_layout(task, 'general')
        }
        
        prompt = f"Crie um design {style} para: {task}"
        
        return {
            'specs': specs,
            'prompt': prompt,
            'metadata': {'task': task, 'style': style}
        }
    
    def _build_image_prompt(self, task: str, style: Dict, 
                           platform: str, colors: List[str]) -> str:
        """Construir prompt detalhado para geração de imagem"""
        
        color_str = ', '.join(colors) if colors else 'paleta harmônica'
        
        prompt = f"""Crie uma imagem profissional para {platform} com as seguintes características:

Tema: {task}
Estilo: {style['description']}
Elementos visuais: {', '.join(style['elements'])}
Cores: {color_str}

Requisitos:
- Design otimizado para engajamento
- Espaço adequado para texto/copy
- Composição equilibrada
- Alta qualidade visual

A imagem deve transmitir profissionalismo e atrair o público-alvo."""

        return prompt
    
    def _suggest_colors(self, style: str) -> List[str]:
        """Sugerir paleta de cores baseada no estilo"""
        
        palettes = {
            'modern': ['#2C3E50', '#ECF0F1', '#3498DB', '#E74C3C'],
            'bold': ['#FF6B6B', '#4ECDC4', '#FFE66D', '#1A535C'],
            'elegant': ['#1A1A1A', '#D4AF37', '#F5F5F5', '#8B7355'],
            'playful': ['#FF69B4', '#00CED1', '#FFD700', '#32CD32']
        }
        
        return palettes.get(style, palettes['modern'])
    
    def _suggest_layout(self, task: str, platform: str) -> Dict:
        """Sugerir layout baseado na tarefa e plataforma"""
        
        layouts = {
            'instagram': {
                'hero_image': '60% do espaço',
                'text_area': '20% superior ou inferior',
                'logo_placement': 'canto inferior direito',
                'cta_position': 'centro inferior'
            },
            'facebook': {
                'image_focus': 'centralizado',
                'text_overlay': 'mínimo, máximo 20%',
                'logo_placement': 'canto'
            },
            'linkedin': {
                'professional_layout': 'clean e organizado',
                'text_area': 'claro e legível',
                'branding': 'discreto mas presente'
            }
        }
        
        return layouts.get(platform, {
            'recommendation': 'Layout equilibrado com foco no conteúdo principal'
        })
    
    def _create_design_variation(self, base_prompt: str, variation_num: int) -> str:
        """Criar variação do prompt de design"""
        
        variations = [
            base_prompt.replace("profissional", "criativo"),
            base_prompt.replace("equilibrada", "dinâmica"),
            base_prompt.replace("alto impacto", "sutil e elegante")
        ]
        
        return variations[variation_num % len(variations)]
    
    def get_color_psychology(self, color: str) -> Dict[str, str]:
        """Obter psicologia das cores"""
        
        psychology = {
            'red': {
                'emotions': ['urgência', 'excitação', 'paixão'],
                'use_cases': ['CTAs', 'promoções', 'alimentação']
            },
            'blue': {
                'emotions': ['confiança', 'profissionalismo', 'calma'],
                'use_cases': ['tecnologia', 'finanças', 'saúde']
            },
            'green': {
                'emotions': ['natureza', 'saúde', 'prosperidade'],
                'use_cases': ['eco-friendly', 'bem-estar', 'finanças']
            },
            'yellow': {
                'emotions': ['otimismo', 'alegria', 'atenção'],
                'use_cases': ['criatividade', 'juvenil', 'destaque']
            }
        }
        
        return psychology.get(color.lower(), {})
