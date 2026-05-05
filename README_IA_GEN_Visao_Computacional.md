# Práticas com IA Generativa — Visão Computacional

Este README descreve o passo a passo para construir os três cenários da atividade **Práticas com IA Generativa — Visão Computacional**.

A proposta é desenvolver soluções simples, funcionais e demonstráveis em aproximadamente 1 hora, usando Python, modelos pré-treinados e bibliotecas de visão computacional / IA generativa.

Este repositório será organizado como uma coleção de práticas independentes. Cada cenário terá sua própria pasta, dependências, script principal, imagens de entrada e documentação curta. Assim, cada entrega fica isolada e pode ser executada sem depender diretamente dos outros cenários.

---

## Objetivo Geral

Construir aplicações simples que combinem:

- leitura ou upload de imagens;
- modelos pré-treinados de visão computacional;
- geração ou comparação de texto;
- saída clara para demonstração.

Os três cenários são:

1. **Análise Inteligente de Imagens com Geração de Texto**
2. **Busca Semântica Multimodal — Imagem ↔ Texto**
3. **Assistente Visual Inteligente — Imagem + Pergunta**

---

## Alinhamento com o Enunciado da Atividade

O arquivo da dinâmica define três entregas práticas. A implementação deste repositório deve seguir exatamente esses pontos antes de qualquer melhoria opcional.

| Cenário | O que construir | Entregável obrigatório |
|---|---|---|
| 1 — Análise Inteligente de Imagens com Geração de Texto | Carregar uma imagem local ou dataset simples, extrair informações visuais com modelo pré-treinado e gerar uma descrição textual automática | Script Python funcional e output textual gerado a partir da imagem |
| 2 — Busca Semântica Multimodal | Gerar embeddings de imagens, gerar embedding de uma frase digitada, calcular similaridade semântica e retornar o melhor resultado | Código que recebe um texto e retorna a imagem mais relacionada |
| 3 — Assistente Visual Inteligente | Receber imagem + pergunta em linguagem natural e gerar uma resposta baseada no conteúdo visual | Função que recebe imagem + pergunta e retorna uma resposta automática |

Critérios de avaliação destacados no enunciado:

- uso correto de modelo pré-treinado;
- integração entre imagem e IA generativa;
- clareza do output;
- funcionamento prático.

---

## Estratégia de Implementação Deste Repositório

A implementação será feita cenário por cenário, mantendo cada solução separada em uma pasta própria. A prioridade é cumprir primeiro o entregável mínimo do enunciado, e só depois adicionar melhorias quando elas ajudarem a apresentação.

Decisões principais:

- usar Python com execução via terminal;
- rodar em CPU, considerando uma máquina com 16 GB de RAM;
- usar modelos pré-treinados baixados do Hugging Face na primeira execução;
- manter a interface simples com `input()` quando o cenário pedir texto ou pergunta digitada;
- não salvar outputs em arquivo inicialmente, pois o enunciado pede output textual demonstrável;
- deixar mensagens, README e explicações em português;
- usar tradução auxiliar quando o modelo principal responder melhor em inglês.

Modelos planejados:

| Cenário | Modelo principal | Justificativa |
|---|---|---|
| 1 | `Salesforce/blip-image-captioning-base` | BLIP é adequado para gerar legenda/descrição textual a partir de imagem |
| 2 | `openai/clip-vit-base-patch32` | CLIP coloca texto e imagem no mesmo espaço vetorial, permitindo busca por similaridade |
| 3 | `dandelin/vilt-b32-finetuned-vqa` | ViLT é um modelo pré-treinado de Visual Question Answering para imagem + pergunta |

Sobre português:

- o output apresentado ao usuário será em português sempre que possível;
- se o modelo gerar descrição ou resposta em inglês, a implementação poderá usar uma função auxiliar de tradução;
- a tradução deve ser tratada como camada de apresentação, sem alterar a tarefa principal do modelo de visão;
- se a tradução automática deixar a execução pesada, o script pode exibir também o texto original em inglês para transparência.

---

## Pré-requisitos

Antes de iniciar, instale:

- Python 3.10 ou superior;
- VS Code;
- extensão Python no VS Code;
- Git, opcional;
- conexão com internet para baixar modelos do Hugging Face.

---

## Estrutura Recomendada do Projeto

Como esta pasta será transformada em um repositório no GitHub, a estrutura recomendada será separada por cenário:

```text
generative-ai-vision-practices/
│
├── README_IA_GEN_Visao_Computacional.md
├── .gitignore
│
├── cenario_1_analise_inteligente_imagens/
│   ├── README.md
│   ├── requirements.txt
│   ├── data/
│   │   └── imagens/
│   └── cenario_1_descricao_imagem.py
│
├── cenario_2_busca_semantica_multimodal/
│   ├── README.md
│   ├── requirements.txt
│   ├── data/
│   │   └── imagens/
│   └── cenario_2_busca_semantica.py
│
└── cenario_3_assistente_visual_inteligente/
    ├── README.md
    ├── requirements.txt
    ├── data/
    │   └── imagens/
    └── cenario_3_assistente_visual.py
```

Cada cenário terá seu próprio `requirements.txt` para facilitar a instalação apenas do que for necessário naquele exercício. Se depois for útil simplificar a demonstração, poderemos criar também um `requirements.txt` na raiz com todas as dependências.

---

## Criando o Ambiente Virtual

No terminal do VS Code, dentro da pasta do cenário que será implementado:

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Depois, atualize o `pip`:

```bash
python -m pip install --upgrade pip
```

---

## Arquivo `requirements.txt`

Cada cenário terá seu próprio `requirements.txt`. As dependências abaixo representam o conjunto geral usado na atividade:

```txt
torch
torchvision
transformers
pillow
numpy
scikit-learn
sentencepiece
sacremoses
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

> Observação: o primeiro carregamento dos modelos pode demorar, pois os pesos serão baixados automaticamente.

Dependências por cenário:

| Cenário | Dependências principais |
|---|---|
| 1 | `torch`, `transformers`, `pillow`, `sentencepiece`, `sacremoses` |
| 2 | `torch`, `transformers`, `pillow`, `numpy`, `scikit-learn`, `sentencepiece`, `sacremoses` |
| 3 | `torch`, `transformers`, `pillow`, `sentencepiece`, `sacremoses` |

`opencv-python` não será usado inicialmente, porque a leitura das imagens pode ser feita com `PIL`, que é suficiente para os modelos escolhidos. Ele pode ser adicionado depois se houver necessidade de exibir ou manipular imagens.

---

# Cenário 1 — Análise Inteligente de Imagens com Geração de Texto

## 1. Objetivo

Criar um script Python que:

1. carrega uma imagem local;
2. usa um modelo pré-treinado;
3. gera uma descrição textual automática da imagem;
4. opcionalmente exibe insights adicionais sobre a cena.

Neste repositório, este cenário será implementado primeiro e ficará isolado na pasta:

```text
cenario_1_analise_inteligente_imagens/
```

Este é o cenário mais direto para entregar rapidamente, pois o fluxo é simples:

```text
Imagem → Modelo BLIP → Descrição textual
```

---

## 2. Modelo Recomendado

Use o modelo **BLIP** da Salesforce:

```text
Salesforce/blip-image-captioning-base
```

Ele é adequado para gerar legendas automáticas a partir de imagens.

---

## 3. Arquivo sugerido

Crie o arquivo:

```text
cenario_1_analise_inteligente_imagens/cenario_1_descricao_imagem.py
```

Também será criado um `README.md` dentro da pasta do cenário, com:

- objetivo do cenário;
- modelo utilizado;
- instruções de instalação;
- comando de execução;
- exemplo de output textual.

O entregável obrigatório do enunciado será atendido pelo script funcional e pelo texto impresso no terminal.

---

## 4. Código-base

```python
from PIL import Image
from transformers import BlipProcessor, BlipForConditionalGeneration


def carregar_modelo():
    modelo_nome = "Salesforce/blip-image-captioning-base"

    processor = BlipProcessor.from_pretrained(modelo_nome)
    model = BlipForConditionalGeneration.from_pretrained(modelo_nome)

    return processor, model


def gerar_descricao(caminho_imagem: str) -> str:
    processor, model = carregar_modelo()

    imagem = Image.open(caminho_imagem).convert("RGB")

    inputs = processor(imagem, return_tensors="pt")
    output = model.generate(**inputs, max_new_tokens=50)

    descricao = processor.decode(output[0], skip_special_tokens=True)

    return descricao


def gerar_insights(descricao: str) -> dict:
    return {
        "descricao_gerada": descricao,
        "possivel_contexto": "A imagem parece representar uma cena ou objeto identificado pelo modelo.",
        "elementos_principais": descricao,
    }


if __name__ == "__main__":
    caminho = "data/imagens/exemplo_1.jpg"

    descricao = gerar_descricao(caminho)
    insights = gerar_insights(descricao)

    print("Descrição automática:")
    print(insights["descricao_gerada"])

    print("\nPossível contexto da cena:")
    print(insights["possivel_contexto"])

    print("\nElementos principais detectados:")
    print(insights["elementos_principais"])
```

Na implementação final deste repositório, o script deve aceitar o caminho da imagem via `input()`. Isso evita deixar o caminho fixo no código e facilita a demonstração com qualquer imagem adicionada posteriormente em `data/imagens/`.

Também será considerada uma função auxiliar para tradução da descrição para português. Como o BLIP normalmente gera legendas em inglês, o output pode exibir:

```text
Descrição original:
a dog sitting on a couch in a living room

Descrição em português:
um cachorro sentado em um sofá em uma sala de estar
```

---

## 5. Como executar

Coloque uma imagem em:

```text
cenario_1_analise_inteligente_imagens/data/imagens/exemplo_1.jpg
```

Execute:

```bash
cd cenario_1_analise_inteligente_imagens
python cenario_1_descricao_imagem.py
```

---

## 6. Saída esperada

Exemplo de saída:

```text
Descrição automática:
a dog sitting on a couch in a living room

Possível contexto da cena:
A imagem parece representar uma cena ou objeto identificado pelo modelo.

Elementos principais detectados:
a dog sitting on a couch in a living room
```

---

## 7. Melhorias opcionais

Você pode melhorar o cenário adicionando:

- tradução da descrição para português;
- salvamento do resultado em `outputs/resultados.txt`;
- interface simples com `input()` para o usuário informar o caminho da imagem;
- exibição da imagem com OpenCV ou PIL;
- tratamento de erro caso a imagem não exista.

---

## 8. Critérios atendidos

Este cenário atende:

- uso correto de modelo pré-treinado;
- integração imagem + IA generativa;
- clareza no output;
- funcionamento prático.

Escopo final para implementação:

- entrada: caminho local de uma imagem;
- processamento: BLIP gera uma descrição textual;
- saída obrigatória: descrição textual da imagem;
- saída complementar: descrição traduzida e insights simples, se a tradução estiver viável no ambiente.

---

# Cenário 2 — Busca Semântica Multimodal — Imagem ↔ Texto

## 1. Objetivo

Criar um sistema que:

1. carrega um conjunto pequeno de imagens;
2. gera embeddings das imagens;
3. recebe uma frase digitada pelo usuário;
4. gera embedding do texto;
5. compara texto e imagens;
6. retorna a imagem mais semanticamente relacionada.

Neste repositório, este cenário ficará isolado na pasta:

```text
cenario_2_busca_semantica_multimodal/
```

O retorno será limitado ao que o enunciado pede:

- a imagem mais próxima semanticamente;
- o score de similaridade.

Fluxo:

```text
Texto do usuário → Embedding CLIP
Imagens → Embeddings CLIP
Comparação por similaridade → Melhor imagem
```

---

## 2. Modelo Recomendado

Use o modelo **CLIP** via `transformers`:

```text
openai/clip-vit-base-patch32
```

O CLIP foi treinado para aproximar imagens e textos no mesmo espaço vetorial.

---

## 3. Arquivo sugerido

Crie o arquivo:

```text
cenario_2_busca_semantica_multimodal/cenario_2_busca_semantica.py
```

Também será criado um `README.md` dentro da pasta do cenário, com:

- objetivo do cenário;
- explicação curta sobre embeddings multimodais;
- modelo utilizado;
- instruções de instalação;
- comando de execução;
- exemplo de consulta e output.

---

## 4. Preparação das imagens

Coloque algumas imagens na pasta:

```text
cenario_2_busca_semantica_multimodal/data/imagens/
```

Exemplo:

```text
cenario_2_busca_semantica_multimodal/data/imagens/cachorro.jpg
cenario_2_busca_semantica_multimodal/data/imagens/carro.jpg
cenario_2_busca_semantica_multimodal/data/imagens/praia.jpg
cenario_2_busca_semantica_multimodal/data/imagens/sala.jpg
```

---

## 5. Código-base

```python
import os
import numpy as np
from PIL import Image
from sklearn.metrics.pairwise import cosine_similarity
from transformers import CLIPProcessor, CLIPModel


def carregar_modelo():
    modelo_nome = "openai/clip-vit-base-patch32"

    model = CLIPModel.from_pretrained(modelo_nome)
    processor = CLIPProcessor.from_pretrained(modelo_nome)

    return model, processor


def listar_imagens(pasta: str):
    extensoes_validas = (".jpg", ".jpeg", ".png", ".webp")

    imagens = [
        os.path.join(pasta, arquivo)
        for arquivo in os.listdir(pasta)
        if arquivo.lower().endswith(extensoes_validas)
    ]

    return imagens


def gerar_embeddings_imagens(model, processor, caminhos_imagens):
    imagens = [Image.open(caminho).convert("RGB") for caminho in caminhos_imagens]

    inputs = processor(images=imagens, return_tensors="pt", padding=True)
    outputs = model.get_image_features(**inputs)

    embeddings = outputs.detach().numpy()

    return embeddings


def gerar_embedding_texto(model, processor, texto: str):
    inputs = processor(text=[texto], return_tensors="pt", padding=True)
    outputs = model.get_text_features(**inputs)

    embedding = outputs.detach().numpy()

    return embedding


def buscar_imagem_mais_proxima(texto: str, pasta_imagens: str):
    model, processor = carregar_modelo()

    caminhos_imagens = listar_imagens(pasta_imagens)

    if not caminhos_imagens:
        raise FileNotFoundError("Nenhuma imagem encontrada na pasta informada.")

    embeddings_imagens = gerar_embeddings_imagens(model, processor, caminhos_imagens)
    embedding_texto = gerar_embedding_texto(model, processor, texto)

    similaridades = cosine_similarity(embedding_texto, embeddings_imagens)[0]

    indice_melhor = int(np.argmax(similaridades))
    melhor_imagem = caminhos_imagens[indice_melhor]
    melhor_score = float(similaridades[indice_melhor])

    return melhor_imagem, melhor_score


if __name__ == "__main__":
    pasta = "data/imagens"

    consulta = input("Digite uma descrição para buscar a imagem: ")

    imagem, score = buscar_imagem_mais_proxima(consulta, pasta)

    print("\nImagem mais relacionada:")
    print(imagem)

    print("\nScore de similaridade:")
    print(round(score, 4))
```

Na implementação final deste repositório, a consulta será digitada livremente pelo usuário no terminal.

Como o CLIP costuma ter melhor desempenho com texto em inglês, a implementação poderá traduzir internamente a consulta em português antes de gerar o embedding textual. O output para o usuário continuará em português e deve mostrar apenas o resultado exigido:

```text
Imagem mais próxima semanticamente:
data/imagens/praia.jpg

Score de similaridade:
0.3125
```

---

## 6. Como executar

```bash
cd cenario_2_busca_semantica_multimodal
python cenario_2_busca_semantica.py
```

Exemplo de entrada:

```text
Digite uma descrição para buscar a imagem: uma praia com céu azul
```

Exemplo de saída:

```text
Imagem mais relacionada:
data/imagens/praia.jpg

Score de similaridade:
0.3125
```

---

## 7. Melhorias opcionais

Você pode adicionar:

- ranking das 3 imagens mais próximas;
- exibição da imagem retornada;
- normalização dos embeddings;
- salvamento do resultado em arquivo;
- interface simples com Streamlit;
- suporte a mais formatos de imagem.

Para manter alinhamento com a dinâmica, essas melhorias não serão implementadas inicialmente. O Cenário 2 deve retornar somente a imagem mais relacionada e o score.

---

## 8. Critérios atendidos

Este cenário atende:

- geração de embeddings de imagens;
- geração de embedding textual;
- cálculo de similaridade semântica;
- retorno da imagem mais relevante;
- aplicação prática de busca multimodal.

Escopo final para implementação:

- entrada: texto digitado pelo usuário;
- base visual: conjunto pequeno de imagens em `data/imagens/`;
- processamento: embeddings de imagem e texto com CLIP;
- comparação: similaridade de cosseno;
- saída obrigatória: caminho da imagem mais próxima semanticamente e score de similaridade.

---

# Cenário 3 — Assistente Visual Inteligente — Imagem + Pergunta

## 1. Objetivo

Criar uma função que:

1. recebe uma imagem;
2. recebe uma pergunta em linguagem natural;
3. usa um modelo pré-treinado de Visual Question Answering;
4. gera uma resposta baseada no conteúdo visual.

Neste repositório, este cenário ficará isolado na pasta:

```text
cenario_3_assistente_visual_inteligente/
```

Fluxo:

```text
Imagem + Pergunta → Modelo VQA → Resposta
```

Exemplo:

```text
Imagem: sala de aula
Pergunta: Quantas pessoas aparecem na imagem?
Resposta: duas pessoas
```

---

## 2. Modelo Recomendado

Use um modelo VQA disponível no Hugging Face, por exemplo:

```text
dandelin/vilt-b32-finetuned-vqa
```

Esse modelo é adequado para perguntas simples sobre imagens.

---

## 3. Arquivo sugerido

Crie o arquivo:

```text
cenario_3_assistente_visual_inteligente/cenario_3_assistente_visual.py
```

Também será criado um `README.md` dentro da pasta do cenário, com:

- objetivo do cenário;
- explicação curta sobre VQA;
- modelo utilizado;
- instruções de instalação;
- comando de execução;
- exemplo de pergunta e resposta.

---

## 4. Código-base

```python
from PIL import Image
from transformers import ViltProcessor, ViltForQuestionAnswering
import torch


def carregar_modelo():
    modelo_nome = "dandelin/vilt-b32-finetuned-vqa"

    processor = ViltProcessor.from_pretrained(modelo_nome)
    model = ViltForQuestionAnswering.from_pretrained(modelo_nome)

    return processor, model


def responder_pergunta(caminho_imagem: str, pergunta: str) -> str:
    processor, model = carregar_modelo()

    imagem = Image.open(caminho_imagem).convert("RGB")

    encoding = processor(imagem, pergunta, return_tensors="pt")

    outputs = model(**encoding)
    logits = outputs.logits

    indice_resposta = logits.argmax(-1).item()
    resposta = model.config.id2label[indice_resposta]

    return resposta


def melhorar_resposta(pergunta: str, resposta: str) -> str:
    return (
        f"Pergunta: {pergunta}\n"
        f"Resposta gerada pelo modelo: {resposta}\n"
        f"Interpretação: Com base nos elementos visuais identificados na imagem, "
        f"a resposta mais provável é '{resposta}'."
    )


if __name__ == "__main__":
    caminho = "data/imagens/exemplo_1.jpg"

    pergunta = input("Digite sua pergunta sobre a imagem: ")

    resposta = responder_pergunta(caminho, pergunta)
    resposta_final = melhorar_resposta(pergunta, resposta)

    print("\nResposta do assistente visual:")
    print(resposta_final)
```

Na implementação final deste repositório, o caminho da imagem e a pergunta serão digitados livremente pelo usuário. Isso atende diretamente ao enunciado: função que recebe imagem + pergunta e gera resposta automaticamente.

Como o modelo VQA recomendado costuma operar melhor com perguntas em inglês, a implementação poderá traduzir a pergunta internamente antes de enviá-la ao modelo e depois apresentar a resposta em português. A resposta final deve ficar clara para demonstração:

```text
Pergunta:
Quantas pessoas aparecem na imagem?

Resposta gerada:
2

Interpretação:
Com base no conteúdo visual analisado, a resposta mais provável é 2.
```

---

## 5. Como executar

Coloque uma imagem em:

```text
cenario_3_assistente_visual_inteligente/data/imagens/exemplo_1.jpg
```

Execute:

```bash
cd cenario_3_assistente_visual_inteligente
python cenario_3_assistente_visual.py
```

Exemplo de pergunta:

```text
Quantas pessoas aparecem na imagem?
```

Exemplo de saída:

```text
Resposta do assistente visual:
Pergunta: Quantas pessoas aparecem na imagem?
Resposta gerada pelo modelo: 2
Interpretação: Com base nos elementos visuais identificados na imagem, a resposta mais provável é '2'.
```

---

## 6. Melhorias opcionais

Você pode melhorar adicionando:

- tradução automática da resposta;
- perguntas pré-definidas;
- validação de caminho de imagem;
- tratamento para imagens inválidas;
- integração com um LLM para explicar melhor a resposta;
- interface via terminal ou Streamlit.

Para manter a implementação leve em CPU, a primeira versão não usará uma API externa nem um LLM pesado adicional. A etapa de "melhorar a resposta" será feita com uma função textual simples que organiza a pergunta, a resposta do modelo e uma interpretação curta.

---

## 7. Critérios atendidos

Este cenário atende:

- upload ou leitura de imagem;
- uso de modelo VQA pré-treinado;
- integração entre imagem e pergunta;
- geração automática de resposta;
- saída clara e demonstrável.

Escopo final para implementação:

- entrada: caminho local da imagem;
- entrada: pergunta digitada livremente;
- processamento: modelo VQA pré-treinado;
- saída obrigatória: resposta textual automática;
- saída complementar: interpretação curta em português para melhorar a clareza do output.

---

# Sugestão de Planejamento para Execução em 1 Hora

## Primeiros 10 minutos — Entendimento

Como a implementação será feita cenário por cenário, a ordem prática deste repositório será:

1. iniciar pelo Cenário 1;
2. validar o ambiente do Cenário 1;
3. executar com uma imagem local adicionada depois em `data/imagens/`;
4. revisar o output textual;
5. só então avançar para o Cenário 2;
6. por último, implementar o Cenário 3.

---

## Próximos 15 minutos — Setup

Checklist:

- criar a pasta do cenário atual;
- criar `README.md` do cenário;
- criar `requirements.txt` do cenário;
- criar ambiente virtual dentro da pasta do cenário;
- instalar dependências;
- criar pasta `data/imagens`;
- criar script Python principal.

---

## Próximos 20 minutos — Implementação principal

Ordem recomendada:

1. implementar `cenario_1_analise_inteligente_imagens/`;
2. testar com uma imagem;
3. implementar `cenario_2_busca_semantica_multimodal/`;
4. testar com pelo menos 3 imagens;
5. implementar `cenario_3_assistente_visual_inteligente/`.

---

## Próximos 10 minutos — Testes

Teste cada script com:

- imagem válida;
- caminho incorreto;
- perguntas simples;
- frases de busca fáceis de validar.

Exemplos:

```text
uma pessoa em uma sala
um cachorro sentado
um carro na rua
quantas pessoas aparecem?
qual é a cor do objeto?
```

---

## Últimos 5 minutos — Demonstração

Prepare uma demonstração curta:

1. mostre a estrutura do projeto;
2. entre na pasta do cenário;
3. ative o ambiente virtual;
4. execute o script principal;
5. mostre o output textual gerado;
6. destaque o uso do modelo pré-treinado.

---

# Estratégia Recomendada para a Atividade

Este repositório seguirá uma implementação incremental:

1. **Cenário 1 completo**: script funcional que recebe uma imagem e gera descrição textual;
2. **Cenário 2 funcional**: script que recebe texto e retorna imagem mais relacionada + score;
3. **Cenário 3 funcional**: script/função que recebe imagem + pergunta e retorna resposta textual.

Ordem técnica escolhida:

```text
1. BLIP para captioning
2. CLIP para busca multimodal
3. ViLT para VQA
```

Essa ordem acompanha a complexidade dos cenários: primeiro descrição de imagem, depois comparação imagem-texto, por fim pergunta e resposta visual.

---

# Possível `.gitignore`

Crie um arquivo `.gitignore`:

```gitignore
.venv/
__pycache__/
*.pyc
.DS_Store
.cache/
```

Como os outputs não serão salvos inicialmente em arquivo, `outputs/` não precisa ser criado na primeira versão.

---

# Boas Práticas no VS Code

## 1. Selecione o interpretador correto

No VS Code:

1. pressione `Ctrl + Shift + P`;
2. procure por `Python: Select Interpreter`;
3. selecione o Python dentro da pasta `.venv`.

---

## 2. Use o terminal integrado

Abra com:

```text
Ctrl + `
```

Execute os scripts diretamente no terminal.

---

## 3. Confirme se o ambiente está ativo

O terminal deve mostrar algo parecido com:

```text
(.venv)
```

---

## 4. Teste aos poucos

Não implemente tudo de uma vez.

Ordem recomendada:

1. testar importações;
2. carregar modelo;
3. abrir imagem;
4. gerar resposta;
5. formatar output.

---

# Problemas Comuns e Soluções

## Erro: `ModuleNotFoundError`

Exemplo:

```text
ModuleNotFoundError: No module named 'transformers'
```

Solução:

```bash
pip install -r requirements.txt
```

Confirme também se o ambiente virtual está ativo.

---

## Erro ao abrir imagem

Exemplo:

```text
FileNotFoundError
```

Solução:

- confira se a imagem está na pasta correta;
- confira o nome do arquivo;
- evite acentos ou espaços no nome da imagem.

---

## Modelo demora para carregar

Isso é normal na primeira execução.

Os modelos são baixados do Hugging Face e ficam armazenados em cache.

---

## Computador sem GPU

Os exemplos funcionam em CPU, mas podem ser mais lentos.

Para a atividade, uma execução em CPU é suficiente.

---

## Problemas com versão do Python

Use Python 3.10 ou superior.

Verifique com:

```bash
python --version
```

---

# Entregáveis

Ao final, entregue:

- uma pasta por cenário;
- `README.md` curto dentro de cada cenário;
- `requirements.txt` de cada cenário;
- script Python funcional de cada cenário;
- output textual no terminal;
- breve explicação do modelo usado.

---

# Resumo Final dos Cenários

| Cenário | Entrada | Modelo | Saída |
|---|---|---|---|
| 1 — Descrição de imagem | Imagem | BLIP | Texto descritivo |
| 2 — Busca multimodal | Texto + imagens | CLIP | Imagem mais relacionada + score |
| 3 — Assistente visual | Imagem + pergunta | ViLT/VQA | Resposta textual |

---

# Comandos principais

Cenário 1:

```bash
cd cenario_1_analise_inteligente_imagens
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python cenario_1_descricao_imagem.py
```

Cenário 2:

```bash
cd cenario_2_busca_semantica_multimodal
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python cenario_2_busca_semantica.py
```

Cenário 3:

```bash
cd cenario_3_assistente_visual_inteligente
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python cenario_3_assistente_visual.py
```

---

# Observação sobre uso com agente no VS Code

Como este projeto será construído com apoio de um agente integrado ao VS Code, uma boa sequência de prompts é:

```text
Implemente o Cenário 1 na pasta cenario_1_analise_inteligente_imagens.
```

```text
Crie o README.md, requirements.txt e script funcional do Cenário 1.
```

```text
Implemente o Cenário 2 na pasta cenario_2_busca_semantica_multimodal.
```

```text
O Cenário 2 deve retornar apenas a imagem mais próxima semanticamente e o score de similaridade.
```

```text
Implemente o Cenário 3 na pasta cenario_3_assistente_visual_inteligente.
```

```text
O Cenário 3 deve receber caminho da imagem e pergunta digitada livremente pelo usuário.
```

```text
Revise os READMEs dos cenários para garantir que cada entregável do enunciado esteja explícito.
```

---

# Conclusão

Este projeto demonstra, de forma prática, como modelos pré-treinados podem ser aplicados a tarefas de visão computacional com IA generativa.

A entrega pode ser simples, desde que seja funcional, clara e demonstrável.
