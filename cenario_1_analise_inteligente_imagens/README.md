# Cenario 1 - Analise Inteligente de Imagens com Geracao de Texto

Este cenario implementa a primeira parte da atividade **Praticas com IA Generativa - Visao Computacional**.

## Objetivo

Construir um script Python funcional que:

1. recebe o caminho de uma imagem local;
2. carrega a imagem com `PIL`;
3. usa um modelo pre-treinado de visao computacional;
4. gera uma descricao textual automatica da imagem;
5. imprime o output textual no terminal.

## Entregavel da atividade

Conforme o enunciado:

- script Python funcional;
- output textual gerado a partir da imagem.

## Modelo utilizado

Modelo principal:

```text
Salesforce/blip-image-captioning-base
```

O BLIP e adequado para gerar legendas automaticas a partir de imagens.

Modelo auxiliar de traducao:

```text
Helsinki-NLP/opus-mt-en-ROMANCE
```

O BLIP costuma gerar descricoes em ingles. Por isso, o script tenta traduzir a descricao para portugues. Se a traducao nao estiver disponivel, o script mantem a descricao original em ingles e continua funcionando.

A traducao e feita diretamente com `MarianMTModel` e `MarianTokenizer`, sem depender da task `translation` do `pipeline`.

## Estrutura

```text
cenario_1_analise_inteligente_imagens/
├── README.md
├── requirements.txt
├── data/
│   └── imagens/
└── cenario_1_descricao_imagem.py
```

## Como executar

Crie e ative o ambiente virtual:

```bash
python -m venv .venv
source .venv/bin/activate
```

Instale as dependencias:

```bash
pip install -r requirements.txt
```

Coloque uma imagem em:

```text
data/imagens/
```

Execute:

```bash
python cenario_1_descricao_imagem.py
```

Quando o terminal pedir, informe o caminho da imagem. Exemplo:

```text
data/imagens/exemplo_1.jpg
```

Tambem e possivel passar o caminho diretamente pelo terminal:

```bash
python cenario_1_descricao_imagem.py data/imagens/exemplo_1.jpg
```

Para executar sem tentar traduzir a descricao para portugues:

```bash
python cenario_1_descricao_imagem.py data/imagens/exemplo_1.jpg --sem-traducao
```

## Saida esperada

Exemplo:

```text
Cenario 1 - Analise Inteligente de Imagens com Geracao de Texto
Modelo de descricao: Salesforce/blip-image-captioning-base

Digite o caminho da imagem: data/imagens/exemplo_1.jpg

Carregando modelo de descricao...
Gerando descricao textual da imagem...
Traduzindo descricao para portugues...

Descricao da imagem:
um cachorro sentado em um sofa em uma sala de estar

Possivel contexto da cena:
A cena analisada mostra um cachorro sentado em um sofa em uma sala de estar. Essa interpretacao foi gerada automaticamente a partir dos elementos visuais da imagem.

Elementos principais detectados:
um cachorro sentado em um sofa em uma sala de estar
```

## Observacoes

- A primeira execucao pode demorar porque os modelos sao baixados do Hugging Face.
- O projeto foi pensado para funcionar em CPU.
- As mensagens do terminal estao em portugues para facilitar a demonstracao.
