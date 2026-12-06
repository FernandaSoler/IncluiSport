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

Também corrigi um erro de espaçamento na mensagem
de confirmação de exclusão de atletas.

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

Essa estratégia permite organizar as alterações,
preservar a versão principal e analisar as
diferenças antes da integração do código.

A integração será realizada por meio de um Pull
Request direcionado à branch `main`.

O GitHub Actions será utilizado para executar
automaticamente a suíte de testes durante o
processo de revisão.

### Registro do Pull Request

- Branch de origem: revisao-tecnica-mvp.
- Branch de destino: main.
- Link do Pull Request: a registrar após a abertura.
- Validação local: 55 testes aprovados.
- Validação no GitHub Actions: pendente.
- Situação da integração: pendente.

## 15. Evidências

As evidências dos testes automatizados estão
disponíveis nos seguintes arquivos:

- [Testes de atletas após CSRF](../Evidencias/07_Testes_Automatizados/14_Pytest_Atletas_Apos_CSRF.png)
- [Regressão dos 46 testes](../Evidencias/07_Testes_Automatizados/15_Pytest_Regressao_46_Testes_CSRF.png)
- [Testes de segurança CSRF](../Evidencias/07_Testes_Automatizados/16_Pytest_Seguranca_CSRF.png)
- [Execução completa dos 55 testes](../Evidencias/07_Testes_Automatizados/17_Pytest_Execucao_Completa_55.png)
- [Validação manual após implementação CSRF](../Evidencias/09_Revisao_Tecnica_Pull_Request/01_Validacao_Manual_Apos_CSRF.png)

As evidências da validação manual e do processo
de Pull Request serão organizadas na pasta:

[Evidências da revisão técnica](../Evidencias/09_Revisao_Tecnica_Pull_Request/)

## 16. Limitações e melhorias futuras

Apesar dos resultados satisfatórios, reconheço
que a proteção CSRF representa apenas uma parte
da segurança necessária para uma aplicação web.

Entre as melhorias futuras, destaco:

- Implementação de autenticação.
- Controle de acesso e permissões.
- Testes de expiração dos tokens CSRF.
- Ampliação dos testes de segurança.
- Personalização das mensagens de erro.
- Ampliação da cobertura de testes.
- Validação com usuários reais.
- Adequação para implantação em produção.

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
de segurança, refatoração, organização de código,
controle de versão e testes automatizados.

A implementação da proteção CSRF contribuiu para
melhorar a segurança das operações que realizam
alterações nos registros dos atletas.

A aprovação dos 55 testes automatizados, juntamente
com a validação manual, demonstrou que as
funcionalidades avaliadas continuaram funcionando
após as melhorias implementadas.

Essa experiência também contribuiu para o meu
aprendizado sobre a importância da revisão de
código e da utilização de boas práticas de
engenharia de software durante o desenvolvimento
de uma aplicação.

A próxima etapa consiste na abertura do Pull
Request e na validação das alterações por meio
da integração contínua no GitHub Actions.
