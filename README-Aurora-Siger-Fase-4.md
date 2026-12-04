# 🚀 Aurora Siger – Fase 4 | A Aurora Sustenta a Energia que Mantém a Colônia Viva

## SIGIC — Sistema Inteligente de Gerenciamento da Infraestrutura da Colônia

O **SIGIC** é uma aplicação acadêmica desenvolvida para representar e analisar a infraestrutura da colônia marciana Aurora Siger. A proposta é organizar os setores essenciais da colônia como módulos conectados em uma rede, aplicar algoritmos de grafos para estudar a conectividade e encontrar caminhos de menor distância e utilizar simulações para discutir distribuição e perda de energia.

O projeto combina um programa de terminal desenvolvido em **Python** com uma página de visualização interativa desenvolvida em **HTML, CSS e JavaScript**. As duas interfaces apresentam os mesmos conceitos e dados de referência, mas funcionam de maneira independente: a página HTML não executa nem importa o código Python.

> **Importante:** os dados, distâncias, prioridades e cálculos energéticos são hipóteses acadêmicas para fins de demonstração. Não representam especificações reais de uma instalação espacial.

---

## 📌 Objetivos

- Representar os setores da colônia e suas conexões por meio de um grafo ponderado e não direcionado.
- Consultar informações operacionais cadastradas para cada módulo.
- Visualizar a rede por lista e matriz de adjacência.
- Percorrer a rede utilizando Busca em Largura (BFS) e Busca em Profundidade (DFS).
- Encontrar caminhos de menor distância entre módulos utilizando o algoritmo de Dijkstra.
- Simular a indisponibilidade de uma conexão e verificar se existe uma rota alternativa.
- Estimar a perda de energia em função da distância percorrida.
- Demonstrar uma regra didática de priorização e distribuição de energia.
- Apresentar indicadores gerais de operação e conectividade da rede.

## 🏗️ Estrutura da infraestrutura

A colônia é representada por **oito módulos**. Cada módulo possui dados de consumo energético, prioridade operacional, nível numérico de prioridade, capacidade, necessidade de comunicação e status.

| Módulo | Consumo (kWh) | Prioridade | Capacidade | Comunicação | Status |
|---|---:|---|---:|---|---|
| Armazenamento | 20 | Crítica | 500 | Alta | Ativo |
| Centro de Controle | 50 | Alta | 100 | Alta | Ativo |
| Habitação | 80 | Alta | 120 | Média | Ativo |
| Centro Médico | 60 | Crítica | 80 | Alta | Ativo |
| Produção de Oxigênio | 90 | Crítica | 150 | Alta | Ativo |
| Agricultura | 100 | Média | 100 | Média | Ativo |
| Laboratório | 70 | Baixa | 60 | Baixa | Ativo |
| Comunicação | 40 | Alta | 70 | Alta | Ativo |

A soma dos consumos cadastrados é de **510 kWh**. Esse total é a soma dos valores definidos para a simulação; não representa uma medição em tempo real.

### Prioridades utilizadas

A simulação utiliza quatro níveis numéricos para ordenar os módulos:

1. **Crítica** — nível 1.
2. **Alta** — nível 2.
3. **Média** — nível 3.
4. **Baixa** — nível 4.

A classificação é uma hipótese de trabalho do projeto. Em uma operação real, prioridades e limites mínimos de energia precisariam ser estabelecidos por especialistas e protocolos de segurança.

---

## 🕸️ Representação da rede por grafos

Cada módulo é representado por um **vértice** (ou nó), e cada ligação entre dois módulos é uma **aresta**. O grafo é:

- **Não direcionado:** as conexões são bidirecionais; uma ligação entre A e B também permite o percurso de B para A.
- **Ponderado:** cada aresta possui um peso que representa a distância hipotética, em metros, entre os módulos.

A rede contém **12 conexões**:

| Módulo de origem | Módulo de destino | Distância |
|---|---|---:|
| Armazenamento | Centro de Controle | 10 m |
| Armazenamento | Habitação | 18 m |
| Armazenamento | Centro Médico | 25 m |
| Centro de Controle | Habitação | 15 m |
| Centro de Controle | Comunicação | 8 m |
| Centro de Controle | Laboratório | 22 m |
| Habitação | Agricultura | 12 m |
| Habitação | Centro Médico | 14 m |
| Agricultura | Produção de Oxigênio | 8 m |
| Centro Médico | Produção de Oxigênio | 15 m |
| Comunicação | Laboratório | 10 m |
| Produção de Oxigênio | Armazenamento | 20 m |

Os pesos permitem comparar rotas e calcular a soma das distâncias percorridas. Eles não representam consumo elétrico, tempo de transmissão ou risco operacional.

## 🧱 Estruturas de dados

O código utiliza diferentes estruturas para armazenar e consultar a infraestrutura:

- **Dicionários:** associam o nome de cada módulo aos seus atributos, permitindo consultar consumo, prioridade, capacidade, comunicação e status.
- **Listas:** armazenam coleções de módulos, vizinhos e resultados das buscas.
- **Tuplas:** representam cada conexão no formato `(origem, destino, distância)`. São utilizadas para agrupar os dados de uma aresta.
- **Lista de adjacência:** para cada módulo, armazena seus vizinhos e os pesos das conexões. É utilizada pelos algoritmos de percurso e pelo cálculo de rotas.
- **Matriz de adjacência:** organiza as relações entre todos os pares de módulos em uma matriz de distâncias. Um valor diferente de zero indica uma conexão; zero indica ausência de conexão ou a diagonal principal.

---

## 🧠 Algoritmos implementados

### BFS — Busca em Largura (*Breadth-First Search*)

A BFS começa em um módulo escolhido e visita seus vizinhos por níveis: primeiro os vizinhos diretos, depois os vizinhos desses módulos e assim sucessivamente. A implementação utiliza uma **fila** (`deque`), seguindo a lógica FIFO (*First In, First Out*).

No SIGIC, a BFS permite observar quais módulos podem ser alcançados a partir de um ponto inicial e analisar a conectividade da rede. A busca considera a quantidade de arestas percorridas, e não o peso das distâncias.

### DFS — Busca em Profundidade (*Depth-First Search*)

A DFS explora um caminho o mais profundamente possível antes de retornar para visitar outras possibilidades. A implementação utiliza uma **pilha** e registra os vértices já visitados para evitar repetições.

No SIGIC, a DFS permite explorar a estrutura da rede e visualizar a ordem de visita dos módulos alcançáveis a partir da origem selecionada.

### Dijkstra — Caminho de menor distância

O algoritmo de Dijkstra calcula o caminho cuja soma dos pesos das arestas é a menor entre uma origem e um destino.

De forma simplificada, o algoritmo:

1. Define a distância da origem como zero e as demais como infinitas.
2. Seleciona o vértice não visitado com a menor distância conhecida.
3. Analisa seus vizinhos e atualiza as distâncias quando encontra um caminho menor.
4. Registra os predecessores para reconstruir a rota encontrada.
5. Retorna o caminho e a distância total; se não houver rota, informa que o destino não é alcançável.

Como as distâncias cadastradas são positivas, elas são adequadas para a aplicação do algoritmo. **O critério de otimização é exclusivamente a distância**, não o consumo de energia ou outro indicador.

---

## ⚙️ Simulações e análises do sistema Python

O programa de terminal oferece as seguintes funcionalidades:

| Opção | Funcionalidade | O que faz |
|---:|---|---|
| 1 | Visualizar rede | Exibe a lista de adjacência e as conexões da colônia. |
| 2 | Consultar módulos | Apresenta os atributos cadastrados de cada módulo. |
| 3 | Executar BFS | Percorre a rede em largura a partir de um módulo. |
| 4 | Executar DFS | Percorre a rede em profundidade a partir de um módulo. |
| 5 | Calcular caminho mínimo | Executa Dijkstra entre origem e destino. |
| 6 | Visualizar matriz | Exibe a matriz de adjacência com as distâncias. |
| 7 | Simular falha | Remove temporariamente uma conexão e procura uma rota alternativa. |
| 8 | Priorizar energia | Distribui a energia disponível seguindo a ordem de prioridade. |
| 9 | Simular perda energética | Calcula a energia estimada após uma distância e apresenta a derivada do modelo. |
| 10 | Comparar rota e perda | Calcula a rota de menor distância e estima a perda correspondente. |
| 11 | Analisar conectividade | Executa BFS a partir de cada módulo e conta quantos módulos são alcançáveis. |
| 12 | Indicadores operacionais | Apresenta módulos ativos, percentual, consumo, conexões e taxa de perda adotada. |
| 0 | Encerrar | Finaliza o programa. |

### Simulação de falha de conexão

O usuário escolhe uma das conexões cadastradas para representar uma falha temporária. O sistema remove essa ligação da lista de conexões ativas, solicita origem e destino e executa Dijkstra na rede modificada. Se existir outro caminho, a rota alternativa e sua distância são exibidas. Ao final, a conexão original é restaurada.

Essa funcionalidade demonstra uma análise básica de resiliência da topologia. Ela não identifica automaticamente todas as conexões críticas; permite testar manualmente a remoção de uma ligação por vez.

### Priorização e distribuição de energia

O usuário informa a quantidade de energia disponível para um período. O programa ordena os módulos pelo nível numérico de prioridade e tenta atender o consumo cadastrado de cada um. Quando a energia restante não é suficiente para atender integralmente um módulo, o saldo é atribuído a ele e os módulos seguintes podem ficar sem atendimento.

Trata-se de uma **regra didática de alocação sequencial**, não de um otimizador matemático completo. A implementação não aplica limites mínimos de segurança, não divide a energia proporcionalmente e não verifica a capacidade física de distribuição.

### Análise de conectividade

O sistema executa BFS a partir de cada um dos oito módulos e informa quantos módulos podem ser alcançados. Se algum módulo alcançar menos do que o total da rede, isso pode indicar que existe uma região desconectada.

### Indicadores operacionais

A opção de indicadores apresenta:

- Quantidade de módulos com status Ativo e percentual em relação ao total.
- Soma dos consumos cadastrados.
- Quantidade de conexões ativas.
- Taxa de perda energética definida no modelo.

Os indicadores são calculados a partir dos dados estáticos cadastrados no código, e não de sensores ou telemetria em tempo real.

---

## 📐 Modelo matemático de perda energética

O projeto utiliza um modelo linear simplificado para estimar a redução da energia recebida conforme a distância percorrida:

\[
E(d) = E_0 \cdot (1 - k \cdot d)
\]

Onde:

- `E(d)` é a energia estimada após percorrer a distância `d`, em kWh.
- `E₀` é a energia inicial transmitida, em kWh.
- `d` é a distância percorrida, em metros.
- `k` é a taxa de perda por metro, definida como `0,002`.

A taxa corresponde a **0,2% da energia inicial por metro**. O resultado calculado é limitado a zero para evitar energia recebida negativa.

A derivada utilizada é:

\[
\frac{dE}{dd} = -k \cdot E_0
\]

A derivada negativa indica que, segundo o modelo, a energia estimada diminui à medida que a distância aumenta. A opção de comparação de rota utiliza uma energia de referência de **100 kWh**, calcula a menor distância com Dijkstra e estima a energia recebida para essa distância.

> Este modelo é uma simplificação acadêmica. Não considera características físicas dos cabos, eficiência de conversão, resistência elétrica, perdas por equipamentos ou outras variáveis de uma instalação real.

---

## 🌱 Relação com ESG

A proposta também permite discutir aspectos de sustentabilidade e gestão responsável:

- **Ambiental (E):** reduzir distâncias desnecessárias, acompanhar perdas estimadas e evitar desperdício de energia.
- **Social (S):** destacar sistemas relacionados à sobrevivência e ao atendimento da tripulação, como produção de oxigênio, saúde e habitação.
- **Governança (G):** explicitar níveis de prioridade, registrar critérios de decisão e reconhecer as limitações dos dados e dos modelos utilizados.

Essa relação é conceitual e baseada nas hipóteses da simulação; não representa uma certificação ou avaliação ESG formal.

---

## 🖥️ Interface visual em HTML

O arquivo `sigic_aurora_siger.html` apresenta uma página independente para explorar visualmente a infraestrutura. Ela inclui:

- **Mapa interativo da rede:** apresenta os oito módulos e as doze conexões; é possível selecionar um módulo diretamente no mapa.
- **Dijkstra:** permite escolher origem e destino, calcular a rota de menor distância e destacar os módulos do caminho.
- **BFS e DFS:** exibem a ordem de visita dos módulos a partir da origem selecionada.
- **Simulação de perda energética:** recebe energia inicial e distância e apresenta energia estimada recebida e perda estimada.
- **Cards dos módulos:** exibem consumo, capacidade, status e prioridade.
- **Indicadores de referência:** mostram quantidade de módulos, conexões e consumo cadastrado.

A página implementa suas próprias operações em JavaScript. Ela **não está conectada ao programa Python por API, servidor ou banco de dados**. Por isso, alterações realizadas nos dados do Python precisam ser replicadas manualmente no HTML para manter as duas versões alinhadas.

A interface HTML não contém todas as opções do menu Python: por exemplo, a simulação de falha de conexão, a distribuição de energia por prioridade e a matriz de adjacência estão disponíveis no programa Python, não como controles da página.

---

## 📂 Organização dos arquivos

```text
Aurora-Siger-Fase-4/
├── README.md
├── codigo_fonte.py
├── sigic_aurora_siger.html
├── rede_colonia.pdf
└── documentacao_complementar_SIGIC.pdf
```

| Arquivo | Descrição |
|---|---|
| `README.md` | Apresentação do projeto, conceitos, funcionalidades e instruções de execução. |
| `codigo_fonte.py` | Programa principal em Python, com dados, estruturas, algoritmos, menu e simulações. |
| `sigic_aurora_siger.html` | Interface visual independente, implementada em HTML, CSS e JavaScript. |
| `rede_colonia.pdf` | Diagrama visual da rede de módulos e conexões. |
| `documentacao_complementar_SIGIC.pdf` | Documento acadêmico com explicações adicionais sobre a implementação. |

Os documentos PDF foram organizados com nomes padronizados para facilitar sua identificação no repositório.

---

## ▶️ Como executar o projeto

### 1. Pré-requisitos

- Python 3 instalado para executar o programa de terminal.
- Navegador atualizado para abrir a interface HTML.
- Visual Studio Code (recomendado, mas não obrigatório).

O código Python utiliza apenas bibliotecas da própria instalação do Python:

- `collections.deque`, utilizada na implementação da fila da BFS.
- `math.inf`, utilizada para representar distâncias inicialmente infinitas.

Não é necessário instalar bibliotecas externas para executar o arquivo Python fornecido.

### 2. Executar o programa Python

1. Baixe ou clone o repositório.
2. Abra a pasta do projeto no Visual Studio Code.
3. Abra o terminal integrado.
4. Execute:

```bash
python codigo_fonte.py
```

Em alguns ambientes, utilize:

```bash
python3 codigo_fonte.py
```

5. O menu do SIGIC será exibido no terminal. Digite o número da funcionalidade desejada e siga as instruções.
6. Para encerrar, selecione a opção `0`.

### 3. Abrir a interface HTML

1. Abra a pasta do projeto no Visual Studio Code ou no explorador de arquivos.
2. Abra o arquivo `sigic_aurora_siger.html` diretamente em um navegador.
3. Se preferir, utilize a extensão **Live Server** do VS Code e selecione **Open with Live Server**.
4. Escolha os módulos de origem e destino ou utilize os controles da página para testar as funcionalidades.

A página é executada localmente no navegador e não exige servidor ou banco de dados para as funções implementadas.

---

## ⚠️ Limitações e premissas

Para interpretar corretamente os resultados, é importante considerar que:

1. Os dados dos módulos, distâncias, prioridades e status são definidos previamente no código.
2. Não há integração com sensores, telemetria, banco de dados ou serviços externos.
3. As distâncias são valores hipotéticos e os pesos do grafo representam apenas distância.
4. Dijkstra encontra a menor distância, mas não calcula diretamente a rota de menor consumo energético ou menor risco.
5. O modelo de perda de energia é linear e simplificado, adotado como hipótese acadêmica.
6. A distribuição de energia é sequencial por prioridade e não considera limites mínimos de segurança ou otimização proporcional.
7. A simulação de falha testa a remoção manual de uma conexão por vez e restaura a ligação ao final.
8. Python e HTML mantêm implementações separadas; alterações em uma versão não atualizam automaticamente a outra.

Essas limitações delimitam o escopo atual do protótipo e indicam possibilidades de evolução, como integração entre as interfaces, atualização dinâmica dos dados, regras de segurança energética e modelos físicos mais completos.

---

## 👥 Integrantes

- **Abner Miranda Romão** — RM 576928
- **Bianca Pavan Andre** — RM 574521
- **Beatriz Lopes de Lima** — RM 575983
- **Gabriel Eduardo Alvite Mendes** — RM 576675
- **Reinaldo Dias Esteves Macieira Junior** — RM 576318

## 🏫 Instituição

**FIAP — Faculdade de Informática e Administração Paulista**  
Projeto acadêmico: **Aurora Siger – Fase 4 | A Aurora Sustenta a Energia que Mantém a Colônia Viva**

---

## ✅ Conclusão

O SIGIC demonstra como grafos, estruturas de dados, algoritmos de busca e caminhos mínimos e uma modelagem matemática simplificada podem ser aplicados à representação de uma infraestrutura complexa. A solução permite explorar a conectividade entre os setores da colônia, testar rotas alternativas, simular prioridades de distribuição e estimar perdas de energia de acordo com a distância.

Mais do que apresentar resultados numéricos, o projeto evidencia a importância de documentar critérios, compreender as hipóteses adotadas e reconhecer os limites de uma simulação ao utilizar tecnologia para apoiar decisões em um cenário de exploração espacial.
