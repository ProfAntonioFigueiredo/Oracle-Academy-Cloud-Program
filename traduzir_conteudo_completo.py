#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sistema de Tradução Completo para Português Brasileiro
Traduz todo o conteúdo extraído dos PDFs
"""

import re

# Dicionário expandido de traduções
TRANSLATIONS_DICT = {
    # Palavras comuns
    "the": "", "a": "", "an": "", "and": "e", "or": "ou", "of": "de", "to": "para",
    "in": "em", "on": "em", "at": "em", "for": "para", "with": "com", "by": "por",
    "from": "de", "is": "é", "are": "são", "was": "era", "were": "eram",
    "be": "ser", "been": "sido", "being": "sendo", "have": "ter", "has": "tem",
    "had": "teve", "do": "fazer", "does": "faz", "did": "fez", "will": "irá",
    "would": "iria", "should": "deveria", "could": "poderia", "may": "pode",
    "might": "pode", "must": "deve", "can": "pode", "this": "este", "that": "aquele",
    "these": "estes", "those": "aqueles", "it": "isso", "its": "seu", "you": "você",
    "your": "seu", "yours": "seu", "we": "nós", "our": "nosso", "they": "eles",
    "their": "deles", "them": "eles", "he": "ele", "she": "ela", "his": "dele",
    "her": "dela", "him": "ele", "what": "o que", "which": "qual", "who": "quem",
    "where": "onde", "when": "quando", "why": "por que", "how": "como",
    
    # Verbos de ação
    "click": "clique", "select": "selecione", "enter": "digite", "create": "criar",
    "sign": "entrar", "log": "entrar", "navigate": "navegar", "open": "abrir",
    "close": "fechar", "save": "salvar", "delete": "excluir", "edit": "editar",
    "view": "visualizar", "add": "adicionar", "remove": "remover", "update": "atualizar",
    "submit": "enviar", "request": "solicitar", "follow": "seguir", "see": "ver",
    "look": "procurar", "find": "encontrar", "get": "obter", "set": "definir",
    "use": "usar", "make": "fazer", "go": "ir", "come": "vir", "take": "tomar",
    "give": "dar", "put": "colocar", "keep": "manter", "let": "deixar",
    "begin": "começar", "start": "iniciar", "stop": "parar", "continue": "continuar",
    "complete": "completar", "finish": "terminar", "end": "finalizar",
    
    # Termos técnicos
    "database": "banco de dados", "account": "conta", "password": "senha",
    "username": "nome de usuário", "workspace": "espaço de trabalho",
    "instance": "instância", "schema": "esquema", "table": "tabela",
    "query": "consulta", "connection": "conexão", "server": "servidor",
    "cloud": "nuvem", "application": "aplicação", "service": "serviço",
    "user": "usuário", "credentials": "credenciais", "admin": "administrador",
    "administrator": "administrador", "instructor": "instrutor", "learner": "aluno",
    "student": "aluno", "guide": "guia", "document": "documento",
    
    # Frases comuns
    "step": "passo", "steps": "passos", "introduction": "introdução",
    "contents": "conteúdo", "page": "página", "note": "nota", "warning": "aviso",
    "important": "importante", "tip": "dica", "information": "informação",
    "example": "exemplo", "first time": "primeira vez", "getting started": "começando",
    "startup": "inicialização", "autonomous database": "autonomous database",
    "oracle cloud": "oracle cloud", "oracle apex": "oracle apex",
}

# Frases completas para tradução
PHRASE_PATTERNS = [
    (r'This document describes', 'Este documento descreve'),
    (r'instructions for', 'instruções para'),
    (r'to create tables', 'para criar tabelas'),
    (r'and add data', 'e adicionar dados'),
    (r'provided by', 'fornecidos pela'),
    (r'If you and your learners', 'Se você e seus alunos'),
    (r'are of the legal age', 'têm idade legal'),
    (r'of adulthood', 'de maioridade'),
    (r'in your state or country', 'em seu estado ou país'),
    (r'would like to use', 'gostariam de usar'),
    (r'you can request', 'você pode solicitar'),
    (r'For help on', 'Para obter ajuda sobre'),
    (r'please see', 'por favor, consulte'),
    (r'on the member hub', 'no hub de membros'),
    (r'home page', 'página inicial'),
    (r'and navigate to', 'e navegue até'),
    (r'Quick Start', 'Início Rápido'),
    (r'Guide for Instructors', 'Guia para Instrutores'),
    (r'Guide for Learners', 'Guia para Alunos'),
    (r'Request personal', 'Solicite sua conta pessoal'),
    (r'Request student', 'Solicite contas de alunos'),
    (r'Notify students', 'Notifique os alunos'),
    (r'they will be receiving', 'que eles receberão'),
    (r'an email to set up', 'um e-mail para configurar'),
    (r'their cloud accounts', 'suas contas na nuvem'),
    (r'Once students have setup', 'Após os alunos configurarem'),
    (r'see.*Guide to', 'consulte o Guia para'),
    (r'create.*instance', 'criar a instância'),
    (r'Once.*is created', 'Após.*ser criado'),
    (r'see instructions', 'consulte as instruções'),
    (r'in this guide', 'neste guia'),
    (r'It is recommended', 'É recomendado'),
    (r'that students keep', 'que os alunos mantenham'),
    (r'all passwords associated', 'todas as senhas associadas'),
    (r'with their', 'com suas'),
    (r'the same', 'as mesmas'),
    (r'Look for', 'Procure por'),
    (r'setup email', 'e-mail de configuração'),
    (r'set up account', 'configure a conta'),
    (r'document password', 'documente a senha'),
    (r'Follow instructor', 'Siga as instruções do instrutor'),
    (r'for setting up', 'para configurar'),
    (r'for creating', 'para criar'),
    (r'Email your instructor', 'Envie ao seu instrutor'),
    (r'the link to', 'o link para'),
    (r'Creating.*Workspace', 'Criando Espaço de Trabalho'),
    (r'Click the Navigation Menu', 'Clique no Menu de Navegação'),
    (r'top left', 'canto superior esquerdo'),
    (r'select.*and', 'selecione.*e'),
    (r'from the list', 'da lista'),
    (r'If your database is stopped', 'Se seu banco de dados estiver parado'),
    (r'no activity for', 'sem atividade por'),
    (r'a period of', 'um período de'),
    (r'consecutive days', 'dias consecutivos'),
    (r'see the.*guide', 'consulte o guia'),
    (r'for instructions on', 'para instruções sobre'),
    (r'restarting your', 'reiniciar seu'),
    (r'Click.*View all', 'Clique em.*Ver todos'),
    (r'Select.*under', 'Selecione.*em'),
    (r'the Development section', 'a seção Desenvolvimento'),
    (r'Sign into Administration', 'Entre no Serviço de Administração'),
    (r'using the password', 'usando a senha'),
    (r'supplied for', 'fornecida para'),
    (r'administrator credentials', 'credenciais de administrador'),
    (r'when creating', 'ao criar'),
    (r'Given this is your first-time', 'Como esta é sua primeira vez'),
    (r'entering APEX', 'entrando no APEX'),
    (r'Select New Schema', 'Selecione Novo Esquema'),
    (r'For Workspace Name', 'Para o Nome do Espaço de Trabalho'),
    (r'enter an appropriate name', 'digite um nome apropriado'),
    (r'Enter a password', 'Digite uma senha'),
    (r'to be used for', 'a ser usada para'),
    (r'follow.*guidelines', 'siga as diretrizes'),
    (r'shown here', 'mostradas aqui'),
    (r'Click.*link', 'Clique no link'),
    (r'within the success message', 'dentro da mensagem de sucesso'),
    (r'If you miss', 'Se você perder'),
    (r'the above link', 'o link acima'),
    (r'then to switch', 'então para alternar'),
    (r'click your admin account', 'clique na sua conta de administrador'),
    (r'at the top right', 'no canto superior direito'),
    (r'Sign into your new Workspace', 'Entre em seu novo Espaço de Trabalho'),
    (r'using credentials', 'usando as credenciais'),
    (r'established in step', 'estabelecidas no passo'),
    (r'You will see', 'Você verá'),
    (r'Begin using', 'Comece a usar'),
    (r'Changing your.*Password', 'Alterando sua Senha'),
    (r'If not already', 'Se ainda não estiver'),
    (r'sign in with', 'entre com'),
    (r'established when', 'estabelecido quando'),
    (r'first creating', 'criando pela primeira vez'),
    (r'If you need to reset', 'Se você precisar redefinir'),
    (r'see the.*Guide', 'consulte o Guia'),
    (r'Once in SQL Developer', 'Uma vez no SQL Developer'),
    (r'enter the following command', 'digite o seguinte comando'),
    (r'to reset your password', 'para redefinir sua senha'),
    (r'alter user', 'alterar usuário'),
    (r'identified by', 'identificado por'),
    (r'new password', 'nova senha'),
    (r'Click the Run button', 'Clique no botão Executar'),
    (r'you will see a message', 'você verá uma mensagem'),
    (r'that password has been altered', 'que a senha foi alterada'),
    (r'You can now log into', 'Agora você pode entrar em'),
    (r'using the new password', 'usando a nova senha'),
]

def translate_text_complete(text):
    """Traduz texto completo para Português Brasileiro"""
    # Remove marcadores
    text = re.sub(r'=== PÁGINA \d+ ===\s*\n', '', text)
    text = re.sub(r'Copyright ©.*?Other names may be trademarks.*?\n', '', text, flags=re.DOTALL)
    text = re.sub(r'^\d+\s*\n', '', text, flags=re.MULTILINE)
    
    # Aplica traduções de frases primeiro (mais específicas)
    for pattern, replacement in PHRASE_PATTERNS:
        text = re.sub(pattern, replacement, text, flags=re.IGNORECASE | re.MULTILINE)
    
    # Traduz palavras individuais (menos específicas, mas mais abrangentes)
    # Ordena por tamanho (maior primeiro) para evitar substituições parciais
    sorted_words = sorted(TRANSLATIONS_DICT.items(), key=lambda x: len(x[0]), reverse=True)
    for en_word, pt_word in sorted_words:
        if pt_word:  # Só substitui se houver tradução
            # Substitui palavra inteira, preservando maiúsculas
            pattern = r'\b' + re.escape(en_word) + r'\b'
            text = re.sub(pattern, pt_word, text, flags=re.IGNORECASE)
    
    # Limpa espaços extras
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'\n\s*\n\s*\n', '\n\n', text)
    
    return text.strip()

if __name__ == "__main__":
    # Teste
    test_text = "This document describes instructions for instructors to create tables and add data."
    print("Original:", test_text)
    print("Traduzido:", translate_text_complete(test_text))


