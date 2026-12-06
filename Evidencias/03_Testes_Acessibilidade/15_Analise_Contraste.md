# Análise de Contraste de Cores – IncluiSport

## 1. Identificação do teste

- ID: TA08
- Categoria: Testes de acessibilidade
- Sistema: IncluiSport
- Referência: WCAG 2.1 – Nível AA
- Arquivo analisado: app/static/style.css
- Método: cálculo da relação de contraste entre as cores utilizadas na interface.

## 2. Objetivo

Verificar se as combinações de cores utilizadas no IncluiSport apresentam contraste adequado, favorecendo a leitura das informações e a identificação dos elementos da interface, principalmente por usuários com baixa visão.

## 3. Critérios de avaliação

De acordo com as diretrizes WCAG 2.1, nível AA, foram considerados os seguintes critérios:

- Contraste mínimo de 4,5:1 para textos de tamanho normal.
- Contraste mínimo de 3:1 para textos de tamanho grande.
- Contraste mínimo de 3:1 para informações visuais necessárias à identificação de componentes de interface.

## 4. Resultados da análise

| Elemento analisado | Cor do texto | Cor do fundo | Contraste | Resultado |
|---|---|---|---|---|
| Cabeçalho, menu e rodapé | #FFFFFF | #173C59 | 11,49:1 | Aprovado |
| Texto principal | #243447 | #F4F6F9 | 11,70:1 | Aprovado |
| Texto secundário | #526174 | #FFFFFF | 6,32:1 | Aprovado |
| Botão Editar | #FFFFFF | #1D4ED8 | 6,70:1 | Aprovado |
| Botão Excluir | #FFFFFF | #B91C1C | 6,47:1 | Aprovado |
| Status Ativo | #166534 | #DCFCE7 | 6,49:1 | Aprovado |
| Status Inativo | #92400E | #FEF3C7 | 6,37:1 | Aprovado |
| Mensagem de erro | #991B1B | #FEE2E2 | 6,80:1 | Aprovado |
| Indicador total de atletas | #1D4ED8 | #FFFFFF | 6,70:1 | Aprovado |
| Indicador de atletas ativos | #166534 | #FFFFFF | 7,13:1 | Aprovado |
| Indicador de atletas inativos | #92400E | #FFFFFF | 7,09:1 | Aprovado |

## 5. Contraste dos componentes de interface

| Elemento | Cor analisada | Fundo | Contraste | Resultado |
|---|---|---|---|---|
| Borda dos campos | #64748B | #FFFFFF | 4,76:1 | Aprovado |
| Contorno de foco | #2563EB | #FFFFFF | 5,17:1 | Aprovado |
| Contorno de foco no cabeçalho | #FFFFFF | #173C59 | 11,49:1 | Aprovado |

Durante a análise inicial, foi identificado que o contorno azul de foco sobre o cabeçalho apresentava uma relação de contraste de 2,22:1.

Para corrigir esse problema, foi realizada uma alteração no arquivo style.css, utilizando um contorno branco nos links do cabeçalho.

Após a implementação da melhoria, o teste foi realizado novamente, apresentando contraste adequado e identificação visual do foco durante a navegação por teclado.

### Evidência da melhoria

![Contraste do foco no cabeçalho](18_Contraste_Foco_Cabecalho.png)

## 6. Recursos complementares de acessibilidade

Durante a análise do código CSS, também foram identificados os seguintes recursos:

- Indicação visual de foco durante a navegação por teclado.
- Link para acesso direto ao conteúdo principal.
- Botões com altura mínima de 44 pixels.
- Campos de formulário com altura mínima de 46 pixels.
- Adaptação da interface para dispositivos móveis.
- Rolagem horizontal nas tabelas em telas menores.
- Respeito à preferência por movimentos reduzidos.
- Identificação dos status por texto e cor.

## 7. Resultados observados

As principais combinações de cores utilizadas nos textos, botões, indicadores e mensagens apresentaram taxas de contraste superiores ao mínimo recomendado pela WCAG 2.1, nível AA.

A utilização de textos associados às cores dos indicadores e dos status também contribui para que as informações não dependam exclusivamente da percepção das cores.

O ponto de atenção identificado inicialmente no contraste do contorno de foco sobre o cabeçalho foi corrigido por meio de uma alteração no CSS. Após a realização de um novo teste, foi possível verificar a melhoria na identificação visual do elemento selecionado.

## 8. Conclusão

A análise apresentou resultados satisfatórios nas combinações de cores avaliadas, demonstrando a preocupação com a legibilidade e a acessibilidade visual do IncluiSport.

Durante os testes, foi identificada uma oportunidade de melhoria no contraste do foco do cabeçalho, que foi corrigida e validada posteriormente.

As combinações de cores analisadas atenderam aos limites mínimos de contraste considerados neste teste, conforme os critérios da WCAG 2.1, nível AA.

Os resultados não representam uma certificação completa de conformidade com todas as diretrizes de acessibilidade.

Situação do teste TA08: Aprovado.

## 9. Referências

- W3C – Web Content Accessibility Guidelines (WCAG) 2.1.
- https://www.w3.org/TR/WCAG21/
- Critério 1.4.3 – Contraste mínimo.
- Critério 1.4.11 – Contraste não textual.
- Arquivo app/static/style.css do projeto IncluiSport.
