# IncluiSport

**Esporte, inclusão e oportunidades**

[![Testes automatizados](https://github.com/FernandaSoler/IncluiSport/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/FernandaSoler/IncluiSport/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.x-000000?logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Banco_de_Dados-003B57?logo=sqlite&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-8.x-0A9EDC?logo=pytest&logoColor=white)
![Projeto](https://img.shields.io/badge/Projeto-Acadêmico-blue)

## 1. Sobre o projeto

O IncluiSport é um projeto acadêmico desenvolvido com o objetivo de propor uma solução tecnológica para auxiliar na gestão administrativa e esportiva da Associação Paraolímpica de Campinas (APC).

A proposta foi elaborada com base em pesquisa documental e busca facilitar a organização das informações, centralizar os registros e contribuir para a inclusão digital.

O sistema foi desenvolvido como um Produto Mínimo Viável (MVP), priorizando funcionalidades essenciais para a gestão de atletas, considerando aspectos de acessibilidade, usabilidade, desempenho e segurança das informações.

## 2. Objetivos

- Centralizar o cadastro de atletas.
- Facilitar a consulta e atualização das informações.
- Organizar os registros relacionados às modalidades esportivas.
- Disponibilizar indicadores básicos de gestão.
- Promover a acessibilidade digital.
- Contribuir para a organização administrativa e esportiva.

## 3. Funcionalidades implementadas

- Cadastro de atletas.
- Consulta de atletas cadastrados.
- Pesquisa por nome.
- Edição de informações.
- Exclusão de registros.
- Registro de telefone opcional.
- Identificação da modalidade esportiva.
- Controle de status ativo e inativo.
- Validação dos campos do formulário.
- Paginação de registros.
- Indicadores atualizados de acordo com os registros.
- Persistência das informações no banco de dados SQLite.
- Interface responsiva.
- Filtragem de atletas por status.

## 4. Tecnologias utilizadas

- Python 3.12
- Flask
- Flask-SQLAlchemy
- SQLAlchemy
- SQLite
- HTML5
- CSS3
- JavaScript
- Pytest
- Git e GitHub

## 5. Arquitetura

O projeto adota uma arquitetura monolítica organizada em três camadas:

- **Apresentação:** interfaces e interação com o usuário.
- **Negócio:** regras, processamento e validações do sistema.
- **Dados:** armazenamento e persistência das informações.

Essa organização facilita a manutenção do código e permite a implementação de melhorias futuras.

## 6. Estrutura do projeto

```text
IncluiSport/
│
├── app/
│   ├── static/
│   ├── templates/
│   │   ├── atletas.html
│   │   ├── base.html
│   │   ├── cadastro.html
│   │   └── index.html
│   ├── __init__.py
│   ├── models.py
│   ├── routes.py
│   └── services.py
│
├── docs/
│   └── relatorio_testes.md
│
├── Evidencias/
│   ├── 01_Testes_Funcionais/
│   ├── 02_Testes_Validacao/
│   ├── 03_Testes_Acessibilidade/
│   ├── 04_Testes_Desempenho/
│   ├── 05_Testes_Indicadores/
│   ├── 06_Testes_Persistencia/
│   ├── 07_Testes_Automatizados/
│   └── LEIA-ME.txt
│
├── instance/
│
├── tests/
│   ├── conftest.py
│   ├── test_rotas.py
│   ├── test_atletas.py
│   ├── test_validacoes.py
│   ├── test_paginacao.py
│   ├── test_indicadores.py
│   └── test_persistencia.py
│
├── .gitignore
├── gerar_atletas.py
├── README.md
├── requirements.txt
└── run.py
```

A pasta `instance/` é utilizada para o armazenamento local
do banco de dados SQLite e não é versionada no GitHub.

Os arquivos da pasta `tests/` são responsáveis pela
configuração e execução dos testes automatizados.

## 7. Instalação e execução

### 7.1. Pré-requisitos

- Python 3.12
- Git
- Navegador web
- Editor de código, como o Visual Studio Code

### 7.2. Criar o ambiente virtual

No terminal, dentro da pasta do projeto, execute:

```bash
python -m venv .venv
```

### 7.3. Ativar o ambiente virtual

No Windows, utilizando o PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 7.4. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 7.5. Executar a aplicação

```bash
python run.py
```

Após iniciar a aplicação, acesse o endereço:

http://127.0.0.1:5000

### 7.6. Geração de dados fictícios

Para facilitar a demonstração do sistema e a realização
de testes com maior volume de registros, o projeto
disponibiliza um script de geração de atletas fictícios.

Com a aplicação parada, execute:

```bash
python gerar_atletas.py
```

A geração de dados é opcional e destinada exclusivamente
ao ambiente de desenvolvimento e testes.

## 8. Acessibilidade e inclusão

Durante o desenvolvimento, foram considerados aspectos de acessibilidade digital, buscando proporcionar uma interface simples, organizada e de fácil utilização.

Entre os aspectos considerados estão:

- Navegação por teclado.
- Foco visual nos elementos interativos.
- Contraste entre textos e elementos da interface.
- Identificação dos campos dos formulários.
- Mensagens de confirmação e erro.
- Ampliação da interface.
- Responsividade.

O projeto está alinhado ao Objetivo de Desenvolvimento Sustentável 10 (ODS 10) – Redução das Desigualdades.

## 9. Testes e validação

Foram realizados testes em ambiente local para verificar o funcionamento das principais funcionalidades implementadas no MVP.

| Categoria | Objetivo |
|---|---|
| Testes funcionais | Verificar as funcionalidades do sistema |
| Testes de validação | Verificar as regras e os campos dos formulários |
| Testes de acessibilidade | Avaliar aspectos de navegação e utilização da interface |
| Testes de desempenho | Avaliar o comportamento do sistema com maior volume de registros |
| Testes de indicadores | Verificar a atualização dos indicadores |
| Testes de persistência | Verificar a manutenção dos dados após a reinicialização |

### 9.1. Testes de desempenho

Os testes foram realizados utilizando uma base de 502 atletas fictícios, considerando condições normais de conexão e um cenário simulado de rede limitada.

Configuração da rede limitada:

- Download: 1,6 Mbps.
- Upload: 750 Kbps.
- Latência: 150 ms.

### 9.2. Indicadores

Durante as diferentes etapas de testes, foram registrados
os seguintes valores:

| Indicador | Testes manuais | Conferência após os testes automatizados |
|---|---:|---:|
| Total de atletas | 502 | 503 |
| Atletas ativos | 402 | 403 |
| Atletas inativos | 100 | 100 |

Os valores correspondem a momentos distintos do
desenvolvimento e da validação do sistema.

Após a execução dos testes automatizados, foi confirmado
que os indicadores do banco de dados original permaneceram
inalterados, com 503 atletas fictícios.

Os resultados observados foram satisfatórios dentro dos
cenários avaliados.

### 9.3. Relatório e evidências

A documentação detalhada dos testes e as respectivas evidências estão disponíveis nos seguintes links:

- [Relatório de testes](docs/relatorio_testes.md)
- [Testes funcionais](Evidencias/01_Testes_Funcionais/)
- [Testes de validação](Evidencias/02_Testes_Validacao/)
- [Testes de acessibilidade](Evidencias/03_Testes_Acessibilidade/)
- [Testes de desempenho](Evidencias/04_Testes_Desempenho/)
- [Testes de indicadores](Evidencias/05_Testes_Indicadores/)
- [Testes de persistência](Evidencias/06_Testes_Persistencia/)
- [Testes automatizados](Evidencias/07_Testes_Automatizados/)

## 10. Ética e privacidade

Durante o desenvolvimento e a realização dos testes, foram utilizados exclusivamente dados fictícios, preservando a privacidade das informações.

O projeto foi desenvolvido com base em pesquisa documental, sem a participação direta da Associação Paraolímpica de Campinas (APC).

A aplicação possui finalidade acadêmica e não representa um sistema oficial da instituição.

## 11. Limitações do projeto

O IncluiSport foi desenvolvido como um MVP acadêmico e apresenta algumas limitações:

- Execução e testes realizados em ambiente local.
- Utilização de dados fictícios.
- Ausência de validação com usuários reais da instituição.
- Escopo concentrado na gestão de atletas e nos indicadores básicos.
- Necessidade de aprofundamento dos testes de acessibilidade e segurança.

## 12. Testes automatizados

O IncluiSport conta com uma suíte de testes automatizados
desenvolvida com Pytest, com o objetivo de verificar o
funcionamento das principais funcionalidades do sistema.

### Resultados

| Categoria | Testes | Aprovados |
|---|---:|---:|
| Rotas | 4 | 4 |
| Gestão de atletas | 8 | 8 |
| Validação de dados | 11 | 11 |
| Paginação | 6 | 6 |
| Indicadores | 7 | 7 |
| Persistência | 4 | 4 |
| **Total** | **40** | **40** |

- Taxa de aprovação: 100%
- Tempo de execução detalhada: 0,64 segundo
- Tempo de execução resumida: 0,60 segundo
- Python: 3.12.11
- Pytest: 8.4.2
- Data de execução: 06/12/2026

### Revalidação após melhorias de segurança

Após melhorias nas configurações de segurança do Flask,
os 40 testes automatizados foram executados novamente,
obtendo 100% de aprovação em 1,65 segundo.

Também foi confirmado o funcionamento da aplicação com
o modo debug desabilitado e a preservação dos indicadores
do banco de dados original.


### Como executar os testes

Execução detalhada:

```bash
python -m pytest tests/ -v
```

Execução resumida:

```bash
python -m pytest tests/ -q
```

Os testes utilizam bancos de dados SQLite temporários,
isolados do banco de dados original da aplicação.

Após a execução dos testes, foi confirmado que os
indicadores do banco original permaneceram inalterados,
com 503 atletas fictícios, sendo 403 ativos e 100 inativos.

### Documentação e evidências

- [Relatório de testes](docs/relatorio_testes.md)
- [Evidências dos testes automatizados](Evidencias/07_Testes_Automatizados/)

## 13. Melhorias futuras

- Implementação de controle de frequência e participação
  dos atletas.
- Geração de relatórios personalizados.
- Exportação de dados para Excel e PDF.
- Ampliação dos indicadores gerenciais.
- Implementação de autenticação e controle de acesso.
- Aprimoramento dos recursos de acessibilidade.
- Ampliação da cobertura dos testes automatizados.
- Implementação de integração contínua (CI) com GitHub Actions.
- Realização de testes de usabilidade com usuários reais.
- Adequação do sistema para implantação em ambiente
  de produção.


## 14. Status do projeto

MVP desenvolvido e testado em ambiente local.

O sistema possui funcionalidades de cadastro, consulta,
edição, exclusão, pesquisa, filtragem, paginação e
acompanhamento de indicadores de atletas.

Foram realizados testes manuais e automatizados, com
aprovação dos 40 cenários automatizados implementados.

O projeto foi desenvolvido para fins acadêmicos, com base
em pesquisa documental e utilização de dados fictícios,
sem implantação ou validação direta na instituição.

## 15. Autora

**Fernanda Noguera Soler**

Projeto acadêmico – Análise e Desenvolvimento de Sistemas.

2026
