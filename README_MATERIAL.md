# Tutorial de Uso do Material – Oracle Academy TDS 2026

Este documento explica **como usar** todo o material HTML gerado, **como os professores acessam** cada guia e **como publicar/atualizar** o repositório no Azure DevOps.

---

## ✅ Visão Geral do Material

- **Ponto de entrada principal**: `material_html/index.html`
- **Formato**: HTML responsivo, com navegação por cartões e, em cada guia, menu lateral com páginas em forma de imagem (espelho do PDF).
- **Objetivo**: Professores terem um **“portal” único** com todos os guias e labs organizados, prontos para uso em aula ou estudo individual.

---

## 📂 Estrutura dos Arquivos

A estrutura relevante para o professor é:

```text
material_html/
├── index.html                      # Menu principal do material
├── 01-apex-instructor-guide/       # Guia do Instrutor Oracle APEX
│   └── index.html
├── 02-apex-creating-app/           # Criando app simples no Oracle APEX
│   └── index.html
├── 03-apex-transfer-schema/        # Transfer Schema/Data/Apps no APEX
│   └── index.html
├── 04-apex-sharing-db/             # Sharing Autonomous DB with Learners
│   └── index.html
├── 05-autonomous-db-startup/       # Autonomous Database Startup Guide
│   └── index.html
├── 06-sql-developer-startup/       # SQL Developer Startup Guide
│   └── index.html
├── 07-autonomous-db-agentai/       # Autonomous Database com AgentAI
│   └── index.html
├── 08-oci-lab-1-linux-server/     # OCI Lab 1
│   └── index.html
├── 09-oci-lab-2-gui-java/         # OCI Lab 2
│   └── index.html
├── 10-oci-lab-3-ubuntu/           # OCI Lab 3
│   └── index.html
├── 11-oci-lab-4-command-line/     # OCI Lab 4
│   └── index.html
└── 12-oci-lab-5-apache-php/       # OCI Lab 5
    └── index.html
```

Há ainda pastas anteriores (`apex_guide`, `apex_guide_completo`, `apex_guide_simples`) que podem ser usadas como **material extra**, mas o fluxo principal para professores é via `material_html/index.html`.

---

## 👩‍🏫 Como o Professor Deve Usar o Material

### 1. Abrir o portal principal

1. Navegue até a pasta do projeto.
2. Abra o arquivo `material_html/index.html` em qualquer navegador moderno (Chrome, Edge, Firefox):
   - Clique duas vezes no arquivo, ou
   - Arraste o arquivo para uma janela do navegador.

### 2. Navegar entre os documentos

Na página principal (`material_html/index.html`):

- Você verá **cartões numerados (01, 02, 03, …)**, cada um representando um documento/guia.
- Cada cartão mostra:
  - **Número** (ordem sugerida de uso em aula)
  - **Título** do documento (por exemplo, “Guia do Instrutor Oracle APEX”)
- **Clique no cartão** para abrir o guia correspondente (por exemplo, `01-apex-instructor-guide/index.html`).

### 3. Navegar dentro de cada guia

Dentro de cada guia (por exemplo, `01-apex-instructor-guide/index.html`):

- Há um **menu lateral (sidebar)** com o índice:
  - Quando o PDF tem índice interno, ele é usado como base.
  - Quando não tem índice, o menu mostra **Página 1, Página 2, …**.
- O conteúdo é exibido como:
  - **Uma imagem por página**, exatamente como o PDF original.
  - **Zoom**: clique na imagem para ampliar; clique fora para fechar.
- Em dispositivos móveis:
  - Use o botão **☰ Menu** para abrir/fechar o menu lateral.

### 4. Sugestão de uso em aula

- Use o navegador em **modo tela cheia** (F11 ou equivalente).
- Deixe o guia aberto e use o **menu lateral** para ir direto à página desejada.
- Para explicar um passo específico, clique na imagem e use o **zoom** para destacar detalhes.

---

## 🔄 Atualizações de Conteúdo (para quem mantém o repositório)

Se um PDF for atualizado (nova versão de um guia ou lab):

1. Substitua o arquivo PDF na raiz do projeto (`1-APEX_Instructor_Guide.pdf`, por exemplo).
2. Execute o script que gera ou regenera os guias:

```bash
python3 gerar_todos_os_guias.py
```

3. Isso irá:
   - Recriar as imagens das páginas para todos os PDFs.
   - Regenerar os `index.html` individuais de cada guia.
   - Atualizar o `material_html/index.html` (menu principal).

---

## 🚀 Publicando no Azure DevOps (sem expor o token)

> Importante: **nunca** grave o Personal Access Token (PAT) em arquivos versionados ou em comandos que ficarão salvos em histórico. Use sempre variáveis de ambiente ou o gerenciador de credenciais do Git.

### 1. Configurar o repositório remoto (uma vez só)

No diretório do projeto, se ainda não houver remoto:

```bash
git init        # se ainda não for um repositório git
git remote add origin https://AulaDevopsCloud@dev.azure.com/AulaDevopsCloud/2TDS/_git/2TDS
```

Se o remoto já existir com outro nome, ajuste ou use:

```bash
git remote set-url origin https://AulaDevopsCloud@dev.azure.com/AulaDevopsCloud/2TDS/_git/2TDS
```

### 2. Configurar o PAT de forma segura

No primeiro `git push`, o Git vai pedir **usuário** e **senha**:

- **Usuário**: use o próprio nome de usuário (por exemplo, `AulaDevopsCloud`).
- **Senha**: use o **PAT** que você criou.

Recomendações:

- Marque a opção de **lembrar credenciais** (credential manager) para não ter que digitar sempre.
- **Não** cole o PAT em arquivos `.sh`, `.py` ou em comandos que serão salvos em histórico.

### 3. Fazer commit e push do material

```bash
git add .
git commit -m "Publica material HTML Oracle Academy TDS 2026"
git push -u origin main   # ou 'master', dependendo do branch padrão
```

Se o branch ainda não existir no remoto:

```bash
git push -u origin HEAD:main
```

---

## 🔗 Como Professores Acessam e Baixam o Conteúdo

Depois do `git push` para o Azure DevOps, o repositório ficará disponível em:

- `https://dev.azure.com/AulaDevopsCloud/2TDS/_git/2TDS`

### 1. Acesso via navegador (recomendado para download rápido)

1. O professor acessa a URL do repositório no navegador (precisa ter permissão de leitura no projeto).
2. No Azure DevOps, na tela do repositório, usar:
   - Menu **Repos** → **Files**
   - Botão **Download** ou **Download repository** (zip).
3. Ao extrair o `.zip`, o professor:
   - Entra na pasta do projeto.
   - Abre `material_html/index.html` no navegador para usar o portal.

### 2. Acesso via Git (para professores mais avançados)

Opcionalmente, professores podem clonar o repositório:

```bash
git clone https://dev.azure.com/AulaDevopsCloud/2TDS/_git/2TDS
cd 2TDS
```

Depois, abrir:

```text
material_html/index.html
```

no navegador.

---

## ✅ Resumo para Professores

- **Arquivo que importa para aula**: `material_html/index.html`.
- **Navegação**:
  - Na tela inicial: escolha o documento (01–12).
  - Dentro do documento: use o menu lateral para navegar pelas páginas.
- **Download**:
  - Azure DevOps → Repos → Files → **Download repository**.

Este fluxo garante que qualquer professor consiga:
- **Baixar todo o conteúdo**, e
- **Usar o material em sala de aula** apenas com um navegador, sem necessidade de ferramentas adicionais.

---

**Versão do tutorial:** 2.0  
**Atualizado em:** Dezembro 2025

