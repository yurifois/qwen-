"""
Video Editor Agent - Edição e produção de vídeos
Especialista em criar e editar vídeos para marketing
"""

from typing import Dict, List, Optional, Any
from .base_agent import BaseAgent


class VideoEditorAgent(BaseAgent):
    """
    Agente especializado em edição de vídeo para marketing digital
    - Vídeos para redes sociais (Reels, TikTok, Shorts)
    - Vídeos promocionais
    - Edições básicas e avançadas
    - Roteiros e storyboards
    """
    
    agent_type = "video_editor"
    description = "Editor de vídeos para conteúdo de marketing"
    
    def __init__(self):
        super().__init__()
        self.specialties = [
            "social_media_videos",
            "promotional_videos",
            "tutorials",
            "testimonials",
            "product_demos"
        ]
    
    def execute(self, task: str, client_id: str, **kwargs) -> Dict[str, Any]:
        """Executar tarefa de edição de vídeo"""
        self._log_task_start(task, client_id)
        
        try:
            platform = kwargs.get('platform', 'instagram')
            duration = kwargs.get('duration', 'short')
            style = kwargs.get('style', 'dynamic')
            
            result = self._create_video_plan(task, platform, duration, style)
            
            self._log_task_complete(True)
            return {
                'success': True,
                'client_id': client_id,
                'video_plan': result['plan'],
                'script': result.get('script', ''),
                'editing_notes': result.get('notes', []),
                'metadata': result.get('metadata', {})
            }
            
        except Exception as e:
            self._log_task_complete(False)
            return {'success': False, 'error': str(e), 'client_id': client_id}
    
    def _create_video_plan(self, task: str, platform: str, 
                          duration: str, style: str) -> Dict:
        """Criar plano de vídeo"""
        
        specs = {
            'instagram_reels': {'duration': '15-30s', 'format': '9:16', 'resolution': '1080x1920'},
            'tiktok': {'duration': '15-60s', 'format': '9:16', 'resolution': '1080x1920'},
            'youtube_shorts': {'duration': '15-60s', 'format': '9:16', 'resolution': '1080x1920'},
            'youtube': {'duration': '2-10min', 'format': '16:9', 'resolution': '1920x1080'},
            'facebook': {'duration': '30-60s', 'format': '1:1 ou 16:9', 'resolution': '1080x1080'}
        }
        
        video_specs = specs.get(platform, specs['instagram_reels'])
        
        plan = {
            'platform': platform,
            'duration_target': video_specs['duration'],
            'format': video_specs['format'],
            'resolution': video_specs['resolution'],
            'style': style,
            'structure': self._get_video_structure(task, duration),
            'elements_needed': self._identify_elements(task)
        }
        
        script = self._generate_video_script(task, platform, duration)
        
        return {
            'plan': plan,
            'script': script,
            'notes': self._get_editing_notes(style),
            'metadata': {'task': task, 'platform': platform}
        }
    
    def _get_video_structure(self, task: str, duration: str) -> List[Dict]:
        """Obter estrutura do vídeo"""
        
        structures = {
            'short': [
                {'time': '0-3s', 'element': 'Hook impactante'},
                {'time': '3-10s', 'element': 'Conteúdo principal'},
                {'time': '10-15s', 'element': 'CTA'}
            ],
            'medium': [
                {'time': '0-5s', 'element': 'Introdução/Hook'},
                {'time': '5-20s', 'element': 'Problema'},
                {'time': '20-40s', 'element': 'Solução'},
                {'time': '40-60s', 'element': 'CTA'}
            ]
        }
        
        return structures.get(duration, structures['short'])
    
    def _identify_elements(self, task: str) -> List[str]:
        """Identificar elementos necessários"""
        elements = ['footage', 'text_overlays', 'music', 'transitions']
        
        if 'produto' in task.lower():
            elements.append('product_shots')
        if 'depoimento' in task.lower():
            elements.append('interview_setup')
        
        return elements
    
    def _generate_video_script(self, task: str, platform: str, duration: str) -> str:
        """Gerar roteiro básico"""
        return f"""ROTEIRO PARA: {task}
PLATAFORMA: {platform}
DURAÇÃO: {duration}

[0-3s] ABERTURA IMPACTANTE
- Visual chamativo
- Texto: "Você precisa ver isso!"

[3-10s] CONTEÚDO PRINCIPAL
- Mostrar {task}
- Destacar benefícios

[10-15s] CALL TO ACTION
- "Saiba mais!"
- Direcionar para link/perfil
"""
    
    def _get_editing_notes(self, style: str) -> List[str]:
        """Obter notas de edição"""
        
        notes = {
            'dynamic': [
                'Cortes rápidos',
                'Transições energéticas',
                'Música upbeat',
                'Textos animados'
            ],
            'professional': [
                'Cortes suaves',
                'Transições discretas',
                'Música corporativa',
                'Cores sóbrias'
            ],
            'creative': [
                'Efeitos visuais',
                'Transições criativas',
                'Música única',
                'Color grading artístico'
            ]
        }
        
        return notes.get(style, notes['dynamic'])
