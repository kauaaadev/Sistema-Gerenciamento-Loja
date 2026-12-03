# Sistema de Gerenciamento de Loja

## 1. Descrição do projeto

O Sistema de Gerenciamento de Loja é um programa desenvolvido em Python para auxiliar no gerenciamento de produtos e clientes de uma loja.

O sistema funciona exclusivamente pelo terminal, permitindo que o usuário realize operações de cadastro, consulta, alteração e exclusão de informações.

## 2. Objetivo

O objetivo do projeto é aplicar conceitos fundamentais de programação em Python, como funções, módulos, listas, estruturas condicionais, validações e organização de código.

## 3. Funcionalidades do sistema

### Gerenciamento de produtos
- Cadastrar produtos.
- Consultar produtos cadastrados.
- Alterar informações dos produtos.
- Excluir produtos.

### Gerenciamento de clientes
- Cadastrar clientes.
- Consultar clientes cadastrados.
- Alterar informações dos clientes.
- Excluir clientes.

### Validações
- Impedir códigos duplicados.
- Verificar campos obrigatórios.
- Validar valores numéricos.
- Impedir valores negativos.

## 4. Tecnologias utilizadas

- Python 3.
- Git.
- GitHub.

## 5. Organização dos arquivos

- `main.py`: arquivo principal, responsável por apresentar o menu e direcionar o usuário às funcionalidades.
- `produtos.py`: módulo responsável pelo gerenciamento de produtos.
- `clientes.py`: módulo responsável pelo gerenciamento de clientes.

## 6. Como executar o projeto

1. Instale o Python 3.
2. Abra a pasta do projeto no terminal.
3. Execute o comando:

```bash
python main.py
```

No Windows, caso necessário, utilize:

```bash
py main.py
```

## 7. Armazenamento de dados

Os dados são armazenados temporariamente em listas Python, permanecendo disponíveis durante a execução do programa.

Ao encerrar o sistema, os dados cadastrados são perdidos, conforme a proposta do projeto e do professor.

## 8. Utilização de Inteligência Artificial

Durante o desenvolvimento, foram utilizadas ferramentas de inteligência artificial como apoio para compreender conceitos, desenvolver funcionalidades, implementar validações e organizar o código.

Os prompts utilizados, seus objetivos e resultados estão documentados no projeto.

## 9. Autor

Projeto acadêmico desenvolvido para a disciplina de Coding do curso de Análise e Desenvolvimento de Sistemas (ADS) – UNINASSAU.

## 10. Prompts utilizados durante o desenvolvimento

### Prompt 1 — Planejamento do sistema
**Prompt:** Solicitar auxílio para desenvolver um sistema de gerenciamento de loja em Python, utilizando o terminal e operações CRUD para produtos e clientes.

**Objetivo:** Definir a estrutura inicial do projeto e suas funcionalidades.

**Resultado:** Organização do sistema em módulos, com um arquivo principal e módulos separados para produtos e clientes.

### Prompt 2 — Implementação de validações
**Prompt:** Solicitar ajuda para implementar validações nos cadastros e alterações de produtos e clientes, evitando códigos duplicados, campos vazios e valores inválidos.

**Objetivo:** Melhorar a segurança e a consistência das informações cadastradas.

**Resultado:** Implementação de verificações de campos obrigatórios, códigos duplicados, valores numéricos e valores negativos.

### Prompt 3 — Organização e integração dos módulos
**Prompt:** Solicitar explicações sobre como integrar os módulos Python ao arquivo principal, utilizando importações e funções.

**Objetivo:** Compreender a comunicação entre `main.py`, `produtos.py` e `clientes.py`.

**Resultado:** Integração dos módulos por meio de importações e chamadas de funções, permitindo acessar as operações pelo menu principal.