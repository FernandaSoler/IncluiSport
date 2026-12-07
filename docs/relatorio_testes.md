# Relatório de Testes – IncluiSport

## 1. Identificação do projeto

- **Projeto:** IncluiSport
- **Autora:** Fernanda Noguera Soler
- **Curso:** Análise e Desenvolvimento de Sistemas
- **Ano:** 2026
- **Organização de referência:** Associação Paraolímpica de Campinas (APC)

## 2. Objetivo dos testes

Os testes foram realizados com o objetivo de verificar o funcionamento do sistema IncluiSport, identificando possíveis falhas e avaliando a qualidade das funcionalidades desenvolvidas.

Foram considerados aspectos relacionados ao cadastro, consulta, pesquisa, edição e exclusão de atletas, além da validação dos dados, acessibilidade, desempenho, atualização dos indicadores e persistência das informações.

O projeto foi desenvolvido com base em pesquisa documental, utilizando dados fictícios para a realização dos testes, sem a participação direta da organização de referência.

Também foram realizados testes automatizados de regressão
e segurança, com o objetivo de verificar o funcionamento
das funcionalidades após a implementação da proteção CSRF.

## 3. Ambiente de testes

Os testes manuais foram realizados em ambiente local, utilizando as seguintes ferramentas e tecnologias:

- Sistema operacional: Windows
- Editor de código: Visual Studio Code
- Linguagem de programação: Python 3.12
- Framework: Flask
- Banco de dados: SQLite
- ORM: SQLAlchemy
- Tecnologias de interface: HTML e CSS
- Navegador: Microsoft Edge
- Ferramenta de inspeção: DevTools
- Endereço local: http://127.0.0.1:5000
- Base de testes de desempenho: 502 atletas fictícios

Para os testes de desempenho em condições de conexão limitada, foi criado um perfil personalizado no navegador com os seguintes parâmetros:

- Download: 1,6 Mbps
- Upload: 750 Kbps
- Latência: 150 ms
- Perda de pacotes: 0%
- Cache do navegador desabilitado

### 3.1. Ambiente de testes automatizados

Os testes automatizados foram executados em dois ambientes distintos:

| Configuração | Ambiente local | GitHub Actions |
|---|---|---|
| Sistema operacional | Windows | Linux |
| Python | 3.12.11 | 3.12.16 |
| Pytest | 8.4.2 | 8.4.2 |
| Framework | Flask | Flask |
| Banco de dados | SQLite | SQLite |
| Tipo de execução | Local | Integração contínua |
| Data de validação | 06/12/2026 | 06/12/2026 |

Os testes utilizaram bancos de dados temporários,
isolados do banco de dados original da aplicação,
com dados exclusivamente fictícios.

Durante a revisão técnica do MVP, também foram utilizadas
as bibliotecas Flask-WTF 1.3.0 e WTForms 3.3.2.

A suíte anterior de 46 testes foi aprovada nos ambientes
Windows e Linux.

Após a revisão técnica e a implementação da proteção
CSRF, a suíte foi ampliada para 55 testes automatizados,
todos aprovados tanto no ambiente local Windows quanto
no ambiente Linux disponibilizado pelo GitHub Actions.

A validação da suíte ampliada no GitHub Actions foi
realizada durante a execução automática vinculada
ao Pull Request #1, obtendo 100% de aprovação.

## 4. Organização das evidências

As evidências foram registradas por meio de capturas de
tela durante a execução dos testes, a publicação do
projeto, a configuração da integração contínua e a
revisão técnica do MVP.

Os arquivos foram organizados nas seguintes categorias:

| Pasta | Conteúdo |
|---|---|
| 01_Testes_Funcionais | Testes das funcionalidades do sistema |
| 02_Testes_Validacao | Validação dos campos e regras de negócio |
| 03_Testes_Acessibilidade | Responsividade, navegação por teclado, ampliação e contraste |
| 04_Testes_Desempenho | Medições de carregamento e simulação de rede limitada |
| 05_Testes_Indicadores | Atualização e consistência dos indicadores |
| 06_Testes_Persistencia | Preservação dos dados após reinicialização |
| 07_Testes_Automatizados | Execuções do Pytest, testes de regressão e segurança CSRF |
| 08_Publicacao_GitHub | Publicação do repositório e integração contínua |
| 09_Revisao_Tecnica_Pull_Request | Validação manual após revisão técnica e registros do processo de Pull Request |

As imagens estão armazenadas na pasta Evidencias,
localizada na raiz do projeto, permitindo a consulta
e a verificação dos resultados obtidos.

[Consultar todas as evidências](../Evidencias/)

As evidências também integram a documentação do projeto,
disponibilizada no repositório público do GitHub.

[Repositório IncluiSport](https://github.com/FernandaSoler/IncluiSport)

As evidências relacionadas à revisão técnica, abertura
do Pull Request, publicação dos comentários de
autorrevisão e validação dos 55 testes no GitHub Actions
foram organizadas na pasta:

[Consultar evidências da revisão técnica e Pull Request](../Evidencias/09_Revisao_Tecnica_Pull_Request/)

O processo de revisão também pode ser consultado
diretamente no GitHub:

[Pull Request #1 - Revisão técnica do MVP](https://github.com/FernandaSoler/IncluiSport/pull/1)

## 5. Testes funcionais

Os testes funcionais foram realizados manualmente, simulando situações de uso do sistema para verificar o comportamento das principais funcionalidades desenvolvidas.

### 5.1. Resultados dos testes

| ID | Funcionalidade | Resultado esperado | Situação |
|---|---|---|---|
| TF01 | Cadastro de atleta | Registrar os dados do atleta no banco de dados | Aprovado |
| TF02 | Consulta de atletas | Exibir os atletas cadastrados e suas informações | Aprovado |
| TF03 | Pesquisa por nome | Localizar o atleta pelo nome completo ou parcial | Aprovado |
| TF04 | Pesquisa sem resultados | Informar que nenhum registro foi encontrado | Aprovado |
| TF05 | Edição de atleta | Permitir a alteração dos dados cadastrados | Aprovado |
| TF06 | Confirmação de exclusão | Solicitar confirmação antes de excluir um registro | Aprovado |
| TF07 | Exclusão de atleta | Remover o registro selecionado | Aprovado |
| TF08 | Paginação | Organizar os registros em páginas de 20 atletas | Aprovado |
| TF09 | Navegação entre páginas | Permitir avançar e retornar entre as páginas | Aprovado |

### 5.2. Resultados observados

Durante os testes, foi possível verificar o funcionamento das principais operações de gerenciamento de atletas.

A pesquisa por nome apresentou o registro correspondente ao termo informado. A paginação permitiu organizar a base de 502 atletas fictícios em 26 páginas, facilitando a consulta das informações.

Também foi verificada a recuperação dos dados cadastrados no formulário de edição, incluindo o campo opcional de telefone.

### 5.3. Evidências

As capturas de tela relacionadas aos testes funcionais estão disponíveis na pasta:

[Evidências dos testes funcionais](../Evidencias/01_Testes_Funcionais/)

Essas imagens permitem acompanhar a execução dos testes e verificar os resultados apresentados pelo sistema.

## 6. Testes de validação

Os testes de validação tiveram como objetivo verificar se o sistema impede o cadastro de informações incompletas ou inválidas, contribuindo para a integridade dos dados armazenados.

### 6.1. Resultados dos testes

| ID | Cenário de teste | Resultado esperado | Situação |
|---|---|---|---|
| TV01 | Campos obrigatórios não preenchidos | Impedir o cadastro e apresentar uma mensagem de validação | Aprovado |
| TV02 | Data de nascimento inválida | Impedir o registro de uma data inválida | Aprovado |
| TV03 | Telefone não informado | Permitir o cadastro, pois o campo é opcional | Aprovado |
| TV04 | Dados válidos | Permitir o cadastro do atleta | Aprovado |

### 6.2. Resultados observados

O formulário apresenta a identificação dos campos obrigatórios por meio de asteriscos, orientando o usuário durante o preenchimento.

O campo de telefone foi definido como opcional, permitindo o cadastro de atletas mesmo quando essa informação não está disponível.

As validações contribuem para reduzir erros de preenchimento e manter a consistência das informações armazenadas.

### 6.3. Evidências

As capturas de tela relacionadas aos testes de validação estão disponíveis na pasta:

[Evidências dos testes de validação](../Evidencias/02_Testes_Validacao/)

## 7. Testes de acessibilidade

Os testes de acessibilidade tiveram como objetivo verificar a facilidade de navegação, a legibilidade das informações e a adaptação da interface a diferentes tamanhos de tela.

Considerando a proposta inclusiva do IncluiSport, esses aspectos são importantes para proporcionar uma experiência de uso mais acessível e intuitiva.

### 7.1. Resultados dos testes

| ID | Cenário de teste | Resultado esperado | Situação |
|---|---|---|---|
| TA01 | Tela inicial em dispositivo móvel | Adaptar os elementos ao tamanho da tela | Aprovado |
| TA02 | Formulário de cadastro em dispositivo móvel | Permitir a visualização, o preenchimento e o salvamento dos dados | Aprovado |
| TA03 | Listagem de atletas em dispositivo móvel | Permitir a consulta das informações | Aprovado com rolagem horizontal |
| TA04 | Paginação em dispositivo móvel | Permitir a navegação entre as páginas | Aprovado |
| TA05 | Pesquisa de atletas | Permitir a localização dos registros | Aprovado em desktop e mobile |
| TA06 | Navegação por teclado | Permitir a navegação, a identificação visual do foco e o acionamento dos elementos avaliados sem o uso do mouse | Aprovado |
| TA07 | Ampliação da interface | Manter as informações legíveis e acessíveis | Aprovado nas telas avaliadas a 200% |
| TA08 | Contraste de cores | Facilitar a leitura dos textos e a identificação dos elementos | Aprovado após melhoria |

### 7.2. Resultados observados

Os testes de acessibilidade permitiram avaliar a adaptação da interface do IncluiSport a diferentes tamanhos de tela, a legibilidade das informações e a identificação dos elementos de navegação.

Nos testes em dispositivos móveis, foi possível visualizar a tela inicial, os indicadores, o formulário de cadastro, a listagem de atletas, a pesquisa e a paginação.

Foi realizado um teste complementar de cadastro de atleta no modo mobile, utilizando uma resolução de 390 x 844 pixels. O formulário permitiu o preenchimento e o salvamento dos dados fictícios da atleta Beatriz Costa. Após a confirmação do cadastro, foi realizada uma pesquisa para verificar o registro na listagem, apresentando resultado satisfatório.

A tabela de atletas apresentou rolagem horizontal em telas menores, permitindo a consulta das informações sem comprometer a estrutura geral da página.

A navegação por teclado foi avaliada utilizando as teclas Tab, Shift + Tab e Enter. Durante os testes, foi possível identificar visualmente os elementos em foco, navegar entre os botões da tela inicial e acionar o link de acesso direto ao conteúdo principal. Também foi possível acessar o formulário de cadastro de atletas sem utilizar o mouse. Os resultados foram satisfatórios nos elementos avaliados.

Os testes de ampliação em 200% demonstraram que os textos e os elementos avaliados permaneceram legíveis.

Durante a análise de contraste, foi identificada uma oportunidade de melhoria no contorno de foco dos links do cabeçalho. A correção foi realizada no arquivo style.css, substituindo o contorno azul pelo branco. Após um novo teste, foi possível verificar a melhoria na identificação visual do foco.

Os resultados obtidos foram satisfatórios dentro do escopo avaliado. Entretanto, os testes representam uma avaliação inicial de acessibilidade, não sendo suficientes para certificar a conformidade integral com as diretrizes WCAG 2.1, nível AA.

### 7.3. Evidências

As evidências dos testes de acessibilidade foram organizadas na pasta Evidencias/03_Testes_Acessibilidade, contemplando capturas de tela, testes de responsividade, navegação por teclado, ampliação da interface e análise de contraste.

| ID | Teste realizado | Arquivos de evidência |
|---|---|---|
| TA01 | Tela inicial em dispositivo móvel | 01_Tela_inicial_mobile.png, 02_Cadastro_mobile.png e 03_Indicadores_mobile.png |
| TA02 | Cadastro e validação em dispositivo móvel | 04_Formulario_mobile.png, 19_Cadastro_Preenchido_Mobile.png, 20_Cadastro_Sucesso_Mobile.png, 21_Validacao_Cadastro_Mobile.png, 22_Validacao_Cadastro_Mobile_Detalhe.png e 23_Validacao_Modalidade_Mobile.png |
| TA03 | Listagem em dispositivo móvel | 05_Listagem_mobile.png e 08_Listagem_mobile_detalhe.png |
| TA04 | Paginação em dispositivo móvel | 06_Paginacao_mobile.png |
| TA05 | Pesquisa de atletas | 07_Pesquisa_mobile.png |
| TA06 | Navegação por teclado e acionamento dos elementos | 09_Tela_inicial_foco.png, 10_Tela_inicial_visualizacao.png, 24_Acesso_Conteudo_Principal.png, 25_Acesso_Conteudo_Validado.png, 26_Navegacao_Tab_Cadastro.png, 27_Navegacao_Tab_Consulta.png, 28_Navegacao_Shift_Tab.png e 29_Acionamento_Enter_Cadastro.png |
| TA07 | Ampliação da interface em 200% | Arquivos de evidência 11 a 14 e 15 a 17 (PNG) |
| TA08 | Análise de contraste e melhoria do foco | 15_Analise_Contraste.md e 18_Contraste_Foco_Cabecalho.png |

A análise de contraste também possui documentação específica, contendo os critérios utilizados, os resultados calculados e a evidência da melhoria implementada no cabeçalho.

[Consultar análise de contraste](../Evidencias/03_Testes_Acessibilidade/15_Analise_Contraste.md)

[Consultar todas as evidências de acessibilidade](../Evidencias/03_Testes_Acessibilidade/)

## 8. Testes de desempenho

Os testes de desempenho foram realizados com o objetivo de avaliar o tempo de carregamento das principais páginas do IncluiSport, considerando uma base de dados com 502 atletas fictícios.

Para a realização dos testes, foram utilizadas as ferramentas de desenvolvedor do navegador Microsoft Edge, por meio da aba Rede (Network), com o cache desabilitado.

### 8.1. Configuração do ambiente de rede

Foram considerados dois cenários:

- Rede normal: sem limitação de velocidade.
- Rede limitada: simulação de uma conexão com velocidade reduzida.

O perfil personalizado IncluiSport - Rede limitada foi configurado com os seguintes parâmetros:

| Parâmetro | Configuração |
|---|---|
| Download | 1,6 Mbps |
| Upload | 750 Kbps |
| Latência | 150 ms |
| Perda de pacotes | 0% |
| Total de atletas fictícios | 502 |
| Registros por página | 20 |

### 8.2. Resultados dos testes

Para a comparação dos resultados, foi utilizado o tempo de carregamento da página (Load), apresentado nas ferramentas de desenvolvedor do navegador Microsoft Edge.

| ID | Funcionalidade | Condição de rede | Tempo de carregamento |
|---|---|---|---|
| TD01 | Página inicial | Normal | 22 ms |
| TD02 | Página inicial | Limitada | 394 ms |
| TD03 | Listagem de atletas | Limitada | 404 ms |
| TD04 | Pesquisa por nome | Limitada | 407 ms |
| TD05 | Paginação | Limitada | 416 ms |
| TD06 | Formulário de cadastro | Limitada | 409 ms |
| TD07 | Formulário de edição | Limitada | 411 ms |
| TD08 | Formulário de edição | Normal | 28 ms |

### 8.3. Análise dos resultados

Os resultados demonstraram que o sistema apresentou tempos de carregamento inferiores a meio segundo em todas as medições registradas, mesmo com a simulação de uma conexão de velocidade reduzida.

Em condições normais de rede, os tempos de carregamento registrados foram de 22 ms para a página inicial e 28 ms para o formulário de edição.

Com a limitação de rede, os tempos variaram entre 394 ms e 416 ms, apresentando uma média de aproximadamente 407 ms nas seis medições realizadas.

A paginação contribuiu para limitar a quantidade de registros apresentados em cada página, evitando a exibição simultânea dos 502 atletas fictícios cadastrados.

As solicitações observadas durante os testes retornaram o código HTTP 200, indicando que os recursos solicitados foram carregados com sucesso.

Os resultados foram considerados satisfatórios para o cenário acadêmico avaliado.

É importante destacar que os testes foram realizados em ambiente local, com dados fictícios e limitação de rede simulada. Dessa forma, os resultados não representam uma avaliação de desempenho em ambiente de produção ou com múltiplos usuários simultâneos.

### 8.4. Evidências

As evidências dos testes de desempenho foram organizadas na pasta Evidencias/04_Testes_Desempenho, contemplando as medições de carregamento das páginas e a configuração do ambiente de rede.

| ID | Teste realizado | Arquivos de evidência |
|---|---|---|
| TD01 | Página inicial em rede normal | 10_Inicio_rede_normal.png |
| TD02 | Página inicial em rede limitada | 12_Inicio_rede_limitada.png |
| TD03 | Listagem em rede limitada | 13_Listagem_rede_limitada.png |
| TD04 | Pesquisa em rede limitada | 14_Pesquisa_rede_limitada.png |
| TD05 | Paginação em rede limitada | 15_Paginacao_rede_limitada.png |
| TD06 | Formulário de cadastro em rede limitada | 16_Cadastro_rede_limitada.png |
| TD07 | Formulário de edição em rede limitada | 17_Edicao_rede_limitada.png |
| TD08 | Formulário de edição em rede normal | 09_Edicao_rede_normal.png |
| Configuração | Configuração e seleção do perfil de rede | 11_Selecao_perfil.png, 18_Configuracao_perfil.png e 19_Perfil_salvo.png |

As demais capturas de tela foram mantidas na pasta como registros complementares das medições e inspeções realizadas.

[Consultar evidências dos testes de desempenho](../Evidencias/04_Testes_Desempenho/)

## 9. Testes de indicadores

Os testes de indicadores tiveram como objetivo verificar se as informações apresentadas na página inicial do IncluiSport são atualizadas corretamente de acordo com os registros armazenados no banco de dados.

Foram avaliados os indicadores de total de atletas, atletas ativos e atletas inativos, considerando operações de cadastro, exclusão, inclusão de registros fictícios, inativação e reativação.

### 9.1. Resultados dos testes

| ID | Cenário de teste | Resultado esperado | Situação |
|---|---|---|---|
| TI01 | Cadastro de atleta | Atualizar o total de atletas cadastrados | Aprovado |
| TI02 | Exclusão de atleta | Reduzir o total de atletas cadastrados | Aprovado |
| TI03 | Inclusão de 500 atletas fictícios | Apresentar o total de 502 atletas | Aprovado |
| TI04 | Inativação de atleta | Reduzir o número de ativos e aumentar o número de inativos | Aprovado |
| TI05 | Reativação de atleta | Aumentar o número de ativos e reduzir o número de inativos | Aprovado |
| TI06 | Consistência dos indicadores | A soma dos ativos e inativos deve corresponder ao total de atletas | Aprovado |

### 9.2. Resultados observados

Inicialmente, foram avaliados os indicadores com o banco de dados vazio e após as operações de cadastro, alteração e exclusão de registros.

Posteriormente, foram incluídos 500 atletas fictícios para verificar o comportamento dos indicadores com uma quantidade maior de registros.

Também foi realizada a alteração do status da atleta fictícia Ana Martins, inicialmente cadastrada como ativa, para verificar a atualização dos indicadores durante a inativação e a reativação.

Os seguintes resultados foram registrados:

| Cenário | Total de atletas | Ativos | Inativos |
|---|---:|---:|---:|
| Indicadores iniciais | 0 | 0 | 0 |
| Após cadastro | 2 | 2 | 0 |
| Cenário intermediário de alteração | 3 | 2 | 1 |
| Após exclusão | 2 | 2 | 0 |
| Após inclusão de 500 atletas fictícios | 502 | 402 | 100 |
| Antes da inativação | 502 | 402 | 100 |
| Após a inativação | 502 | 401 | 101 |
| Após a reativação | 502 | 402 | 100 |

Foi possível observar que os indicadores foram atualizados corretamente nos cenários avaliados.

Durante os testes de inativação e reativação, o total de atletas permaneceu inalterado, enquanto os indicadores de ativos e inativos foram atualizados de acordo com a alteração de status.

Em todos os cenários, a soma dos atletas ativos e inativos correspondeu ao total de atletas cadastrados, demonstrando a consistência das informações apresentadas na página inicial.

Essas informações facilitam o acompanhamento dos registros e permitem uma visão geral da situação dos atletas cadastrados.

Todos os testes foram realizados em ambiente local, utilizando dados fictícios, exclusivamente para fins acadêmicos.

### 9.3. Evidências

As evidências dos testes de indicadores foram organizadas na pasta Evidencias/05_Testes_Indicadores, contemplando os diferentes cenários de atualização e conferência dos indicadores.

| ID | Teste realizado | Arquivos de evidência |
|---|---|---|
| TI01 | Cadastro de atletas | [01_Indicadores_iniciais.png](../Evidencias/05_Testes_Indicadores/01_Indicadores_iniciais.png) e [02_Indicadores_cadastro.png](../Evidencias/05_Testes_Indicadores/02_Indicadores_cadastro.png) |
| TI02 | Exclusão de atleta | [03_Indicadores_alteracao.png](../Evidencias/05_Testes_Indicadores/03_Indicadores_alteracao.png) e [04_Indicadores_apos_exclusao.png](../Evidencias/05_Testes_Indicadores/04_Indicadores_apos_exclusao.png) |
| TI03 | Inclusão de 500 atletas fictícios | [05_Indicadores_502.png](../Evidencias/05_Testes_Indicadores/05_Indicadores_502.png) |
| TI04 | Inativação de atleta | [06_Indicadores_antes.png](../Evidencias/05_Testes_Indicadores/06_Indicadores_antes.png) e [07_Indicadores_inativacao.png](../Evidencias/05_Testes_Indicadores/07_Indicadores_inativacao.png) |
| TI05 | Reativação de atleta | [07_Indicadores_inativacao.png](../Evidencias/05_Testes_Indicadores/07_Indicadores_inativacao.png) e [08_Indicadores_reativacao.png](../Evidencias/05_Testes_Indicadores/08_Indicadores_reativacao.png) |
| TI06 | Consistência dos indicadores | Todas as oito evidências anteriores |

[Consultar todas as evidências dos testes de indicadores](../Evidencias/05_Testes_Indicadores/)

## 10. Testes de persistência

Os testes de persistência tiveram como objetivo verificar se os dados cadastrados no IncluiSport permanecem armazenados no banco de dados SQLite após o encerramento e a reinicialização da aplicação.

### 10.1. Procedimento realizado

Para realizar esse teste, foram executadas as seguintes etapas:

1. Conferência dos indicadores apresentados na página inicial.
2. Encerramento da aplicação pelo terminal do VS Code.
3. Reinicialização do sistema por meio do comando `python run.py`.
4. Acesso à página inicial para conferência dos indicadores.
5. Consulta ao cadastro da atleta fictícia Ana Martins.
6. Conferência das informações anteriormente cadastradas.

### 10.2. Resultados dos testes

| ID | Cenário de teste | Resultado esperado | Situação |
|---|---|---|---|
| TP01 | Reinicialização da aplicação | Manter os registros armazenados | Aprovado |
| TP02 | Conferência dos indicadores | Manter os valores anteriores | Aprovado |
| TP03 | Consulta de atleta após reinicialização | Localizar o cadastro existente | Aprovado |
| TP04 | Conferência dos dados cadastrados | Preservar as informações do atleta | Aprovado |

Após a reinicialização da aplicação, foi possível consultar novamente os registros cadastrados e verificar a manutenção das informações.

Os indicadores permaneceram com os seguintes valores:

- Total de atletas: 502;
- Atletas ativos: 402;
- Atletas inativos: 100.

Também foi realizada a consulta ao cadastro da atleta fictícia Ana Martins, confirmando a preservação das informações de nome, data de nascimento, telefone, modalidade esportiva e status.

Os resultados demonstraram que os dados permaneceram armazenados no banco de dados SQLite após a reinicialização da aplicação, atendendo ao objetivo do teste de persistência.

### 10.3. Evidências

As capturas de tela relacionadas aos testes de persistência estão disponíveis na pasta:

[Evidências dos testes de persistência](../Evidencias/06_Testes_Persistencia/)

## 11. Testes automatizados

### 11.1 Objetivo

Os testes automatizados foram desenvolvidos com o objetivo
de verificar o funcionamento das principais funcionalidades
do IncluiSport, garantindo maior confiabilidade e facilitando
a identificação de possíveis falhas durante futuras alterações
no sistema.

Para a implementação dos testes, foi utilizado o framework
Pytest, permitindo a execução individual e conjunta dos
cenários desenvolvidos.

### 11.2 Ambiente de testes

- Sistema operacional: Windows
- Linguagem: Python 3.12.11
- Framework da aplicação: Flask
- Framework de testes: Pytest 8.4.2
- Banco de dados: SQLite
- Data de execução: 06/12/2026

Os testes foram realizados em um ambiente isolado, utilizando
bancos de dados temporários em memória e em arquivo, sem
utilizar o banco de dados original da aplicação.

Todos os dados utilizados nos testes são fictícios.

### 11.3 Resultados dos testes automatizados

| Categoria | Executados | Aprovados | Reprovados |
|---|---:|---:|---:|
| Rotas | 4 | 4 | 0 |
| Gestão de atletas | 8 | 8 | 0 |
| Validação de dados | 11 | 11 | 0 |
| Paginação | 6 | 6 | 0 |
| Indicadores | 7 | 7 | 0 |
| Persistência | 4 | 4 | 0 |
| **Total** | **40** | **40** | **0** |

### 11.4 Execução dos testes

Para executar todos os testes com a apresentação detalhada
dos resultados, foi utilizado o comando:

    python -m pytest tests/ -v

Resultado obtido:

- Total de testes: 40
- Testes aprovados: 40
- Testes reprovados: 0
- Taxa de aprovação: 100%
- Tempo de execução: 0,64 segundo

Também foi realizada uma execução resumida:

    python -m pytest tests/ -q

Nesta segunda execução, os 40 testes foram novamente
aprovados, com tempo de execução de 0,60 segundo.

### 11.5 Preservação do banco de dados original

Após a execução dos testes automatizados, a aplicação foi
iniciada novamente para verificar se os indicadores do banco
de dados original permaneciam inalterados.

| Indicador | Antes dos testes | Após os testes |
|---|---:|---:|
| Total de atletas | 503 | 503 |
| Atletas ativos | 403 | 403 |
| Atletas inativos | 100 | 100 |

Os resultados demonstraram que as quantidades de registros
permaneceram inalteradas, conforme esperado pela configuração
de isolamento do ambiente de testes.

### 11.6 Evidências

As evidências dos testes automatizados estão disponíveis
nos seguintes arquivos:

- [Testes das rotas](../Evidencias/07_Testes_Automatizados/01_Pytest_Rotas.png)
- [Testes de gestão de atletas](../Evidencias/07_Testes_Automatizados/02_Pytest_Atletas.png)
- [Testes de validação](../Evidencias/07_Testes_Automatizados/03_Pytest_Validacoes.png)
- [Testes de paginação](../Evidencias/07_Testes_Automatizados/04_Pytest_Paginacao.png)
- [Testes de indicadores](../Evidencias/07_Testes_Automatizados/05_Pytest_Indicadores.png)
- [Testes de persistência](../Evidencias/07_Testes_Automatizados/06_Pytest_Persistencia.png)
- [Execução completa](../Evidencias/07_Testes_Automatizados/07_Pytest_Execucao_Completa.png)
- [Execução resumida](../Evidencias/07_Testes_Automatizados/08_Pytest_Execucao_Resumida.png)
- [Preservação do banco original](../Evidencias/07_Testes_Automatizados/11_Banco_Original_Preservado.png)

### 11.7 Considerações sobre os resultados

A execução dos testes automatizados apresentou resultados
satisfatórios, com aprovação de todos os 40 cenários
desenvolvidos.

Os resultados contribuem para a confiabilidade do MVP e
demonstram o funcionamento adequado das funcionalidades
avaliadas.

A aprovação dos testes não representa uma garantia de
ausência de falhas ou cobertura integral do código, sendo
recomendada a ampliação dos cenários de testes conforme
a evolução do sistema.

### 11.8. Revalidação após melhorias de segurança

Antes da publicação do projeto, foram realizadas
melhorias nas configurações da aplicação Flask.

As alterações realizadas foram:

- Desabilitação do modo debug por padrão.
- Restrição do servidor ao endereço local.
- Remoção da chave de segurança fixa do código.
- Geração automática de uma chave aleatória quando
  não houver uma variável de ambiente configurada.

Após as alterações, os 40 testes automatizados foram
executados novamente.

| Indicador | Resultado |
|---|---:|
| Testes executados | 40 |
| Testes aprovados | 40 |
| Falhas | 0 |
| Taxa de aprovação | 100% |
| Tempo de execução | 1,65 segundo |

Também foi realizada uma nova inicialização da aplicação,
confirmando seu funcionamento com o modo debug desabilitado.

Os indicadores do banco de dados original permaneceram
inalterados, conforme conferência visual.

| Indicador | Antes | Depois |
|---|---:|---:|
| Total de atletas | 503 | 503 |
| Atletas ativos | 403 | 403 |
| Atletas inativos | 100 | 100 |

Os resultados demonstraram que as alterações não
comprometeram as funcionalidades avaliadas.

Essas melhorias não substituem uma avaliação completa
de segurança para implantação em ambiente de produção.

#### Evidências

- [Testes após melhorias de segurança](../Evidencias/07_Testes_Automatizados/09_Pytest_Apos_Melhorias_Seguranca.png)
- [Flask com modo debug desabilitado](../Evidencias/07_Testes_Automatizados/10_Flask_Debug_Desabilitado.png)

### 11.9. Ampliação dos testes automatizados

Após a publicação inicial do projeto no GitHub,
foram identificadas oportunidades de ampliar os
cenários de testes relacionados às operações de
edição e exclusão de atletas.

Foram implementados seis novos testes automatizados,
com o objetivo de verificar o comportamento do sistema
em situações inválidas e contribuir para a integridade
dos dados armazenados.

Os novos testes foram adicionados ao arquivo
`tests/test_atletas.py`, preservando os testes
anteriormente desenvolvidos.

| ID | Cenário de teste | Resultado esperado | Situação |
|---|---|---|---|
| TAT41 | Edição de atleta inexistente | Retornar o código HTTP 404 | Aprovado |
| TAT42 | Edição com nome vazio | Rejeitar a alteração e preservar o nome original | Aprovado |
| TAT43 | Edição com data de nascimento futura | Rejeitar a alteração e preservar a data original | Aprovado |
| TAT44 | Exclusão de atleta inexistente | Não informar sucesso indevidamente e preservar os demais registros | Aprovado |
| TAT45 | Tentativa de exclusão pelo método GET | Retornar o código HTTP 405 e preservar o registro | Aprovado |
| TAT46 | Edição com status inválido | Rejeitar a alteração e preservar o status original | Aprovado |

Nos testes de edição com informações inválidas,
a aplicação retornou o formulário com código HTTP 200,
conforme o comportamento implementado nas rotas.

Além da conferência do código de resposta HTTP,
foram realizadas consultas ao banco de dados de testes
para verificar a preservação das informações originais.

Os resultados demonstraram que as operações inválidas
avaliadas não comprometeram os registros existentes.

### 11.10. Resultados após a ampliação dos testes

Inicialmente, foram executados apenas os testes
relacionados à gestão de atletas, utilizando o comando:

    python -m pytest tests/test_atletas.py -v

Resultado obtido:

- Testes executados: 14
- Testes aprovados: 14
- Testes reprovados: 0
- Taxa de aprovação: 100%
- Tempo de execução: 0,34 segundo

Após a aprovação dos novos cenários, foi realizada
uma nova execução completa dos testes do IncluiSport:

    python -m pytest tests/ -v

Os resultados foram organizados na tabela abaixo:

| Categoria | Executados | Aprovados | Reprovados |
|---|---:|---:|---:|
| Rotas | 4 | 4 | 0 |
| Gestão de atletas | 14 | 14 | 0 |
| Validação de dados | 11 | 11 | 0 |
| Paginação | 6 | 6 | 0 |
| Indicadores | 7 | 7 | 0 |
| Persistência | 4 | 4 | 0 |
| **Total** | **46** | **46** | **0** |

#### Resultado geral

| Indicador | Resultado |
|---|---:|
| Quantidade inicial de testes | 40 |
| Novos testes implementados | 6 |
| Quantidade atual de testes | 46 |
| Testes aprovados | 46 |
| Testes reprovados | 0 |
| Taxa de aprovação | 100% |
| Aumento na quantidade de testes | 15% |
| Tempo de execução completa | 0,72 segundo |

A ampliação dos testes permitiu avaliar novos cenários
de erro sem comprometer o funcionamento das
funcionalidades anteriormente testadas.

Os 40 testes iniciais permaneceram aprovados,
assim como os seis novos testes implementados.

#### Evidências

- [Execução dos 14 testes de atletas](../Evidencias/07_Testes_Automatizados/12_Pytest_Atletas_Ampliado.png)
- [Execução completa dos 46 testes](../Evidencias/07_Testes_Automatizados/13_Pytest_Execucao_Completa_46.png)

### 11.11. Implementação da integração contínua

Com o objetivo de aprimorar o processo de desenvolvimento,
versionamento e validação do IncluiSport, foi configurada
a integração contínua (Continuous Integration - CI)
por meio do GitHub Actions.

A integração contínua permite executar automaticamente
os testes do projeto após alterações no código-fonte,
facilitando a identificação de possíveis falhas.

A configuração foi realizada no arquivo:

    .github/workflows/tests.yml

O fluxo de trabalho foi configurado para executar
nas seguintes situações:

- Envio de alterações para a branch main (push).
- Solicitações de integração direcionadas à branch main
  (pull request).
- Execução manual pelo GitHub Actions.

#### Etapas do fluxo de trabalho

| Etapa | Descrição |
|---|---|
| 1 | Obter o código-fonte do repositório |
| 2 | Configurar o ambiente Python 3.12 |
| 3 | Instalar as dependências do projeto |
| 4 | Verificar a consistência das dependências |
| 5 | Executar os testes automatizados com Pytest |
| 6 | Disponibilizar os resultados da execução |

O ambiente utilizado pelo GitHub Actions foi configurado
com sistema operacional Linux, permitindo validar
os testes em um ambiente diferente daquele utilizado
durante o desenvolvimento local.

Na primeira execução da integração contínua,
os 40 testes existentes foram aprovados.

Após a implementação dos seis novos testes,
uma nova execução automática foi realizada,
resultando na aprovação dos 46 cenários.

#### Resultados da integração contínua

| Indicador | Primeira execução | Execução ampliada |
|---|---:|---:|
| Testes executados | 40 | 46 |
| Testes aprovados | 40 | 46 |
| Testes reprovados | 0 | 0 |
| Taxa de aprovação | 100% | 100% |
| Tempo de execução do Pytest | 0,61 s | 0,77 s |

A configuração da integração contínua contribui
para a manutenção do projeto, permitindo verificar
automaticamente os cenários implementados sempre
que novas alterações forem publicadas.

Também foi incluído no README um indicador visual
(badge) que apresenta a situação da execução
do fluxo de testes automatizados.

#### Versionamento das melhorias

| SHA | Descrição |
|---|---|
| 7f7ac9b | Configuração da execução automatizada dos testes com Pytest |
| 0a424cc | Inclusão dos badges de tecnologias e integração contínua no README |
| f0245b1 | Inclusão dos testes de validação das rotas de edição e exclusão |

[Consultar histórico de commits](https://github.com/FernandaSoler/IncluiSport/commits/main/)

[Consultar GitHub Actions](https://github.com/FernandaSoler/IncluiSport/actions)

[Consultar configuração do fluxo de trabalho](../.github/workflows/tests.yml)

### 11.12. Comparação dos resultados entre ambientes

Após a ampliação dos testes, foi possível comparar
os resultados obtidos no ambiente local Windows
e no ambiente Linux disponibilizado pelo GitHub Actions.

| Indicador | Windows - Local | Linux - GitHub Actions |
|---|---|---|
| Python | 3.12.11 | 3.12.16 |
| Pytest | 8.4.2 | 8.4.2 |
| Testes executados | 46 | 46 |
| Testes aprovados | 46 | 46 |
| Testes reprovados | 0 | 0 |
| Taxa de aprovação | 100% | 100% |
| Tempo de execução | 0,72 s | 0,77 s |

Os resultados demonstraram que todos os cenários
automatizados foram aprovados nos dois ambientes
avaliados.

A diferença de 0,05 segundo entre os tempos registrados
não comprometeu os resultados dos testes.

Como as execuções ocorreram em ambientes distintos,
com diferentes recursos computacionais, os tempos
apresentados não devem ser interpretados como uma
comparação definitiva de desempenho entre sistemas
operacionais.

A validação em dois ambientes contribuiu para verificar
a compatibilidade dos cenários automatizados e aumentar
a confiabilidade das funcionalidades avaliadas.

Os resultados não representam cobertura integral
do código-fonte, certificação de segurança ou
conformidade completa com requisitos de acessibilidade.

### 11.13. Evidências da publicação e integração contínua

As evidências relacionadas à publicação do IncluiSport
e à configuração da integração contínua foram organizadas
na pasta `Evidencias/08_Publicacao_GitHub/`.

| ID | Evidência | Arquivo |
|---|---|---|
| TG01 | Publicação do repositório | 01_Evidencia_Repositorio_GitHub.png |
| TG02 | Execução do GitHub Actions | 02_GitHub_Actions_Execucao.png |
| TG03 | Aprovação dos 40 testes iniciais no GitHub Actions | 03_GitHub_Actions_Testes_Aprovados.png |
| TG04 | Inclusão dos badges no README | 04_README_Badges.png |
| TG05 | Aprovação dos 46 testes no GitHub Actions | 05_GitHub_Actions_46_Testes_Aprovados.png |

[Consultar evidências da publicação no GitHub](../Evidencias/08_Publicacao_GitHub/)

O código-fonte, a documentação, os testes automatizados
e as evidências do projeto estão disponibilizados
no repositório público:

https://github.com/FernandaSoler/IncluiSport

A publicação do código-fonte no GitHub possui finalidade
acadêmica e não representa a implantação da aplicação
em ambiente de produção ou sua utilização oficial
pela Associação Paraolímpica de Campinas.

### 11.14. Revisão técnica do MVP e implementação da proteção CSRF

Durante a revisão técnica do IncluiSport, foram
analisados aspectos relacionados à arquitetura,
organização do código, refatoração, legibilidade
e segurança da aplicação.

Foi identificada a oportunidade de implementar
uma proteção adicional nas operações de cadastro,
edição e exclusão de atletas.

Para isso, foi utilizada a biblioteca Flask-WTF,
responsável pela proteção contra Cross-Site
Request Forgery (CSRF).

As alterações realizadas foram:

- Inclusão da biblioteca Flask-WTF nas dependências.
- Configuração centralizada da proteção CSRF.
- Inclusão de tokens nos formulários POST.
- Configuração da validade dos tokens para 3.600 segundos.
- Criação de uma função auxiliar reutilizável para
  obtenção dos tokens durante os testes.
- Adaptação dos testes automatizados existentes.
- Criação de nove testes específicos de segurança.

As alterações foram desenvolvidas na branch
`revisao-tecnica-mvp`, preservando a versão
principal do projeto.

### 11.15. Testes de regressão após implementação CSRF

Após a implementação da proteção CSRF, foram
executados novamente os testes existentes para
verificar se as funcionalidades anteriormente
desenvolvidas continuavam funcionando corretamente.

Inicialmente, foram executados os testes de
gestão de atletas:

    python -m pytest tests/test_atletas.py -v

Resultado obtido:

- Testes executados: 14.
- Testes aprovados: 14.
- Testes reprovados: 0.
- Taxa de aprovação: 100%.
- Tempo de execução: 0,87 segundo.

Posteriormente, foi realizada a execução
completa dos testes:

    python -m pytest tests/ -v

| Indicador | Resultado |
|---|---:|
| Testes executados | 46 |
| Testes aprovados | 46 |
| Testes reprovados | 0 |
| Taxa de aprovação | 100% |
| Tempo de execução | 0,87 segundo |

A proteção CSRF permaneceu habilitada durante
os testes de integração.

Os resultados demonstraram que as funcionalidades
avaliadas continuaram funcionando após a
implementação da nova camada de segurança.

### 11.16. Testes específicos de segurança CSRF

Foram desenvolvidos nove testes automatizados
no arquivo `tests/test_seguranca.py`.

O objetivo foi verificar o comportamento da
aplicação diante de solicitações com tokens
ausentes, inválidos e válidos.

| ID | Cenário de teste | Resultado esperado | Situação |
|---|---|---|---|
| TS01 | Cadastro sem token CSRF | HTTP 400 e nenhum cadastro realizado | Aprovado |
| TS02 | Cadastro com token inválido | HTTP 400 e nenhum cadastro realizado | Aprovado |
| TS03 | Cadastro com token válido | Permitir o cadastro | Aprovado |
| TS04 | Edição sem token CSRF | HTTP 400 e preservação da modalidade original | Aprovado |
| TS05 | Edição com token inválido | HTTP 400 e preservação da modalidade original | Aprovado |
| TS06 | Edição com token válido | Permitir a alteração | Aprovado |
| TS07 | Exclusão sem token CSRF | HTTP 400 e preservação do registro | Aprovado |
| TS08 | Exclusão com token inválido | HTTP 400 e preservação do registro | Aprovado |
| TS09 | Exclusão com token válido | Permitir a exclusão | Aprovado |

Além da conferência dos códigos de resposta HTTP,
foram realizadas consultas ao banco de dados
temporário para verificar os efeitos das
solicitações sobre os registros.

#### Execução dos testes de segurança

    python -m pytest tests/test_seguranca.py -v

| Indicador | Resultado |
|---|---:|
| Testes executados | 9 |
| Testes aprovados | 9 |
| Testes reprovados | 0 |
| Taxa de aprovação | 100% |
| Tempo de execução | 0,23 segundo |

Os resultados demonstraram que as solicitações
sem token ou com token inválido foram rejeitadas,
enquanto as solicitações com tokens válidos
permitiram as operações correspondentes.

### 11.17. Resultado consolidado dos testes automatizados

Após a implementação dos nove testes de segurança,
foi realizada uma nova execução completa da
suíte de testes do IncluiSport.

    python -m pytest tests/ -v

| Categoria | Executados | Aprovados | Reprovados |
|---|---:|---:|---:|
| Rotas | 4 | 4 | 0 |
| Gestão de atletas | 14 | 14 | 0 |
| Validação de dados | 11 | 11 | 0 |
| Paginação | 6 | 6 | 0 |
| Indicadores | 7 | 7 | 0 |
| Persistência | 4 | 4 | 0 |
| Segurança CSRF | 9 | 9 | 0 |
| **Total** | **55** | **55** | **0** |

#### Ambiente de execução

- Sistema operacional: Windows.
- Python: 3.12.11.
- Pytest: 8.4.2.
- Flask-WTF: 1.3.0.
- WTForms: 3.3.2.
- Banco de dados: SQLite.
- Ambiente virtual: .venv.
- Data de execução: 06/12/2026.

#### Resultado geral

| Indicador | Resultado |
|---|---:|
| Quantidade inicial de testes | 40 |
| Quantidade antes da revisão técnica | 46 |
| Novos testes de segurança | 9 |
| Quantidade atual de testes | 55 |
| Testes aprovados | 55 |
| Testes reprovados | 0 |
| Taxa de aprovação | 100% |
| Tempo de execução completa | 0,92 segundo |
| Aumento em relação aos 46 testes | 19,57% |
| Aumento em relação aos 40 testes iniciais | 37,5% |

Os percentuais apresentados representam o
crescimento da quantidade de testes automatizados,
não a cobertura percentual do código-fonte.

### 11.18. Evolução dos testes automatizados

| Etapa | Ambiente | Testes aprovados | Tempo |
|---|---|---:|---:|
| Execução inicial | Windows | 40/40 | 0,64 s |
| Execução resumida inicial | Windows | 40/40 | 0,60 s |
| Melhorias iniciais de segurança | Windows | 40/40 | 1,65 s |
| Primeira integração contínua | Linux | 40/40 | 0,61 s |
| Ampliação dos testes | Windows | 46/46 | 0,72 s |
| Ampliação dos testes na CI | Linux | 46/46 | 0,77 s |
| Regressão após implementação CSRF | Windows | 46/46 | 0,87 s |
| Testes específicos de segurança | Windows | 9/9 | 0,23 s |
| Execução completa após revisão técnica | Windows | 55/55 | 0,92 s |
| Revalidação da suíte completa | Windows | 55/55 | 0,97 s |
| Validação do Pull Request #1 | Linux | 55/55 | 1,01 s |

Os tempos apresentados correspondem às execuções
registradas em cada etapa do desenvolvimento.

Como as condições de execução podem variar,
esses resultados não representam uma comparação
definitiva de desempenho entre os ambientes.

### 11.19. Validação manual após revisão técnica

Além dos testes automatizados, foi realizada
uma validação manual da aplicação pelo navegador.

O objetivo foi verificar se a implementação
da proteção CSRF não comprometeu a utilização
das funcionalidades existentes.

| ID | Cenário avaliado | Situação |
|---|---|---|
| TR01 | Acesso à página inicial | Aprovado |
| TR02 | Conferência dos indicadores | Aprovado |
| TR03 | Listagem de atletas | Aprovado |
| TR04 | Cadastro de atleta fictício | Aprovado |
| TR05 | Pesquisa do atleta cadastrado | Aprovado |
| TR06 | Edição da modalidade esportiva | Aprovado |
| TR07 | Alteração do status | Aprovado |
| TR08 | Exclusão do atleta utilizado no teste | Aprovado |
| TR09 | Conferência dos indicadores após exclusão | Aprovado |

Para essa validação, foi utilizado um registro
fictício denominado Teste Revisao CSRF.

Após a conclusão dos testes, o registro utilizado
foi excluído e os indicadores retornaram aos
valores anteriores ao cadastro.

| Indicador | Antes da validação | Após a validação |
|---|---:|---:|
| Total de atletas | 503 | 503 |
| Atletas ativos | 403 | 403 |
| Atletas inativos | 100 | 100 |

A validação manual apresentou resultados
satisfatórios nos cenários avaliados.

### 11.20. Evidências da revisão técnica

As evidências dos testes realizados durante
a revisão técnica estão disponíveis nos
seguintes arquivos:

- [Testes de atletas após CSRF](../Evidencias/07_Testes_Automatizados/14_Pytest_Atletas_Apos_CSRF.png)
- [Regressão dos 46 testes](../Evidencias/07_Testes_Automatizados/15_Pytest_Regressao_46_Testes_CSRF.png)
- [Testes específicos de segurança](../Evidencias/07_Testes_Automatizados/16_Pytest_Seguranca_CSRF.png)
- [Execução completa dos 55 testes](../Evidencias/07_Testes_Automatizados/17_Pytest_Execucao_Completa_55.png)

#### Evidências do processo de Pull Request

| ID | Evidência | Arquivo |
|---|---|---|
| RT01 | Validação manual após implementação CSRF | [01_Validacao_Manual_Apos_CSRF.png](../Evidencias/09_Revisao_Tecnica_Pull_Request/01_Validacao_Manual_Apos_CSRF.png) |
| RT02 | Abertura do Pull Request #1 | [02_Abertura_Pull_Request.png](../Evidencias/09_Revisao_Tecnica_Pull_Request/02_Abertura_Pull_Request.png) |
| RT03 | Publicação da autorrevisão técnica | [03_Autorrevisao_Codigo.png](../Evidencias/09_Revisao_Tecnica_Pull_Request/03_Autorrevisao_Codigo.png) |
| RT04 | Execução automática do GitHub Actions | [04_GitHub_Actions_Pull_Request.png](../Evidencias/09_Revisao_Tecnica_Pull_Request/04_GitHub_Actions_Pull_Request.png) |
| RT05 | Aprovação dos 55 testes no GitHub Actions | [05_Pytest_55_Testes_GitHub.png](../Evidencias/09_Revisao_Tecnica_Pull_Request/05_Pytest_55_Testes_GitHub.png) |

As evidências permitem acompanhar o processo de
implementação das melhorias, validação local,
revisão do código e execução automatizada dos
testes no GitHub Actions.

[Consultar todas as evidências da revisão técnica](../Evidencias/09_Revisao_Tecnica_Pull_Request/)

A análise detalhada da arquitetura, refatoração,
legibilidade e segurança está disponível no
documento:

[Relatório de revisão técnica](revisao_tecnica.md)

### 11.21. Validação por meio de Pull Request

As melhorias relacionadas à revisão técnica
foram desenvolvidas em uma branch específica,
preservando a versão principal do projeto
durante o processo de implementação e validação.

#### Identificação do Pull Request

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
| Validação no GitHub Actions | Concluída com sucesso |
| Integração à branch main | Pendente |

[Consultar Pull Request #1](https://github.com/FernandaSoler/IncluiSport/pull/1)

#### 11.21.1. Autorrevisão técnica do código

Durante o processo de Pull Request, foi realizada
uma autorrevisão das alterações implementadas,
considerando aspectos de arquitetura, organização,
refatoração, legibilidade, manutenção e segurança.

Foram registrados oito comentários diretamente
nos arquivos modificados, além de um comentário
geral consolidando os resultados da revisão.

| Arquivo revisado | Aspecto analisado |
|---|---|
| app/templates/atletas.html | Segurança na operação de exclusão |
| app/templates/cadastro.html | Segurança nas operações de cadastro e edição |
| app/__init__.py | Arquitetura e configuração centralizada |
| requirements.txt | Gerenciamento de dependências |
| tests/conftest.py | Refatoração e reutilização de código |
| tests/test_atletas.py | Testes de regressão |
| tests/test_seguranca.py | Validação dos novos testes de segurança |
| docs/revisao_tecnica.md | Documentação, evidências e melhorias futuras |

A revisão permitiu registrar as justificativas
das alterações realizadas e identificar
oportunidades de evolução do sistema.

Por se tratar de um projeto acadêmico individual,
a revisão foi realizada pela própria autora,
sem avaliação independente de outro desenvolvedor.

#### 11.21.2. Execução automática no GitHub Actions

A abertura do Pull Request #1 acionou
automaticamente o workflow de testes configurado
no GitHub Actions.

A execução foi realizada em ambiente Linux,
utilizando Python 3.12 e o framework Pytest.

| Indicador | Resultado |
|---|---|
| Execução do workflow | #5 |
| Gatilho | pull_request |
| Status | Success |
| Job | testes |
| Testes executados | 55 |
| Testes aprovados | 55 |
| Testes reprovados | 0 |
| Taxa de aprovação | 100% |
| Tempo de execução do Pytest | 1,01 segundo |
| Tempo de execução do job | 13 segundos |
| Tempo total do workflow | 16 segundos |

Os resultados confirmaram a aprovação de todos
os testes automatizados, incluindo os nove
cenários específicos de segurança CSRF.

#### 11.21.3. Comparação dos resultados após revisão técnica

| Indicador | Windows - Local | Linux - GitHub Actions |
|---|---|---|
| Python | 3.12.11 | 3.12 |
| Testes executados | 55 | 55 |
| Testes aprovados | 55 | 55 |
| Testes reprovados | 0 | 0 |
| Taxa de aprovação | 100% | 100% |
| Tempo de execução do Pytest | 0,92 s | 1,01 s |

Também foi realizada uma execução complementar
no ambiente local, com aprovação dos 55 testes
em 0,97 segundo.

A aprovação dos cenários nos dois ambientes
contribuiu para verificar a compatibilidade
dos testes automatizados e a manutenção das
funcionalidades avaliadas.

Os tempos apresentados não representam uma
comparação definitiva de desempenho entre
os sistemas operacionais, considerando as
diferenças entre os ambientes de execução.

#### 11.21.4. Oportunidade de melhoria na integração contínua

Durante a execução do GitHub Actions, foi
apresentado um aviso relacionado à descontinuação
do Node.js 20 utilizado pelas ações do workflow.

O aviso não comprometeu a execução dos testes,
que foi concluída com sucesso.

Como oportunidade de manutenção futura, foi
identificada a necessidade de acompanhar
as atualizações das ações utilizadas no
workflow de integração contínua.

#### 11.21.5. Resultado da validação do Pull Request

A revisão técnica foi concluída com a publicação
dos oito comentários de autorrevisão e a
aprovação dos 55 testes automatizados nos
ambientes Windows e Linux.

Os resultados demonstraram que as melhorias
implementadas não comprometeram as funcionalidades
avaliadas pelos testes de regressão.

As evidências foram organizadas na documentação
do projeto, permitindo acompanhar as etapas
de implementação, revisão e validação.

A integração das alterações à branch principal
permanece pendente até a conclusão da conferência
final da documentação.

#### Links e evidências

- [Pull Request #1](https://github.com/FernandaSoler/IncluiSport/pull/1)
- [GitHub Actions](https://github.com/FernandaSoler/IncluiSport/actions)
- [Configuração do workflow](../.github/workflows/tests.yml)
- [Autorrevisão técnica publicada](../Evidencias/09_Revisao_Tecnica_Pull_Request/03_Autorrevisao_Codigo.png)
- [Execução do GitHub Actions](../Evidencias/09_Revisao_Tecnica_Pull_Request/04_GitHub_Actions_Pull_Request.png)
- [Resultado dos 55 testes](../Evidencias/09_Revisao_Tecnica_Pull_Request/05_Pytest_55_Testes_GitHub.png)

### 11.22. Considerações sobre a segurança

A implementação da proteção CSRF contribuiu
para melhorar a segurança das operações que
realizam alterações nos registros dos atletas.

Entretanto, os resultados obtidos não representam
uma auditoria completa de segurança.

A implementação de autenticação, controle de
acesso, testes de expiração de tokens e outras
avaliações específicas permanece como oportunidade
de melhoria futura.

O sistema continua sendo um MVP acadêmico,
executado em ambiente local e utilizando
exclusivamente dados fictícios.

## 12. Conclusão

O desenvolvimento do IncluiSport me permitiu colocar
em prática os conhecimentos adquiridos ao longo
do curso, envolvendo levantamento de requisitos,
prototipação, desenvolvimento de sistemas, banco
de dados, acessibilidade, segurança, testes de
software, versionamento e integração contínua.

Durante o desenvolvimento, realizei testes manuais
e automatizados para avaliar as funcionalidades
do sistema, a validação dos dados, a acessibilidade,
o desempenho, a paginação, os indicadores e a
persistência das informações.

Na etapa inicial de automação, desenvolvi 40 testes
utilizando o framework Pytest, todos aprovados
nas execuções realizadas.

Posteriormente, acrescentei seis novos testes
voltados à validação das operações de edição e
exclusão de atletas em situações inválidas,
totalizando 46 testes automatizados.

A publicação do projeto no GitHub possibilitou
organizar o código-fonte, registrar o histórico
de desenvolvimento e disponibilizar a documentação
e as evidências produzidas ao longo do trabalho.

Também configurei a integração contínua por meio
do GitHub Actions, permitindo automatizar a
execução dos testes após alterações no repositório.

Durante a revisão técnica do MVP, analisei a
arquitetura, a organização, a legibilidade e
a segurança do código, identificando a
oportunidade de implementar a proteção CSRF
nas operações de cadastro, edição e exclusão.

Desenvolvi essa melhoria em uma branch específica,
preservando a versão principal do projeto e
utilizando o Pull Request como parte do processo
de revisão e validação das alterações.

Após a implementação da proteção CSRF, executei
novamente os 46 testes existentes e desenvolvi
nove novos testes específicos de segurança.

A suíte passou a contar com 55 testes automatizados,
todos aprovados no ambiente local Windows,
com taxa de aprovação de 100% e tempo de
execução de 0,92 segundo.

Em relação à implementação inicial, a quantidade
de testes aumentou 37,5%, permitindo avaliar
novos cenários funcionais e de segurança.

Também realizei uma validação manual pelo
navegador, confirmando o funcionamento das
operações avaliadas e o retorno dos indicadores
aos valores anteriores após a exclusão do
registro fictício utilizado no teste.

Para registrar as melhorias realizadas, abri
o Pull Request #1 no GitHub e realizei uma
autorrevisão técnica, publicando oito comentários
diretamente nos arquivos modificados.

Essa etapa me permitiu analisar de forma mais
crítica as decisões tomadas durante o desenvolvimento,
identificar oportunidades de melhoria e registrar
as justificativas das alterações implementadas.

A abertura do Pull Request também acionou
automaticamente a execução dos testes no
GitHub Actions.

Os 55 testes foram aprovados no ambiente Linux,
com taxa de aprovação de 100%, nenhuma falha
e tempo de execução do Pytest de 1,01 segundo.

O workflow foi concluído com sucesso em
16 segundos, demonstrando o funcionamento
da integração contínua nos cenários avaliados.

Durante essa execução, também identifiquei
um aviso relacionado à descontinuação do
Node.js 20 utilizado pelas ações do workflow,
que registrei como oportunidade de manutenção
futura do projeto.

Considero que os resultados obtidos foram
satisfatórios dentro do escopo proposto para
o MVP, contribuindo para a confiabilidade
das funcionalidades avaliadas e para a
identificação de oportunidades de melhoria.

O projeto foi desenvolvido com base em pesquisa
documental, utilizando dados fictícios, sem
a participação direta ou validação com os
usuários da Associação Paraolímpica de Campinas.

Como melhorias futuras, destaco:

- Controle de frequência e participação dos atletas.
- Geração de relatórios personalizados.
- Exportação de dados.
- Ampliação dos indicadores.
- Implementação de autenticação e controle de acesso.
- Ampliação dos testes específicos de segurança.
- Testes de expiração dos tokens CSRF.
- Aprimoramento dos recursos de acessibilidade.
- Ampliação da cobertura dos testes automatizados.
- Testes de usabilidade com usuários reais.
- Atualização das ações utilizadas na integração contínua.
- Adequação para implantação em produção.

A aprovação dos testes realizados não representa
uma garantia de ausência de falhas, sendo
necessárias novas avaliações antes de uma
eventual implantação em ambiente de produção.

Além dos conhecimentos técnicos adquiridos,
esse projeto me possibilitou compreender melhor
a importância da organização, da documentação,
da revisão de código, do versionamento e da
validação contínua durante o desenvolvimento
de software.

A realização da autorrevisão e a utilização
do Pull Request também contribuíram para
aproximar o projeto acadêmico de práticas
utilizadas no desenvolvimento profissional
de software.

Percebi que desenvolver um sistema vai além de
implementar funcionalidades. Também é necessário
avaliar sua qualidade, identificar possíveis
falhas, documentar decisões e buscar melhorias
que contribuam para sua manutenção, segurança
e utilização.

O IncluiSport representa uma oportunidade de
aplicar a tecnologia como ferramenta de
organização, inclusão e incentivo à prática
esportiva, demonstrando como os conhecimentos
adquiridos ao longo do curso podem ser utilizados
na construção de soluções voltadas às
necessidades da sociedade.
