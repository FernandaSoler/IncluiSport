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
- Proteção CSRF nos formulários de cadastro, edição e exclusão.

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
- GitHub Actions
- Flask-WTF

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
├── .github/
│   └── workflows/
│       └── tests.yml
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
│   ├── relatorio_testes.md
│   └── revisao_tecnica.md
│
├── Evidencias/
│   ├── 01_Testes_Funcionais/
│   ├── 02_Testes_Validacao/
│   ├── 03_Testes_Acessibilidade/
│   ├── 04_Testes_Desempenho/
│   ├── 05_Testes_Indicadores/
│   ├── 06_Testes_Persistencia/
│   ├── 07_Testes_Automatizados/
│   ├── 08_Publicacao_GitHub/
│   ├── 09_Revisao_Tecnica_Pull_Request/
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
│   ├── test_persistencia.py
│   └── test_seguranca.py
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

O arquivo `.github/workflows/tests.yml` configura a integração contínua no GitHub Actions.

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

No Windows, utilizando o PowerShell e uma instalação
convencional do Python:

```powershell
.\.venv\Scripts\Activate.ps1
```

Para ambientes Python instalados pelo MSYS2, cuja
estrutura utiliza a pasta `bin`:

```powershell
.\.venv\bin\Activate.ps1
```

Após a ativação, verifique a versão do Python:

```powershell
python --version
```

O projeto foi desenvolvido utilizando Python 3.12.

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

Foram realizados testes manuais em ambiente local e testes automatizados em Windows e Linux (GitHub Actions) para verificar o funcionamento das principais funcionalidades implementadas no MVP.

| Categoria | Objetivo |
|---|---|
| Testes funcionais | Verificar as funcionalidades do sistema |
| Testes de validação | Verificar as regras e os campos dos formulários |
| Testes de acessibilidade | Avaliar aspectos de navegação e utilização da interface |
| Testes de desempenho | Avaliar o comportamento do sistema com maior volume de registros |
| Testes de indicadores | Verificar a atualização dos indicadores |
| Testes de persistência | Verificar a manutenção dos dados após a reinicialização |
| Testes automatizados | Verificar funcionalidades e cenários de erro com Pytest |
| Integração contínua | Executar automaticamente os testes no GitHub Actions |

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
- [Publicação no GitHub](Evidencias/08_Publicacao_GitHub/)
- [Relatório de revisão técnica](docs/revisao_tecnica.md)
- [Evidências da revisão técnica](Evidencias/09_Revisao_Tecnica_Pull_Request/)

## 10. Ética e privacidade

Durante o desenvolvimento e a realização dos testes, foram utilizados exclusivamente dados fictícios, preservando a privacidade das informações.

O projeto foi desenvolvido com base em pesquisa documental, sem a participação direta da Associação Paraolímpica de Campinas (APC).

A aplicação possui finalidade acadêmica e não representa um sistema oficial da instituição.

## 11. Limitações do projeto

O IncluiSport foi desenvolvido como um MVP acadêmico e apresenta algumas limitações:

- Aplicação executada em ambiente local, sem implantação em produção.
- Utilização de dados fictícios.
- Ausência de validação com usuários reais da instituição.
- Escopo concentrado na gestão de atletas e nos indicadores básicos.
- Necessidade de aprofundamento dos testes de acessibilidade e segurança.

## 12. Testes automatizados

O IncluiSport conta com uma suíte de testes automatizados
desenvolvida com Pytest, com o objetivo de verificar o
funcionamento das principais funcionalidades do sistema.

### Resultados iniciais (40 testes)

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

### Ampliação dos testes automatizados

Foram acrescentados seis testes para verificar o comportamento das rotas de edição e exclusão em situações inválidas:

- Edição de atleta inexistente (HTTP 404).
- Edição com nome vazio.
- Edição com data de nascimento futura.
- Exclusão de atleta inexistente, preservando os demais registros.
- Tentativa de exclusão pelo método GET (HTTP 405).
- Edição com status inválido.

| Categoria | Testes | Aprovados |
|---|---:|---:|
| Rotas | 4 | 4 |
| Gestão de atletas | 14 | 14 |
| Validação de dados | 11 | 11 |
| Paginação | 6 | 6 |
| Indicadores | 7 | 7 |
| Persistência | 4 | 4 |
| **Total** | **46** | **46** |

A quantidade de testes aumentou 15%, com aprovação de todos os cenários executados.

### Revisão técnica e proteção CSRF

Durante a revisão técnica do MVP, foi identificada
a oportunidade de melhorar a segurança das operações
de cadastro, edição e exclusão de atletas.

Foi implementada a proteção contra Cross-Site Request
Forgery (CSRF), utilizando a biblioteca Flask-WTF.

As principais melhorias realizadas foram:

- Configuração centralizada da proteção CSRF.
- Inclusão de tokens de segurança nos formulários POST.
- Adaptação dos testes automatizados existentes.
- Criação de uma função auxiliar reutilizável para
  obtenção dos tokens durante os testes.
- Criação de nove testes específicos de segurança.
- Validação manual das funcionalidades pelo navegador.

Os 46 testes existentes foram executados novamente
após a implementação da proteção CSRF, obtendo
100% de aprovação em 0,87 segundo.

### Resultados dos testes de segurança

| Operação | Token ausente | Token inválido | Token válido |
|---|---|---|---|
| Cadastro | HTTP 400 | HTTP 400 | Permitido |
| Edição | HTTP 400 | HTTP 400 | Permitida |
| Exclusão | HTTP 400 | HTTP 400 | Permitida |

Os nove testes específicos de segurança foram aprovados
em 0,23 segundo.

Também foi verificado que as solicitações rejeitadas
não realizaram as alterações indevidas no banco de
dados de testes.

### Resultado atualizado da suíte automatizada

| Categoria | Testes | Aprovados |
|---|---:|---:|
| Rotas | 4 | 4 |
| Gestão de atletas | 14 | 14 |
| Validação de dados | 11 | 11 |
| Paginação | 6 | 6 |
| Indicadores | 7 | 7 |
| Persistência | 4 | 4 |
| Segurança CSRF | 9 | 9 |
| **Total** | **55** | **55** |

- Taxa de aprovação: 100%.
- Testes reprovados: 0.
- Tempo de execução completa: 0,92 segundo.
- Ambiente: Windows.
- Python: 3.12.11.
- Pytest: 8.4.2.
- Flask-WTF: 1.3.0.
- Data de execução: 06/12/2026.

A quantidade de testes automatizados aumentou 19,57%
em relação à suíte anterior de 46 testes e 37,5%
em relação à suíte inicial de 40 testes.

Esses percentuais representam o crescimento da
quantidade de testes, não a cobertura de código.

A validação manual pelo navegador também foi concluída
com sucesso, incluindo cadastro, pesquisa, edição,
alteração de status e exclusão de um atleta fictício.

A revisão foi desenvolvida na branch
`revisao-tecnica-mvp`, com a abertura do Pull Request
#1 para integração à branch `main`.

Durante o processo, foi realizada uma autorrevisão
técnica, com oito comentários registrados diretamente
nos arquivos modificados no GitHub.

A análise contemplou aspectos de arquitetura,
refatoração, legibilidade, gerenciamento de
dependências, segurança, testes automatizados
e documentação.

A suíte de 55 testes foi aprovada tanto no ambiente
local Windows quanto no ambiente Linux utilizado
pelo GitHub Actions.

- [Pull Request #1 - Revisão técnica do MVP](https://github.com/FernandaSoler/IncluiSport/pull/1)

- [Documento de revisão técnica](docs/revisao_tecnica.md)
- [Evidências da revisão técnica](Evidencias/09_Revisao_Tecnica_Pull_Request/)

### Integração contínua (CI)

O GitHub Actions foi configurado para executar os testes
automaticamente em pushes e pull requests direcionados
à branch `main`, além de permitir execução manual.

O fluxo utiliza Linux e Python 3.12, instala e verifica
as dependências e executa o Pytest.

| Execução | Ambiente | Resultado | Tempo do Pytest |
|---|---|---|---:|
| Primeira execução da CI (`7f7ac9b`) | Linux, Python 3.12.16 | 40/40 | 0,61 s |
| Suíte ampliada | Windows, Python 3.12.11 | 46/46 | 0,72 s |
| Suíte ampliada (`f0245b1`) | Linux, Python 3.12.16 | 46/46 | 0,77 s |
| Regressão após implementação CSRF | Windows, Python 3.12.11 | 46/46 | 0,87 s |
| Revisão técnica e segurança | Windows, Python 3.12.11 | 55/55 | 0,92 s |
| Revalidação da suíte completa | Windows, Python 3.12.11 | 55/55 | 0,97 s |
| Pull Request #1 - Execução #5 | Linux, Python 3.12 | 55/55 | 1,01 s |

### Validação do Pull Request

A abertura do Pull Request #1 acionou automaticamente
o workflow de testes no GitHub Actions.

| Informação | Resultado |
|---|---|
| Pull Request | #1 |
| Execução do workflow | #5 |
| Branch de origem | revisao-tecnica-mvp |
| Branch de destino | main |
| Commit da implementação | bd78c1e |
| Gatilho | pull_request |
| Status | Success |
| Testes executados | 55 |
| Testes aprovados | 55 |
| Testes reprovados | 0 |
| Taxa de aprovação | 100% |
| Tempo do Pytest | 1,01 segundo |
| Tempo do job | 13 segundos |
| Tempo total do workflow | 16 segundos |

Os resultados demonstraram a aprovação dos cenários
avaliados nos ambientes Windows e Linux, incluindo
os nove novos testes específicos de segurança CSRF.

Durante a execução, foi apresentado um aviso relacionado
à descontinuação do Node.js 20 utilizado pelas ações
do workflow.

O aviso não comprometeu a execução dos testes, mas
foi identificado como uma oportunidade de manutenção
futura da integração contínua.

Os resultados obtidos não representam certificação
integral de segurança ou acessibilidade.

- [Pull Request #1](https://github.com/FernandaSoler/IncluiSport/pull/1)
- [Histórico de execuções do GitHub Actions](https://github.com/FernandaSoler/IncluiSport/actions/workflows/tests.yml)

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

Na conferência realizada após a suíte inicial de 40 testes, foi confirmado que os
indicadores do banco original permaneceram inalterados,
com 503 atletas fictícios, sendo 403 ativos e 100 inativos.

### Documentação e evidências

- [Relatório de testes](docs/relatorio_testes.md)
- [Relatório de revisão técnica](docs/revisao_tecnica.md)
- [Evidências dos testes automatizados](Evidencias/07_Testes_Automatizados/)
- [Evidências da publicação e integração contínua](Evidencias/08_Publicacao_GitHub/)
- [Evidências da revisão técnica e Pull Request](Evidencias/09_Revisao_Tecnica_Pull_Request/)

### Evidências da autorrevisão técnica

| Evidência | Descrição |
|---|---|
| [01 - Validação manual](Evidencias/09_Revisao_Tecnica_Pull_Request/01_Validacao_Manual_Apos_CSRF.png) | Funcionamento do sistema após a implementação da proteção CSRF |
| [02 - Abertura do Pull Request](Evidencias/09_Revisao_Tecnica_Pull_Request/02_Abertura_Pull_Request.png) | Registro da abertura do Pull Request #1 |
| [03 - Autorrevisão do código](Evidencias/09_Revisao_Tecnica_Pull_Request/03_Autorrevisao_Codigo.png) | Publicação dos comentários da revisão técnica |
| [04 - GitHub Actions](Evidencias/09_Revisao_Tecnica_Pull_Request/04_GitHub_Actions_Pull_Request.png) | Execução automática do workflow vinculada ao Pull Request |
| [05 - Aprovação dos 55 testes](Evidencias/09_Revisao_Tecnica_Pull_Request/05_Pytest_55_Testes_GitHub.png) | Resultado dos testes automatizados no ambiente Linux |

## 13. Melhorias futuras

- Implementação de controle de frequência e participação dos atletas.
- Geração de relatórios personalizados.
- Exportação de dados para Excel e PDF.
- Ampliação dos indicadores gerenciais.
- Implementação de autenticação e controle de acesso.
- Aprimoramento dos recursos de acessibilidade.
- Ampliação da cobertura dos testes automatizados.
- Realização de testes de usabilidade com usuários reais.
- Adequação do sistema para implantação em ambiente de produção.
- Implementação de testes de expiração dos tokens CSRF.
- Ampliação dos testes específicos de segurança.
- Personalização das mensagens de erro relacionadas à proteção CSRF.
- Atualização das versões das ações do GitHub Actions
  para acompanhar a evolução das versões do Node.js
  utilizadas pela integração contínua.

## 14. Status do projeto

MVP desenvolvido e testado em ambiente local, com
código-fonte publicado em repositório público no
GitHub e integração contínua configurada.

O sistema possui funcionalidades de cadastro, consulta,
edição, exclusão, pesquisa, filtragem, paginação e
acompanhamento de indicadores de atletas.

Durante a revisão técnica, foi implementada a proteção
CSRF nas operações de cadastro, edição e exclusão.

A suíte de testes automatizados evoluiu de 40 para
46 testes e, posteriormente, para 55 testes, incluindo
cenários específicos de segurança.

Todos os 55 testes foram aprovados nos ambientes
Windows e Linux, com taxa de aprovação de 100%.

A revisão técnica foi registrada por meio do Pull
Request #1, contendo oito comentários de autorrevisão
relacionados à arquitetura, refatoração, legibilidade,
segurança, testes e documentação.

A execução automática do GitHub Actions vinculada
ao Pull Request foi concluída com sucesso, aprovando
todos os 55 testes em 1,01 segundo.

### Situação atual

- Desenvolvimento do MVP: concluído.
- Testes funcionais: concluídos.
- Testes de validação: concluídos.
- Testes de acessibilidade previstos: concluídos.
- Testes de desempenho previstos: concluídos.
- Testes de persistência: concluídos.
- Publicação no GitHub: concluída.
- Integração contínua: configurada e validada.
- Revisão técnica do código: concluída.
- Proteção CSRF: implementada e testada.
- Testes automatizados: 55 de 55 aprovados.
- Autorrevisão no Pull Request: publicada.
- Validação do Pull Request pelo GitHub Actions: concluída.
- Integração da branch de revisão à main: pendente.

### Links do projeto

- [Repositório público do IncluiSport](https://github.com/FernandaSoler/IncluiSport)
- [Pull Request #1 - Revisão técnica](https://github.com/FernandaSoler/IncluiSport/pull/1)
- [GitHub Actions](https://github.com/FernandaSoler/IncluiSport/actions)
- [Relatório de testes](docs/relatorio_testes.md)
- [Relatório de revisão técnica](docs/revisao_tecnica.md)

O projeto foi desenvolvido para fins acadêmicos, com
base em pesquisa documental e utilização de dados
fictícios, sem implantação ou validação direta na
instituição.

## 15. Autora

**Fernanda Noguera Soler**

Projeto acadêmico – Análise e Desenvolvimento de Sistemas.

2026
