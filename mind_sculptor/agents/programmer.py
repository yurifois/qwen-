"""
Programmer Agent - Programação e desenvolvimento de software
Especialista em soluções técnicas e automações
"""

from typing import Dict, List, Optional, Any
from .base_agent import BaseAgent


class ProgrammerAgent(BaseAgent):
    """
    Agente especializado em programação e desenvolvimento
    - Scripts de automação
    - Integrações de API
    - Desenvolvimento de ferramentas
    - Code review
    - Debugging
    """
    
    agent_type = "programmer"
    description = "Programador e desenvolvedor de soluções técnicas"
    
    def __init__(self):
        super().__init__()
        self.specialties = [
            "automation_scripts",
            "api_integrations",
            "data_processing",
            "tool_development",
            "code_review",
            "debugging"
        ]
    
    def execute(self, task: str, client_id: str, **kwargs) -> Dict[str, Any]:
        """Executar tarefa de programação"""
        self._log_task_start(task, client_id)
        
        try:
            language = kwargs.get('language', 'python')
            complexity = kwargs.get('complexity', 'medium')
            
            result = self._create_solution_plan(task, language, complexity)
            
            self._log_task_complete(True)
            return {
                'success': True,
                'client_id': client_id,
                'solution_plan': result['plan'],
                'code_structure': result.get('structure', []),
                'dependencies': result.get('dependencies', []),
                'metadata': result.get('metadata', {})
            }
            
        except Exception as e:
            self._log_task_complete(False)
            return {'success': False, 'error': str(e), 'client_id': client_id}
    
    def _create_solution_plan(self, task: str, language: str, 
                             complexity: str) -> Dict:
        """Criar plano de solução técnica"""
        
        plan = {
            'task_description': task,
            'language': language,
            'complexity': complexity,
            'approach': self._define_approach(task, complexity),
            'estimated_hours': self._estimate_effort(complexity),
            'deliverables': self._define_deliverables(task)
        }
        
        structure = self._create_code_structure(task, language)
        dependencies = self._identify_dependencies(task, language)
        
        return {
            'plan': plan,
            'structure': structure,
            'dependencies': dependencies,
            'metadata': {
                'task': task,
                'language': language
            }
        }
    
    def _define_approach(self, task: str, complexity: str) -> Dict:
        """Definir abordagem de desenvolvimento"""
        
        approaches = {
            'low': {
                'methodology': 'Simple script',
                'testing': 'Basic unit tests',
                'documentation': 'Inline comments'
            },
            'medium': {
                'methodology': 'Modular development',
                'testing': 'Unit + integration tests',
                'documentation': 'README + docstrings'
            },
            'high': {
                'methodology': 'Full SDLC',
                'testing': 'Comprehensive test suite',
                'documentation': 'Full technical docs'
            }
        }
        
        return approaches.get(complexity, approaches['medium'])
    
    def _estimate_effort(self, complexity: str) -> int:
        """Estimar esforço em horas"""
        
        estimates = {
            'low': 2,
            'medium': 8,
            'high': 40
        }
        
        return estimates.get(complexity, 8)
    
    def _define_deliverables(self, task: str) -> List[str]:
        """Definir entregáveis"""
        
        deliverables = [
            'Código fonte funcional',
            'Documentação básica',
            'Instruções de uso'
        ]
        
        if 'api' in task.lower():
            deliverables.extend([
                'Documentação da API',
                'Exemplos de requisições'
            ])
        
        if 'automation' in task.lower() or 'script' in task.lower():
            deliverables.append('Instructions de execução')
        
        return deliverables
    
    def _create_code_structure(self, task: str, language: str) -> List[Dict]:
        """Criar estrutura de código"""
        
        structures = {
            'python': [
                {'file': 'main.py', 'purpose': 'Entry point'},
                {'file': 'config.py', 'purpose': 'Configuration'},
                {'file': 'utils/', 'purpose': 'Helper functions'},
                {'file': 'tests/', 'purpose': 'Test suite'}
            ],
            'javascript': [
                {'file': 'index.js', 'purpose': 'Entry point'},
                {'file': 'config.js', 'purpose': 'Configuration'},
                {'file': 'src/', 'purpose': 'Source code'},
                {'file': 'tests/', 'purpose': 'Test suite'}
            ],
            'typescript': [
                {'file': 'index.ts', 'purpose': 'Entry point'},
                {'file': 'types/', 'purpose': 'Type definitions'},
                {'file': 'src/', 'purpose': 'Source code'},
                {'file': '__tests__/', 'purpose': 'Test suite'}
            ]
        }
        
        return structures.get(language.lower(), structures['python'])
    
    def _identify_dependencies(self, task: str, language: str) -> List[str]:
        """Identificar dependências necessárias"""
        
        common_deps = {
            'python': [
                'requests',
                'python-dotenv',
                'pytest'
            ],
            'javascript': [
                'axios',
                'dotenv',
                'jest'
            ],
            'typescript': [
                'axios',
                'dotenv',
                'jest',
                'typescript'
            ]
        }
        
        # Adicionar dependências específicas baseadas na tarefa
        task_lower = task.lower()
        
        if 'api' in task_lower:
            common_deps[language].append('http-client')
        
        if 'data' in task_lower or 'csv' in task_lower:
            if language == 'python':
                common_deps[language].append('pandas')
        
        if 'web' in task_lower or 'scraping' in task_lower:
            if language == 'python':
                common_deps[language].extend(['beautifulsoup4', 'selenium'])
        
        return list(set(common_deps.get(language.lower(), common_deps['python'])))
    
    def generate_code_template(self, language: str, task_type: str) -> str:
        """Gerar template de código"""
        
        templates = {
            ('python', 'script'): '''#!/usr/bin/env python3
"""
Script: {task}
Generated by Mind Sculptor Programmer Agent
"""

import logging
from typing import Optional

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def main():
    """Main function"""
    logger.info("Starting execution...")
    
    # Your code here
    
    logger.info("Execution completed!")


if __name__ == "__main__":
    main()
''',
            ('python', 'api'): '''from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Mind Sculptor API")


class Item(BaseModel):
    name: str
    value: float


@app.get("/")
async def root():
    return {"message": "Welcome to Mind Sculptor API"}


@app.post("/items/")
async def create_item(item: Item):
    return {"item": item}
''',
            ('javascript', 'script'): '''/**
 * Script: {task}
 * Generated by Mind Sculptor Programmer Agent
 */

const logger = {
    info: (msg) => console.log(`[INFO] ${msg}`),
    error: (msg) => console.error(`[ERROR] ${msg}`)
};

async function main() {
    logger.info('Starting execution...');
    
    // Your code here
    
    logger.info('Execution completed!');
}

main().catch(console.error);
'''
        }
        
        key = (language.lower(), task_type.lower())
        template = templates.get(key, templates[('python', 'script')])
        
        return template.format(task=task)
    
    def review_code(self, code: str, language: str) -> Dict[str, Any]:
        """Revisar código"""
        
        issues = []
        suggestions = []
        
        # Análise básica
        lines = code.split('\n')
        
        if len(lines) > 500:
            issues.append({
                'type': 'warning',
                'message': 'Arquivo muito longo. Considere dividir em módulos.',
                'line': len(lines)
            })
        
        # Verificar imports
        if language.lower() == 'python':
            if 'import' not in code and 'from' not in code:
                suggestions.append('Considere adicionar imports necessários')
            
            if 'def ' not in code and 'class ' not in code:
                suggestions.append('Considere estruturar o código em funções/classes')
        
        return {
            'issues': issues,
            'suggestions': suggestions,
            'metrics': {
                'lines': len(lines),
                'complexity': 'low' if len(lines) < 100 else 'medium'
            }
        }
