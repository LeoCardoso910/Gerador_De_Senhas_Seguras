# 🔐 Gerador de Senhas Seguras (GUI)

Um aplicativo de desktop simples e eficaz, construído com Python e Tkinter (GUI), para gerar senhas aleatórias e complexas com base nos critérios definidos pelo usuário e verificar sua força.

## ✨ Funcionalidades

- **Geração Personalizada:** Definição do tamanho da senha (mínimo 6, máximo 30).
- **Complexidade Opcional:** Escolha de inclusão de letras minúsculas, maiúsculas, números e símbolos.
- **Garantia de Segurança:** O algoritmo garante a inclusão de pelo menos um caractere de cada tipo selecionado, aumentando a entropia da senha.
- **Verificação de Força:** Módulo integrado que avalia instantaneamente a força da senha gerada (Fraca, Média, Forte).
- **Interface Gráfica (GUI):** Fácil de usar através da biblioteca nativa Tkinter do Python.

## 💻 Pré-requisitos

Para rodar este script, você precisa ter o **Python** instalado na sua máquina.

- **Python 3.x**

Não é necessária a instalação de bibliotecas externas (como `pip install nome_da_biblioteca`), pois o script utiliza módulos nativos do Python (`random`, `string`, `tkinter`).

## 🚀 Como Executar

Siga os passos abaixo para baixar e rodar o gerador de senhas na sua máquina.

### 1. Salve o Código

Certifique-se de que o código completo da aplicação (com a lógica de geração e a interface Tkinter) esteja salvo em um arquivo Python, por exemplo, **`gerador_gui.py`**.

### 2. Execute o Script

1.  Abra o seu **Terminal** (Prompt de Comando, PowerShell ou Terminal Linux/macOS).
2.  Navegue até o diretório onde você salvou o arquivo `gerador_gui.py`.
3.  Execute o script usando o interpretador Python:

    ```bash
    python gerador_gui.py
    ```

Uma janela do aplicativo (GUI) deverá ser aberta.

## 🔧 Uso do Aplicativo

1.  **Tamanho da Senha:** Use a caixa de giro (Spinbox) para selecionar o número de caracteres.
2.  **Opções de Inclusão:** Marque as caixas de seleção (`Checkbutton`) para incluir:
    - Letras Minúsculas (a-z)
    - Letras Maiúsculas (A-Z)
    - Números (0-9)
    - Símbolos (!@#$)
3.  **Gerar:** Clique no botão **"GERAR SENHA"**.
4.  **Resultado:** A senha gerada será exibida no campo de saída e o resultado da força (FRACA, MÉDIA ou FORTE) será mostrado imediatamente abaixo.

## ⚙️ Detalhes Técnicos do Código

### Módulos Utilizados

| Módulo                    | Finalidade                                                                          |
| :------------------------ | :---------------------------------------------------------------------------------- |
| `random`                  | Escolha aleatória de caracteres e embaralhamento (`random.shuffle`) da senha final. |
| `string`                  | Fornece conjuntos pré-definidos de caracteres (letras, dígitos, pontuação).         |
| `tkinter` / `tkinter.ttk` | Criação da Interface Gráfica (janela, botões, campos de texto).                     |

### Algoritmo de Geração (`gerar_senha`)

1.  **Coleta do Pool:** O script constrói um "pool" (conjunto total) de caracteres com base nas opções selecionadas pelo usuário.
2.  **Inclusão Obrigatória:** Para garantir a complexidade, ele seleciona **um** caractere aleatório de cada tipo _selecionado_ e os armazena separadamente.
3.  **Preenchimento:** O restante da senha é preenchido com caracteres aleatórios do "pool" completo.
4.  **Embaralhamento:** O método `random.shuffle()` é aplicado à lista de caracteres para garantir que os caracteres obrigatórios não fiquem sempre nas primeiras posições, aumentando a imprevisibilidade.

### Módulo de Verificação (`verificar_forca`)

A força é avaliada com um sistema simples de pontuação baseado em:

- **Comprimento:** Senhas mais longas (8+ e 12+) recebem pontos.
- **Diversidade:** Pontos são adicionados pela inclusão de cada tipo de caractere (minúsculas, maiúsculas, números, símbolos).
- A pontuação final determina a classificação (Fraca, Média, Forte).

## 💡 Próximas Melhores

O projeto pode ser expandido com os seguintes recursos:

- Adicionar um botão **"Copiar para Clipboard"** para facilitar o uso da senha gerada.
- Implementar uma **escala de força mais detalhada** (ex: usando bibliotecas como `zxcvbn`).
- Opção de **salvar** senhas geradas em um arquivo criptografado.

---
