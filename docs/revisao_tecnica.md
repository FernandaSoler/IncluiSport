# Relatório de Revisão Técnica do MVP – IncluiSport

## 1. Identificação

- Projeto: IncluiSport
- Autora: Fernanda Noguera Soler
- Curso: Análise e Desenvolvimento de Sistemas
- Data da revisão: 06/12/2026
- Branch: revisao-tecnica-mvp
- Branch de destino: main
- Repositório: https://github.com/FernandaSoler/IncluiSport

## 2. Objetivo da revisão técnica

Realizei uma revisão técnica do MVP IncluiSport com
o objetivo de identificar oportunidades de melhoria
no código desenvolvido, considerando aspectos de
arquitetura, organização, refatoração, legibilidade,
segurança e qualidade de software.

A revisão também teve como objetivo verificar se as
melhorias implementadas poderiam ser incorporadas
ao sistema sem comprometer as funcionalidades
desenvolvidas anteriormente.

Para organizar esse processo, criei uma branch
específica no Git, mantendo as alterações separadas
da versão principal do projeto.

## 3. Análise da arquitetura

O IncluiSport utiliza uma arquitetura monolítica
organizada em três camadas:

- Apresentação.
- Negócio.
- Dados.

A camada de apresentação é composta pelas interfaces
HTML, CSS e JavaScript, responsáveis pela interação
com o usuário.

A camada de negócio concentra as regras, validações
e operações relacionadas à gestão dos atletas.

A camada de dados é responsável pelo armazenamento
e pela persistência das informações, utilizando
SQLAlchemy e SQLite.

Durante a revisão, considerei que essa arquitetura
continua adequada ao escopo do MVP, principalmente
por facilitar o desenvolvimento, a manutenção e
a realização dos testes.

Não identifiquei a necessidade de modificar toda a
arquitetura neste momento. Optei por realizar melhorias
pontuais, preservando a organização existente.

## 4. Análise crítica do código

Durante a análise dos arquivos do projeto, identifiquei
que as operações de cadastro, edição e exclusão
utilizavam o método POST, mas ainda não possuíam
uma proteção específica contra solicitações
forjadas entre sites (CSRF).

Embora o sistema já apresentasse validações dos
campos, tratamento de erros e separação das regras
de negócio, considerei importante acrescentar uma
camada adicional de segurança aos formulários.

Também identifiquei a necessidade de adaptar os
testes automatizados para que continuassem
representando o comportamento real da aplicação
após essa implementação.

## 5. Melhoria de segurança implementada

Implementei a proteção contra Cross-Site Request
Forgery (CSRF), utilizando a biblioteca Flask-WTF.

Essa proteção utiliza tokens de segurança associados
à sessão do usuário para validar as solicitações
enviadas pelos formulários.

As operações protegidas foram:

- Cadastro de atletas.
- Edição de informações.
- Exclusão de registros.

As operações de consulta, pesquisa e paginação
continuaram utilizando o método GET, pois não
realizam alterações nos registros.

A proteção foi configurada de forma centralizada
na inicialização da aplicação, com validade do
token configurada para 3.600 segundos.

## 6. Refatoração e organização do código

Durante a revisão, procurei preservar a estrutura
existente do projeto e evitar alterações
desnecessárias nas regras de negócio.

Centralizei a configuração da proteção CSRF no
arquivo de inicialização da aplicação.

Também desenvolvi uma função auxiliar reutilizável
para localizar e obter os tokens de segurança
diretamente dos formulários HTML durante os testes.

Essa abordagem evitou a repetição da lógica de
extração dos tokens em diferentes testes e
contribuiu para melhorar a manutenção do código.

A proteção CSRF permaneceu habilitada nos testes
de integração, permitindo uma validação mais
próxima do funcionamento real da aplicação.

## 7. Legibilidade e manutenção

Procurei manter nomes de funções e variáveis
descritivos, comentários explicativos e uma
organização que facilitasse a compreensão do código.

Os testes específicos de segurança foram separados
em um novo arquivo, permitindo identificar
facilmente os cenários relacionados à proteção CSRF.

A documentação foi atualizada para registrar as
alterações realizadas e facilitar a continuidade
do desenvolvimento.

## 8. Arquivos modificados

| Arquivo | Alteração realizada |
|---|---|
| requirements.txt | Inclusão da biblioteca Flask-WTF |
| app/__init__.py | Configuração centralizada da proteção CSRF |
| app/templates/cadastro.html | Inclusão do token nos formulários de cadastro e edição |
| app/templates/atletas.html | Inclusão do token no formulário de exclusão |
| tests/conftest.py | Criação da função auxiliar para obtenção dos tokens |
| tests/test_atletas.py | Adaptação dos testes existentes |
| tests/test_seguranca.py | Criação de nove testes específicos de segurança |
| README.md | Atualização da documentação |
| docs/relatorio_testes.md | Registro dos novos testes e resultados |
| docs/revisao_tecnica.md | Documentação da revisão técnica |
| Evidencias/LEIA-ME.txt | Atualização da organização das evidências |

## 9. Testes de regressão

Após implementar a proteção CSRF, executei novamente
os 46 testes automatizados existentes.

O objetivo foi verificar se a nova camada de segurança
não comprometia as funcionalidades que já haviam
sido desenvolvidas e testadas.

| Indicador | Resultado |
|---|---:|
| Testes executados | 46 |
| Testes aprovados | 46 |
| Testes reprovados | 0 |
| Taxa de aprovação | 100% |
| Tempo de execução | 0,87 s |

Todos os cenários existentes foram aprovados.

## 10. Testes específicos de segurança

Foram desenvolvidos nove testes para verificar
o comportamento da aplicação diante de solicitações
com tokens ausentes, inválidos e válidos.

| ID | Cenário | Resultado |
|---|---|---|
| TS01 | Cadastro sem token | Aprovado |
| TS02 | Cadastro com token inválido | Aprovado |
| TS03 | Cadastro com token válido | Aprovado |
| TS04 | Edição sem token | Aprovado |
| TS05 | Edição com token inválido | Aprovado |
| TS06 | Edição com token válido | Aprovado |
| TS07 | Exclusão sem token | Aprovado |
| TS08 | Exclusão com token inválido | Aprovado |
| TS09 | Exclusão com token válido | Aprovado |

As solicitações sem token ou com token inválido
foram rejeitadas com o código HTTP 400.

As solicitações com tokens válidos permitiram
a realização das operações correspondentes.

Também verifiquei que as solicitações rejeitadas
não realizaram as alterações indevidas nos
registros do banco de dados de testes.

Os nove testes foram aprovados em 0,23 segundo.

## 11. Resultado geral dos testes automatizados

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

Ambiente utilizado:

- Sistema operacional: Windows.
- Python: 3.12.11.
- Pytest: 8.4.2.
- Flask-WTF: 1.3.0.
- Tempo de execução: 0,92 segundo.
- Taxa de aprovação: 100%.
- Data: 06/12/2026.

Após a atualização da documentação, foi realizada uma
nova execução resumida da suíte automatizada:

    python -m pytest tests/ -q

Resultado: 55 testes aprovados em 0,97 segundo,
mantendo a taxa de aprovação de 100%.

### 11.1. Validação no GitHub Actions

Após a abertura do Pull Request #1, a suíte
de testes automatizados foi executada no
ambiente Linux disponibilizado pelo GitHub Actions.

| Indicador | Resultado |
|---|---|
| Execução do workflow | #5 |
| Sistema operacional | Linux |
| Python | 3.12 |
| Testes executados | 55 |
| Testes aprovados | 55 |
| Testes reprovados | 0 |
| Taxa de aprovação | 100% |
| Tempo de execução do Pytest | 1,01 segundo |
| Tempo de execução do job | 13 segundos |
| Tempo total do workflow | 16 segundos |
| Status | Success |

### 11.2. Comparação entre os ambientes

| Indicador | Windows - Local | Linux - GitHub Actions |
|---|---|---|
| Testes executados | 55 | 55 |
| Testes aprovados | 55 | 55 |
| Testes reprovados | 0 | 0 |
| Taxa de aprovação | 100% | 100% |
| Tempo de execução do Pytest | 0,92 s | 1,01 s |

Os resultados demonstraram que todos os cenários
automatizados foram aprovados nos dois ambientes,
incluindo os nove novos testes específicos de
segurança CSRF.

A aprovação dos testes contribuiu para verificar
a manutenção das funcionalidades avaliadas após
as alterações realizadas durante a revisão técnica.

Os tempos registrados não representam uma comparação
definitiva de desempenho entre os sistemas operacionais.

## 12. Evolução dos testes

| Etapa | Quantidade | Aprovação |
|---|---:|---:|
| Implementação inicial | 40 | 100% |
| Ampliação dos testes funcionais | 46 | 100% |
| Revisão técnica e segurança | 55 | 100% |

A quantidade de testes aumentou 19,57% em relação
à etapa anterior e 37,5% em relação à implementação
inicial.

Esses resultados representam o crescimento da
quantidade de testes automatizados, não uma
medição percentual da cobertura do código.

## 13. Validação manual

Além dos testes automatizados, realizei uma
validação manual pelo navegador para verificar
o funcionamento da aplicação após a implementação
da proteção CSRF.

Foram verificadas as seguintes funcionalidades:

- Acesso à página inicial.
- Consulta dos indicadores.
- Listagem de atletas.
- Cadastro de um atleta fictício.
- Pesquisa do atleta cadastrado.
- Edição da modalidade esportiva.
- Alteração do status.
- Exclusão do registro utilizado no teste.
- Retorno dos indicadores aos valores anteriores.

As funcionalidades avaliadas apresentaram
comportamento satisfatório.

## 14. Controle de versão e Pull Request

Para realizar a revisão técnica, utilizei uma
branch específica denominada `revisao-tecnica-mvp`.

Essa estratégia permitiu organizar as alterações,
preservar a versão principal e analisar as
diferenças antes da integração do código.

Após a implementação das melhorias e a aprovação
dos testes locais, publiquei a branch no GitHub
e abri o Pull Request #1, direcionado à branch
principal do projeto.

### 14.1. Identificação do Pull Request

| Informação | Descrição |
|---|---|
| Pull Request | #1 |
| Título | Revisão técnica do MVP: proteção CSRF e testes de segurança |
| Branch de origem | revisao-tecnica-mvp |
| Branch de destino | main |
| Commit da implementação | bd78c1e |
| Validação local | 55 testes aprovados |
| Validação manual | Concluída |
| Autorrevisão técnica | Publicada |
| Validação no GitHub Actions | 55 testes aprovados |
| Situação da integração | Pendente |

[Consultar Pull Request #1](https://github.com/FernandaSoler/IncluiSport/pull/1)

### 14.2. Autorrevisão técnica do código

Utilizei a funcionalidade Files changed do GitHub
para analisar as alterações realizadas nos arquivos
do projeto.

Durante essa etapa, registrei oito comentários
diretamente nos arquivos modificados, considerando
aspectos de arquitetura, refatoração, legibilidade,
segurança, manutenção e qualidade de software.

| Nº | Arquivo | Aspecto analisado |
|---|---|---|
| 1 | app/templates/atletas.html | Proteção CSRF na exclusão de atletas |
| 2 | app/templates/cadastro.html | Proteção CSRF nos formulários de cadastro e edição |
| 3 | app/__init__.py | Arquitetura e centralização das configurações |
| 4 | requirements.txt | Gerenciamento de dependências |
| 5 | tests/conftest.py | Refatoração e reutilização de código |
| 6 | tests/test_atletas.py | Testes de regressão |
| 7 | tests/test_seguranca.py | Testes específicos de segurança |
| 8 | docs/revisao_tecnica.md | Documentação e oportunidades de melhoria |

Além dos comentários individuais, publiquei um
comentário geral consolidando os resultados
da autorrevisão técnica.

Por se tratar de um projeto acadêmico individual,
a revisão foi realizada por mim, sem avaliação
independente de outro desenvolvedor.

### 14.3. Análise crítica da arquitetura

Durante a autorrevisão, avaliei a necessidade de
alterações na arquitetura do sistema.

Considerei que a arquitetura monolítica organizada
em três camadas permanece adequada ao escopo
do MVP.

A implementação da proteção CSRF foi realizada
de forma centralizada, preservando a separação
entre apresentação, regras de negócio e dados.

Optei por manter a arquitetura existente,
evitando alterações estruturais desnecessárias
nesta etapa do projeto.

### 14.4. Análise crítica da refatoração

A principal oportunidade de refatoração foi
identificada na adaptação dos testes automatizados
para utilização dos tokens CSRF.

A criação de uma função auxiliar reutilizável
no arquivo tests/conftest.py evitou a repetição
da lógica de obtenção dos tokens nos testes.

Essa abordagem contribuiu para facilitar
a manutenção e a organização do código,
preservando as regras de negócio existentes.

### 14.5. Análise crítica da legibilidade

Durante a revisão, procurei manter nomes
descritivos para funções e variáveis, além
de comentários que facilitassem a compreensão
das alterações implementadas.

A separação dos testes específicos de segurança
em um arquivo próprio também contribuiu para
melhorar a organização do projeto.

A atualização da documentação permitiu registrar
as decisões tomadas e facilitar futuras
manutenções.

### 14.6. Análise crítica da segurança

Identifiquei a ausência de proteção específica
contra solicitações forjadas entre sites nas
operações de cadastro, edição e exclusão.

Para tratar essa oportunidade de melhoria,
implementei a proteção CSRF utilizando
a biblioteca Flask-WTF.

Os nove testes específicos de segurança
demonstraram que solicitações com tokens
ausentes ou inválidos foram rejeitadas,
preservando os registros nos cenários avaliados.

Entretanto, reconheço que ainda existem
oportunidades de melhoria relacionadas à
autenticação, autorização, controle de acesso
e ampliação dos testes de segurança.

### 14.7. Validação pela integração contínua

A abertura do Pull Request acionou automaticamente
o workflow configurado no GitHub Actions.

A execução número 5 foi concluída com sucesso,
aprovando todos os 55 testes automatizados
no ambiente Linux.

O Pytest apresentou tempo de execução de
1,01 segundo, enquanto o job foi concluído
em 13 segundos e o workflow completo
em 16 segundos.

Esses resultados contribuíram para verificar
que as melhorias implementadas não comprometeram
as funcionalidades avaliadas pelos testes.

### 14.8. Oportunidade de manutenção do workflow

Durante a execução do GitHub Actions, foi
apresentado um aviso relacionado à descontinuação
do Node.js 20 utilizado pelas ações do workflow.

O aviso não comprometeu a execução dos testes.

Registrei essa informação como uma oportunidade
de manutenção futura, considerando a necessidade
de acompanhar as atualizações das ferramentas
utilizadas na integração contínua.

### 14.9. Resultado da autorrevisão

A autorrevisão técnica foi concluída com a
publicação dos oito comentários individuais
e do comentário geral no Pull Request #1.

Os 55 testes automatizados foram aprovados
nos ambientes Windows e Linux, sem falhas
identificadas nos cenários avaliados.

A validação manual também apresentou resultados
satisfatórios.

A integração das alterações à branch main
permanece pendente até a conclusão da
conferência final da documentação.

### Links para consulta

- [Pull Request #1](https://github.com/FernandaSoler/IncluiSport/pull/1)
- [Repositório IncluiSport](https://github.com/FernandaSoler/IncluiSport)
- [GitHub Actions](https://github.com/FernandaSoler/IncluiSport/actions)
- [Configuração do workflow](../.github/workflows/tests.yml)
- [Relatório de testes](relatorio_testes.md)

## 15. Evidências

As evidências foram organizadas com o objetivo
de registrar as etapas de implementação,
testes, revisão técnica e validação das
melhorias realizadas no IncluiSport.

### 15.1. Evidências dos testes automatizados

- [Testes de atletas após CSRF](../Evidencias/07_Testes_Automatizados/14_Pytest_Atletas_Apos_CSRF.png)
- [Regressão dos 46 testes](../Evidencias/07_Testes_Automatizados/15_Pytest_Regressao_46_Testes_CSRF.png)
- [Testes de segurança CSRF](../Evidencias/07_Testes_Automatizados/16_Pytest_Seguranca_CSRF.png)
- [Execução completa dos 55 testes](../Evidencias/07_Testes_Automatizados/17_Pytest_Execucao_Completa_55.png)

### 15.2. Evidências da revisão técnica e Pull Request

| ID | Evidência | Arquivo |
|---|---|---|
| RT01 | Validação manual após implementação CSRF | [01_Validacao_Manual_Apos_CSRF.png](../Evidencias/09_Revisao_Tecnica_Pull_Request/01_Validacao_Manual_Apos_CSRF.png) |
| RT02 | Abertura do Pull Request #1 | [02_Abertura_Pull_Request.png](../Evidencias/09_Revisao_Tecnica_Pull_Request/02_Abertura_Pull_Request.png) |
| RT03 | Publicação da autorrevisão técnica | [03_Autorrevisao_Codigo.png](../Evidencias/09_Revisao_Tecnica_Pull_Request/03_Autorrevisao_Codigo.png) |
| RT04 | Execução automática do GitHub Actions | [04_GitHub_Actions_Pull_Request.png](../Evidencias/09_Revisao_Tecnica_Pull_Request/04_GitHub_Actions_Pull_Request.png) |
| RT05 | Aprovação dos 55 testes no GitHub Actions | [05_Pytest_55_Testes_GitHub.png](../Evidencias/09_Revisao_Tecnica_Pull_Request/05_Pytest_55_Testes_GitHub.png) |

As evidências permitem acompanhar as melhorias
implementadas, os resultados dos testes locais,
a abertura do Pull Request, a publicação dos
comentários de autorrevisão e a validação
automatizada no GitHub Actions.

[Consultar todas as evidências da revisão técnica](../Evidencias/09_Revisao_Tecnica_Pull_Request/)

[Consultar Pull Request #1](https://github.com/FernandaSoler/IncluiSport/pull/1)

[Consultar GitHub Actions](https://github.com/FernandaSoler/IncluiSport/actions)

## 16. Limitações e melhorias futuras

Apesar dos resultados satisfatórios, reconheço
que a proteção CSRF representa apenas uma parte
da segurança necessária para uma aplicação web.

A aprovação dos 55 testes automatizados não
representa uma garantia de ausência de falhas,
cobertura integral do código ou certificação
completa de segurança e acessibilidade.

Entre as melhorias futuras, destaco:

- Implementação de autenticação.
- Controle de acesso e permissões.
- Testes de expiração dos tokens CSRF.
- Ampliação dos testes de segurança.
- Personalização das mensagens de erro.
- Ampliação da cobertura de testes.
- Aprimoramento dos recursos de acessibilidade.
- Atualização das ações utilizadas no GitHub Actions.
- Validação com usuários reais.
- Adequação para implantação em produção.

A revisão técnica foi realizada pela própria
autora do projeto, sem avaliação independente
de outros desenvolvedores.

O projeto continua sendo um MVP acadêmico,
desenvolvido com dados fictícios e pesquisa
documental, sem implantação ou validação
direta na instituição.

## 17. Conclusão

A revisão técnica foi importante para que eu
pudesse analisar de forma mais crítica o sistema
que desenvolvi e identificar oportunidades de
melhoria além das funcionalidades inicialmente
propostas.

Durante esse processo, consegui aplicar conceitos
de arquitetura, segurança, refatoração,
organização de código, controle de versão,
testes automatizados e integração contínua.

Ao analisar a arquitetura do IncluiSport,
considerei que a estrutura monolítica organizada
em três camadas continua adequada às necessidades
do MVP.

Optei por realizar melhorias pontuais,
preservando a organização existente e evitando
alterações desnecessárias nas funcionalidades
já desenvolvidas.

A implementação da proteção CSRF contribuiu para
melhorar a segurança das operações que realizam
alterações nos registros dos atletas.

Também identifiquei oportunidades de melhorar
a organização dos testes automatizados, utilizando
uma função auxiliar reutilizável e separando
os testes específicos de segurança.

Após a implementação das melhorias, os 46 testes
existentes permaneceram aprovados.

Com a inclusão dos nove novos testes de segurança,
a suíte passou a contar com 55 testes automatizados,
representando um crescimento de 37,5% em relação
aos 40 testes inicialmente desenvolvidos.

Todos os 55 testes foram aprovados no ambiente
local Windows, com tempo de execução de
0,92 segundo.

Uma nova execução resumida também apresentou
100% de aprovação, com tempo de 0,97 segundo.

Além dos testes automatizados, realizei uma
validação manual pelo navegador, verificando
o funcionamento das principais operações
do sistema após a implementação da proteção CSRF.

Para organizar e registrar as alterações,
utilizei uma branch específica e abri o
Pull Request #1 no GitHub.

Durante a autorrevisão, publiquei oito comentários
diretamente nos arquivos modificados, analisando
aspectos de arquitetura, refatoração, legibilidade,
segurança, testes e documentação.

Essa etapa me permitiu refletir sobre as decisões
tomadas durante o desenvolvimento e compreender
melhor a importância de justificar e documentar
as alterações realizadas no código.

A abertura do Pull Request acionou automaticamente
a execução dos testes no GitHub Actions.

Os 55 testes foram novamente aprovados, desta
vez no ambiente Linux, com taxa de aprovação
de 100% e tempo de execução de 1,01 segundo.

O workflow foi concluído com sucesso em
16 segundos.

Durante essa execução, também identifiquei
uma oportunidade de manutenção futura relacionada
à atualização das ações utilizadas na integração
contínua.

Considero que os resultados foram satisfatórios
dentro do escopo acadêmico do IncluiSport,
demonstrando que as melhorias implementadas
não comprometeram as funcionalidades avaliadas.

Reconheço que ainda existem oportunidades de
evolução, principalmente relacionadas à
autenticação, controle de acesso, segurança,
acessibilidade e validação com usuários reais.

Essa experiência contribuiu para o meu
aprendizado sobre a importância da revisão
de código e da utilização de boas práticas
de engenharia de software.

Percebi que desenvolver um sistema não consiste
apenas em implementar funcionalidades, mas
também em avaliar sua qualidade, identificar
possíveis falhas, organizar o código e buscar
melhorias contínuas.

A utilização do Git, GitHub, Pull Request,
Pytest e GitHub Actions também me permitiu
aproximar o desenvolvimento do projeto
acadêmico das práticas utilizadas no
mercado de trabalho.

O IncluiSport permanece como um MVP acadêmico,
desenvolvido com base em pesquisa documental
e dados fictícios, sem implantação ou validação
direta na Associação Paraolímpica de Campinas.

A autorrevisão técnica e a validação automatizada
foram concluídas, restando a conferência final
da documentação e a integração das alterações
à branch principal do projeto.
