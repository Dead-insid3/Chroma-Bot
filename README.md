# 🧬 CHROMA

> **Ferramenta de Automação de Estilo e Infraestrutura para Discord**
> *Modular, Granular e Estético.*

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python)
![Discord.py](https://img.shields.io/badge/Discord.py-2.0%2B-5865F2?style=for-the-badge&logo=discord)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

## 📜 Visão Geral

O **CHROMA** é um bot de Discord especializado em **Estética de Servidor e Gerenciamento de Cargos**. Diferente de bots de moderação genéricos, o CHROMA foca em reestruturações rápidas ("Makeovers"), atribuição de cargos em massa e padronização de nicks usando uma interface visual moderna (Botões e Menus).

Ele possui um sistema "Garbage Collector" (Coletor de Lixo) que mantém seus canais limpos, deletando automaticamente os menus e interações após a conclusão da tarefa.

## ✨ Funcionalidades Principais

* **🎛️ Hub Interativo:** Nada de comandos complexos. Digite `!style` e controle tudo visualmente.
* **👥 Seleção em Massa:** Selecione até 25 usuários de uma vez usando o menu nativo do Discord.
* **🎨 Biblioteca de Temas:** Presets embutidos (RPG, FPS, Tech, Soft) que geram cargos e nicks aleatórios dentro do tema.
* **🛠️ Modo Custom (Loop):**
    * Itera pelos usuários selecionados um por um.
    * Pergunta especificamente qual Cargo e Nick dar para cada pessoa.
    * Suporta códigos HEX de cor e geração `!random`.
* **♻️ Lógica Inteligente:**
    * Verifica se um cargo já existe antes de criar duplicatas.
    * Pode criar novos cargos ou atribuir existentes.
    * O placeholder `{user}` preserva o nome original no nick (ex: `Sir {user}`).
* **🗑️ Nuke de Cargos:** Um modo dedicado para deletar múltiplos cargos do servidor rapidamente.

---

## 🚀 Instalação

### Pré-requisitos
* Python 3.10 ou superior.
* Um Bot Token do Discord com **Privileged Intents** (Members & Message Content) ativadas.

### Configuração

1.  **Clone o repositório:**
    ```bash
    git clone [https://github.com/SEU-USUARIO/CHROMA-Bot.git](https://github.com/SEU-USUARIO/CHROMA-Bot.git)
    cd CHROMA-Bot
    ```

2.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure o Ambiente:**
    Crie um arquivo `.env` na raiz do projeto:
    ```env
    DISCORD_TOKEN=seu_token_aqui
    ```

4.  **Execute:**
    ```bash
    python main.py
    ```

---

## 🎮 Como Usar

### O Comando Mestre
Apenas digite:!style

### O Fluxo de Trabalho
1.  **Menu Principal:** Escolha entre "Estilizar Usuários" ou "Deletar Cargos".
2.  **Selecione os Pacientes:** Marque os usuários na lista suspensa.
3.  **Escolha o Procedimento:**
    * `Full Makeover` (Cargo + Nick)
    * `Só Cargo`
    * `Só Nick`
    * `Atribuir Existente` (Aplica um cargo específico a todos)
4.  **Escolha a Vibe:** Selecione um Preset (ex: *RPG*) ou *Custom Loop*.
5.  **Relaxe:** Assista o CHROMA processar as requisições em tempo real.

---

## 📂 Estrutura do Projeto

* `main.py`: Lógica principal, Classes de Interface (UI) e Loops de Evento.
* `themes.py`: Banco de dados de estéticas (Cargos, Cores e Templates de Nick). Edite este arquivo para adicionar seus próprios temas.

---

## ⚠️ Nota Importante

Esta ferramenta é poderosa.
* **Hierarquia:** Garanta que o cargo do Bot esteja **acima** dos cargos que você deseja gerenciar nas configurações do servidor.
* **Limites:** O bot inclui pausas automáticas para respeitar o Rate Limit da API do Discord.

---

<div align="center">
  <sub>Desenvolvido por Dead-insid3</sub>
</div>