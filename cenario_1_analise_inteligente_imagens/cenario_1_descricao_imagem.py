import argparse
from pathlib import Path

import torch
from PIL import Image
from transformers import (
    BlipForConditionalGeneration,
    BlipProcessor,
    MarianMTModel,
    MarianTokenizer,
)


MODELO_DESCRICAO = "Salesforce/blip-image-captioning-base"
MODELO_TRADUCAO = "Helsinki-NLP/opus-mt-en-ROMANCE"


def carregar_modelo_descricao():
    processor = BlipProcessor.from_pretrained(MODELO_DESCRICAO)
    model = BlipForConditionalGeneration.from_pretrained(MODELO_DESCRICAO)
    model.eval()
    return processor, model


def carregar_tradutor():
    tokenizer = MarianTokenizer.from_pretrained(MODELO_TRADUCAO)
    model = MarianMTModel.from_pretrained(MODELO_TRADUCAO)
    model.eval()
    return tokenizer, model


def abrir_imagem(caminho_imagem: str) -> Image.Image:
    caminho = Path(caminho_imagem).expanduser()

    if not caminho.exists():
        raise FileNotFoundError(f"Imagem nao encontrada: {caminho}")

    if not caminho.is_file():
        raise ValueError(f"O caminho informado nao e um arquivo: {caminho}")

    return Image.open(caminho).convert("RGB")


def gerar_descricao(caminho_imagem: str, processor, model) -> str:
    imagem = abrir_imagem(caminho_imagem)
    inputs = processor(imagem, return_tensors="pt")

    with torch.no_grad():
        output = model.generate(**inputs, max_new_tokens=50)

    return processor.decode(output[0], skip_special_tokens=True)


def traduzir_para_portugues(texto: str, tradutor) -> str:
    tokenizer, model = tradutor
    texto_com_destino = f">>pt<< {texto}"
    inputs = tokenizer(texto_com_destino, return_tensors="pt", padding=True)

    with torch.no_grad():
        output = model.generate(**inputs)

    return tokenizer.decode(output[0], skip_special_tokens=True)


def gerar_insights(descricao_portugues: str) -> dict[str, str]:
    return {
        "possivel_contexto": (
            f"A cena analisada mostra {descricao_portugues}. Essa interpretacao "
            "foi gerada automaticamente a partir dos elementos visuais da imagem."
        ),
        "elementos_principais": descricao_portugues,
    }


def obter_argumentos() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Gera uma descricao textual automatica para uma imagem local."
    )
    parser.add_argument(
        "imagem",
        nargs="?",
        help="Caminho da imagem local. Exemplo: data/imagens/exemplo_1.jpg",
    )
    parser.add_argument(
        "--sem-traducao",
        action="store_true",
        help="Nao tenta traduzir a descricao gerada para portugues.",
    )
    return parser.parse_args()


def obter_caminho_imagem(caminho_argumento: str | None) -> str:
    caminho = caminho_argumento or input("Digite o caminho da imagem: ").strip()

    if not caminho:
        raise ValueError("Nenhum caminho de imagem foi informado.")

    return caminho


def main() -> None:
    print("Cenario 1 - Analise Inteligente de Imagens com Geracao de Texto")
    print("Modelo de descricao:", MODELO_DESCRICAO)
    print()

    argumentos = obter_argumentos()
    caminho_imagem = obter_caminho_imagem(argumentos.imagem)

    print("\nCarregando modelo de descricao...")
    processor, model = carregar_modelo_descricao()

    print("Gerando descricao textual da imagem...")
    descricao_original = gerar_descricao(caminho_imagem, processor, model)

    descricao_portugues = descricao_original
    traducao_disponivel = True

    if argumentos.sem_traducao:
        traducao_disponivel = False
    else:
        try:
            print("Traduzindo descricao para portugues...")
            tradutor = carregar_tradutor()
            descricao_portugues = traduzir_para_portugues(descricao_original, tradutor)
        except Exception as erro:
            traducao_disponivel = False
            print(f"Traducao indisponivel. Mantendo descricao original. Motivo: {erro}")

    insights = gerar_insights(descricao_portugues)

    print("\nDescricao da imagem:")
    print(descricao_portugues)

    print("\nPossivel contexto da cena:")
    print(insights["possivel_contexto"])

    print("\nElementos principais detectados:")
    print(insights["elementos_principais"])


if __name__ == "__main__":
    main()
