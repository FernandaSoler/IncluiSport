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

## 3. Ambiente de testes

Os testes foram realizados em ambiente local, utilizando as seguintes ferramentas e tecnologias:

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

## 4. Organização das evidências

As evidências foram registradas por meio de capturas de
tela durante a execução dos testes e organizadas nas
seguintes categorias:

- Testes funcionais;
- Testes de validação;
- Testes de acessibilidade;
- Testes de desempenho;
- Testes de indicadores;
- Testes de persistência;
- Testes automatizados.

As imagens estão armazenadas na pasta Evidencias,
localizada na raiz do projeto, permitindo a consulta
e a verificação dos resultados obtidos.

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

## 12. Conclusão

O desenvolvimento do IncluiSport permitiu colocar em prática
os conhecimentos adquiridos ao longo do curso, envolvendo
levantamento de requisitos, prototipação, desenvolvimento
de sistemas, banco de dados, acessibilidade e testes de
software.

Durante o desenvolvimento, foram realizados testes manuais
e automatizados para avaliar as funcionalidades do sistema,
a validação dos dados, a acessibilidade, o desempenho,
a paginação, os indicadores e a persistência das informações.

Na etapa de automação, foram desenvolvidos 40 testes com
o framework Pytest, todos aprovados nas execuções realizadas.

Também foi verificado que os indicadores do banco de dados
original permaneceram inalterados após a execução dos
testes automatizados.

Os resultados obtidos foram satisfatórios considerando
o escopo proposto para o MVP, demonstrando o funcionamento
das funcionalidades implementadas em ambiente local.

O projeto foi desenvolvido com base em pesquisa documental,
utilizando dados fictícios, sem validação direta com os
usuários da instituição.

Como melhorias futuras, destacam-se a implementação de
novas funcionalidades, a geração de relatórios, a exportação
de dados, a ampliação dos indicadores, o aprimoramento da
acessibilidade, a ampliação dos testes automatizados e a
realização de testes de usabilidade com usuários reais.

O IncluiSport representa uma oportunidade de aplicar a
tecnologia como ferramenta de organização, inclusão e
incentivo à prática esportiva.
