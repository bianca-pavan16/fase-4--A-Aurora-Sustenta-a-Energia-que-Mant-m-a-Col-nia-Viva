
# 🚀 Aurora Siger – Fase 4
## A Aurora Sustenta a Energia que Mantém a Colônia Viva

### SIGIC — Sistema Inteligente de Gerenciamento da Infraestrutura da Colônia

O **SIGIC (Sistema Inteligente de Gerenciamento da Infraestrutura da Colônia)** é um sistema desenvolvido para representar, monitorar e analisar computacionalmente a infraestrutura de uma colônia em Marte, denominada Aurora Siger.

O projeto tem como objetivo demonstrar como conceitos de Ciência da Computação, algoritmos de grafos, estruturas de dados e modelagem matemática podem ser aplicados para otimizar a conectividade entre os módulos da colônia, analisar rotas, simular falhas e estimar perdas energéticas.

A solução foi desenvolvida utilizando Python para o processamento das informações e execução dos algoritmos, além de HTML, CSS e JavaScript para a criação de uma interface visual interativa.

> **Contexto:** os valores de consumo, distâncias, capacidades e prioridades utilizados são dados hipotéticos, definidos para fins acadêmicos e de simulação.

---

# 🎯 1. Objetivos do Projeto

O projeto busca desenvolver uma representação computacional da infraestrutura da Aurora Siger, permitindo analisar o funcionamento da rede e compreender como decisões relacionadas à distribuição de recursos podem impactar a operação da colônia.

Entre os principais objetivos estão:

- Representar os módulos da colônia por meio de um grafo ponderado.
- Organizar os dados utilizando estruturas de dados em Python.
- Implementar algoritmos de busca e caminhos mínimos.
- Identificar rotas mais curtas entre os módulos.
- Analisar a conectividade da infraestrutura.
- Simular falhas em conexões e verificar rotas alternativas.
- Estimar perdas energéticas durante a transmissão.
- Simular a distribuição de energia considerando prioridades operacionais.
- Desenvolver indicadores para análise da infraestrutura.
- Relacionar a solução aos princípios de sustentabilidade e governança ESG.

---

# 🏗️ 2. Organização da Infraestrutura da Colônia

A infraestrutura da Aurora Siger é composta por oito módulos, cada um responsável por uma função essencial para o funcionamento da base marciana.

Cada módulo possui informações relacionadas ao consumo energético, prioridade operacional, capacidade de armazenamento, necessidade de comunicação e status de funcionamento.

## 2.1 Módulos da Colônia

| Módulo | Consumo (kWh) | Prioridade | Capacidade | Comunicação |
|---|---:|---|---:|---|
| Armazenamento | 20 | Crítica | 500 | Alta |
| Centro de Controle | 50 | Alta | 100 | Alta |
| Habitação | 80 | Alta | 120 | Média |
| Centro Médico | 60 | Crítica | 80 | Alta |
| Produção de Oxigênio | 90 | Crítica | 150 | Alta |
| Agricultura | 100 | Média | 100 | Média |
| Laboratório | 70 | Baixa | 60 | Baixa |
| Comunicação | 40 | Alta | 70 | Alta |

Todos os módulos estão inicialmente cadastrados com status operacional **Ativo**.

O consumo energético total cadastrado é de **510 kWh**.

## 2.2 Classificação de Prioridades

Os módulos são classificados de acordo com sua importância operacional:

- **Crítica (nível 1):** módulos essenciais para a sobrevivência e segurança da colônia.
- **Alta (nível 2):** módulos importantes para a continuidade das operações.
- **Média (nível 3):** módulos relevantes para a manutenção e sustentabilidade.
- **Baixa (nível 4):** módulos que podem receber menor prioridade em situações de restrição energética.

Essa classificação é utilizada na simulação de distribuição de energia.

---

# 🕸️ 3. Representação da Infraestrutura por Grafos

A rede da colônia é representada por um **grafo ponderado e não direcionado**.

Nesse modelo:

- **Vértices:** representam os oito módulos da infraestrutura.
- **Arestas:** representam as conexões físicas entre os módulos.
- **Pesos:** representam as distâncias hipotéticas, em metros, entre os módulos.

O grafo é não direcionado porque as conexões são consideradas bidirecionais.

A rede possui oito vértices e doze conexões.

## 3.1 Conexões da Rede

| Origem | Destino | Distância |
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

Os pesos das conexões permitem calcular caminhos mínimos e comparar diferentes possibilidades de deslocamento dentro da infraestrutura.

## 3.2 Lista de Adjacência

A lista de adjacência organiza os módulos e seus respectivos vizinhos, armazenando também o peso de cada conexão.

Essa estrutura facilita a execução dos algoritmos BFS, DFS e Dijkstra, pois permite consultar diretamente os módulos conectados a determinado vértice.

## 3.3 Matriz de Adjacência

A matriz de adjacência representa as relações entre todos os pares de módulos.

Cada posição da matriz indica a distância entre dois módulos conectados. Quando não existe conexão direta, o valor é zero.

Essa representação permite visualizar a estrutura da rede de maneira organizada e facilita a análise das conexões existentes.

---

# 🧠 4. Algoritmos Implementados

O SIGIC utiliza três algoritmos fundamentais para análise de redes e grafos.

## 4.1 BFS — Busca em Largura

**Breadth-First Search**

A BFS percorre o grafo explorando primeiro os vértices mais próximos do ponto inicial, avançando progressivamente pelos níveis da rede.

A implementação utiliza uma fila (`deque`), seguindo o princípio FIFO (First In, First Out).

No SIGIC, a BFS permite:

- Identificar os módulos alcançáveis a partir de uma origem.
- Analisar a conectividade da infraestrutura.
- Verificar quais setores podem ser acessados pela rede.

A busca considera a quantidade de conexões percorridas, não a distância associada aos pesos.

## 4.2 DFS — Busca em Profundidade

**Depth-First Search**

A DFS percorre o grafo explorando um caminho até onde for possível antes de retornar e verificar outras possibilidades.

Sua implementação utiliza uma pilha e um conjunto de vértices visitados.

No SIGIC, a DFS permite:

- Explorar a estrutura da rede.
- Identificar os módulos conectados.
- Analisar diferentes caminhos de acesso.
- Observar a ordem de exploração dos vértices.

## 4.3 Dijkstra — Caminho Mínimo

O algoritmo de Dijkstra é utilizado para encontrar o caminho de menor distância entre dois módulos da colônia.

O funcionamento ocorre por meio das seguintes etapas:

1. Definição do módulo de origem.
2. Inicialização das distâncias, considerando zero para a origem e infinito para os demais módulos.
3. Seleção do vértice não visitado com a menor distância conhecida.
4. Análise dos módulos vizinhos.
5. Atualização das distâncias quando um caminho menor é encontrado.
6. Reconstrução do caminho utilizando os predecessores.

No SIGIC, Dijkstra permite identificar rotas mais curtas entre os módulos, utilizando as distâncias cadastradas nas conexões.

**Importante:** o algoritmo otimiza a distância percorrida, não diretamente o consumo energético ou o risco operacional.

---

# 🧱 5. Estruturas de Dados Utilizadas

O desenvolvimento utiliza diferentes estruturas de dados estudadas em Python.

### Dicionários

Utilizados para organizar as informações de cada módulo por meio de pares de chave e valor.

Permitem armazenar e consultar atributos como consumo, prioridade, capacidade, comunicação e status.

### Listas

Utilizadas para armazenar conjuntos de módulos, conexões, vizinhos e resultados dos algoritmos.

### Tuplas

Utilizadas para representar as conexões entre módulos, armazenando:

- Módulo de origem.
- Módulo de destino.
- Distância da conexão.

### Lista de Adjacência

Utilizada para representar os vizinhos de cada módulo e os respectivos pesos das conexões.

### Matriz de Adjacência

Utilizada para representar numericamente as relações entre os módulos, facilitando a visualização da estrutura da rede.

A combinação dessas estruturas permite organizar os dados e executar as operações de maneira eficiente.

---

# ⚙️ 6. Funcionalidades do Sistema

O programa Python possui um menu interativo no terminal, permitindo selecionar diferentes funcionalidades.

| Opção | Funcionalidade | Descrição |
|---|---|---|
| 1 | Visualizar rede | Apresenta a lista de adjacência e as conexões. |
| 2 | Consultar módulos | Exibe as informações cadastradas de cada módulo. |
| 3 | Executar BFS | Realiza a busca em largura. |
| 4 | Executar DFS | Realiza a busca em profundidade. |
| 5 | Caminho mínimo | Executa Dijkstra entre dois módulos. |
| 6 | Matriz de adjacência | Apresenta a matriz da infraestrutura. |
| 7 | Simular falha | Remove temporariamente uma conexão e procura uma rota alternativa. |
| 8 | Priorizar energia | Distribui energia de acordo com os níveis de prioridade. |
| 9 | Perda energética | Calcula a energia estimada após a transmissão. |
| 10 | Comparar rota e perda | Relaciona a menor distância encontrada com a perda energética estimada. |
| 11 | Analisar conectividade | Verifica quantos módulos podem ser alcançados a partir de cada módulo. |
| 12 | Indicadores operacionais | Apresenta informações gerais sobre a infraestrutura. |
| 0 | Encerrar | Finaliza a execução do programa. |

## 6.1 Simulação de Falhas

O sistema permite selecionar uma conexão para simular sua indisponibilidade.

Após a remoção temporária da conexão, o algoritmo de Dijkstra é executado para verificar se existe outra rota entre os módulos escolhidos.

Se uma rota alternativa existir, o sistema apresenta o caminho e sua distância total.

Ao final da simulação, a conexão original é restaurada.

Essa funcionalidade demonstra como a infraestrutura pode reagir à indisponibilidade de uma ligação.

## 6.2 Distribuição e Priorização Energética

A distribuição energética considera os níveis de prioridade cadastrados para os módulos.

O usuário informa a quantidade de energia disponível e o sistema organiza os módulos de acordo com sua importância operacional.

A distribuição acontece de forma sequencial, atendendo primeiro os módulos de maior prioridade.

Caso a energia disponível seja insuficiente, o sistema utiliza o saldo restante para o próximo módulo, podendo ocorrer atendimento parcial.

A funcionalidade demonstra como critérios de prioridade podem auxiliar na tomada de decisões em situações de restrição energética.

## 6.3 Análise de Conectividade

O sistema executa BFS a partir de cada módulo para identificar quantos outros módulos podem ser alcançados.

Essa análise permite observar se a infraestrutura permanece conectada e identificar possíveis regiões isoladas.

## 6.4 Indicadores Operacionais

O sistema apresenta indicadores relacionados à situação geral da rede, incluindo:

- Quantidade de módulos ativos.
- Percentual de módulos ativos.
- Consumo energético total cadastrado.
- Quantidade de conexões.
- Taxa de perda energética adotada no modelo.

Esses indicadores permitem compreender melhor a organização e as características da infraestrutura simulada.

---

# 📐 7. Modelagem Matemática e Perda Energética

Uma das propostas do SIGIC é analisar como a distância percorrida pode influenciar a quantidade de energia recebida por determinado módulo.

Para isso, foi desenvolvida uma função matemática simplificada de perda energética.

## 7.1 Função de Perda Energética

A fórmula utilizada é:

\[
E(d) = E_0 \cdot (1-k \cdot d)
\]

Onde:

- **E(d):** energia estimada após a transmissão.
- **E₀:** energia inicial transmitida.
- **k:** taxa de perda energética por metro.
- **d:** distância percorrida em metros.

A taxa utilizada no projeto é:

\[
k = 0,002
\]

Isso representa uma perda estimada de 0,2% da energia inicial por metro percorrido.

O resultado é limitado a zero para impedir valores negativos de energia.

## 7.2 Aplicação da Derivada

Para analisar a variação da energia em relação à distância, utilizamos o conceito de derivada.

A derivada da função é:

\[
E'(d) = -k \cdot E_0
\]

A derivada apresenta uma taxa de variação negativa, indicando que, de acordo com o modelo, o aumento da distância provoca uma redução da energia estimada recebida.

Quando a função atinge o limite zero, a energia permanece em zero e sua derivada passa a ser zero nesse trecho.

## 7.3 Aplicação no SIGIC

O modelo matemático é utilizado para:

- Estimar a energia recebida após determinada distância.
- Calcular a perda energética.
- Comparar diferentes distâncias.
- Relacionar os resultados com as rotas encontradas pelo algoritmo de Dijkstra.

Dessa forma, o projeto integra algoritmos de grafos e modelagem matemática para analisar aspectos da infraestrutura energética.

> A função é uma hipótese acadêmica simplificada e não representa um modelo físico completo de transmissão de energia.

---

# 🌱 8. Sustentabilidade e Governança ESG

O SIGIC também apresenta uma relação com os princípios ESG (Environmental, Social and Governance), considerando a importância da sustentabilidade e da gestão responsável dos recursos da colônia.

## Ambiental — Environmental (E)

O projeto aborda a eficiência energética por meio da análise de distâncias, estimativas de perdas e priorização de recursos.

A proposta é reduzir desperdícios e incentivar uma utilização mais eficiente da energia disponível.

## Social — Social (S)

A classificação de prioridades considera a importância dos módulos relacionados à sobrevivência e ao bem-estar da tripulação.

Setores como habitação, centro médico e produção de oxigênio representam serviços essenciais para a manutenção da vida na colônia.

## Governança — Governance (G)

O sistema utiliza critérios definidos para organizar a infraestrutura e apoiar decisões operacionais.

A classificação de prioridades, os indicadores e as simulações permitem analisar diferentes cenários e compreender os critérios utilizados na distribuição dos recursos.

A proposta demonstra como a tecnologia pode contribuir para uma gestão mais organizada, transparente e responsável.

---

# 🖥️ 9. Interface Visual Interativa

Além do programa Python, o projeto possui uma interface desenvolvida com HTML, CSS e JavaScript.

O arquivo `sigic_aurora_siger.html` permite visualizar e explorar a infraestrutura da colônia por meio de uma representação gráfica.

Entre os recursos disponíveis estão:

- Visualização interativa dos módulos e conexões.
- Seleção de módulos diretamente no grafo.
- Cálculo de caminhos mínimos utilizando Dijkstra.
- Exploração da rede por BFS e DFS.
- Simulação de perda energética.
- Exibição das informações dos módulos.
- Indicadores gerais da infraestrutura.

A interface facilita a compreensão visual dos algoritmos e permite explorar a organização da rede de maneira mais intuitiva.

**Observação:** a interface HTML e o programa Python possuem implementações independentes. Não existe integração automática entre os dois arquivos ou sincronização de dados em tempo real.

---

# 🛠️ 10. Tecnologias Utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Desenvolvimento da lógica principal e algoritmos. |
| HTML | Estrutura da interface visual. |
| CSS | Estilização e organização visual. |
| JavaScript | Interatividade e implementação dos algoritmos na interface. |
| Visual Studio Code | Ambiente de desenvolvimento. |
| Git e GitHub | Versionamento e armazenamento do projeto. |

O programa Python utiliza recursos da biblioteca padrão, incluindo:

- `collections.deque`: implementação da fila utilizada na BFS.
- `math.inf`: representação de distâncias inicialmente infinitas.

Não são necessárias bibliotecas externas para executar o código Python fornecido.

---

# ▶️ 11. Como Executar o Projeto

## 11.1 Pré-requisitos

Para executar o projeto, é necessário possuir:

- Python 3 instalado.
- Visual Studio Code (recomendado).
- Navegador atualizado para visualizar a interface HTML.

## 11.2 Executando o Python

1. Baixe ou clone o repositório.
2. Abra a pasta do projeto no Visual Studio Code.
3. Abra o terminal integrado.
4. Execute o comando:

```bash
python codigo_fonte.py
```

Caso necessário, utilize:

```bash
python3 codigo_fonte.py
```

5. O menu principal será apresentado no terminal.
6. Escolha a funcionalidade desejada digitando o número correspondente.
7. Para encerrar o programa, selecione a opção `0`.

## 11.3 Executando a Interface HTML

1. Abra a pasta do projeto.
2. Localize o arquivo `sigic_aurora_siger.html`.
3. Abra o arquivo diretamente no navegador.

Também é possível utilizar a extensão Live Server no Visual Studio Code para visualizar a interface.

Não é necessário configurar um servidor ou banco de dados para executar as funcionalidades implementadas.

---

# 📂 12. Estrutura do Repositório

```text
Aurora-Siger-Fase-4/
│
├── codigo_fonte.py
│
├── sigic_aurora_siger.html
│
├── rede_colonia.pdf
│
├── documentacao_complementar.pdf
│
├── link_video.txt
│
└── README.md
```

### Descrição dos arquivos

- **codigo_fonte.py:** arquivo principal contendo os dados da infraestrutura, estruturas de dados, algoritmos e funcionalidades do sistema.
- **sigic_aurora_siger.html:** interface visual interativa desenvolvida com HTML, CSS e JavaScript.
- **rede_colonia.pdf:** representação visual do grafo da infraestrutura.
- **documentacao_complementar.pdf:** documentação acadêmica detalhada do projeto.
- **link_video.txt:** endereço do vídeo de apresentação publicado no YouTube.
- **README.md:** documentação principal do repositório.

---

# ⚠️ 13. Limitações e Considerações Técnicas

O sistema foi desenvolvido com finalidade acadêmica, utilizando os conceitos estudados durante a fase.

Algumas considerações importantes:

1. Os dados dos módulos e das conexões são previamente definidos no código.
2. O sistema não utiliza sensores ou telemetria em tempo real.
3. As distâncias representam valores hipotéticos.
4. O algoritmo de Dijkstra considera a menor distância, não diretamente o menor consumo energético.
5. O modelo de perda energética utiliza uma função linear simplificada.
6. A distribuição de energia segue uma ordem de prioridades e não representa um sistema completo de otimização.
7. A simulação de falhas permite testar manualmente a remoção de conexões.
8. As interfaces Python e HTML funcionam de forma independente.

Essas limitações representam oportunidades para futuras melhorias, como integração entre as interfaces, utilização de dados dinâmicos, implementação de limites mínimos de energia e desenvolvimento de modelos energéticos mais completos.

---

# 🎥 14. Vídeo de Apresentação

O projeto possui uma apresentação em vídeo demonstrando sua proposta e funcionamento.

**Assista no YouTube:**

https://youtu.be/0I9rZqgjaJ4

**Repositorio**
https://github.com/bianca-pavan16/fase-4--A-Aurora-Sustenta-a-Energia-que-Mant-m-a-Col-nia-Viva.git

---

# 👥 15. Integrantes do Grupo

- **Reinaldo Dias Esteves Macieira Júnior**
- **Gabriel Eduardo Alvite Mendes**
- **Beatriz Lopes de Lima**
- **Abner Miranda Romão**
- **Bianca Pavan Andre**

---

# 🏫 16. Instituição de Ensino

**FIAP — Faculdade de Informática e Administração Paulista**

Projeto acadêmico: **Aurora Siger – Fase 4**

Tema: **A Aurora Sustenta a Energia que Mantém a Colônia Viva**

---

# ✅ 17. Conclusão

O desenvolvimento do SIGIC demonstra como diferentes conceitos da Ciência da Computação podem ser integrados para solucionar problemas relacionados à organização e ao gerenciamento de uma infraestrutura complexa.

Por meio de grafos, algoritmos de busca, caminhos mínimos, estruturas de dados e modelagem matemática, o sistema permite representar a rede da colônia, analisar sua conectividade, calcular rotas, simular falhas e estimar perdas energéticas.

Além da implementação técnica, o projeto evidencia a importância da sustentabilidade, da priorização de recursos e da governança tecnológica em cenários nos quais a eficiência operacional é fundamental.

A Aurora Siger representa, assim, uma aplicação acadêmica de como a tecnologia pode contribuir para o planejamento e a manutenção de uma colônia sustentável em Marte.

**FIAP | Aurora Siger – Fase 4 | SIGIC**
