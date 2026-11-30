import argparse
import sys
import ollama

def main():
    parser = argparse.ArgumentParser(description="Genera text amb Gemma3:4b.")
    parser.add_argument("prompt", help="El prompt a generar.")
    parser.add_argument("--vegades", type=int, default=5, help="El nombre de vegades a generar el prompt.")
    parser.add_argument("--temperature", type=float, default=1.0, help="La temperatura per a la generació (0.0 - 1.0).")
    parser.add_argument("--seed", type=int, default=None, help="Una sement per a la generació aleatòria.")
    parser.add_argument("--top_k", type=int, default=None, help="Valorem les 'k' paraules més probables.")
    parser.add_argument("--top_p", type=float, default=None, help="Valorem les paraules fins a una probabilitat acumulada de 'p'.")


    # Sense arguments: mostrar l'ajuda i sortir sense error
    if len(sys.argv) < 2:
        parser.print_help()
        sys.exit(0)

    args = parser.parse_args()

    print(f"Prompt: {args.prompt}")
    print(f"vegades: {args.vegades}")
    print(f"temperature: {args.temperature}")
    if args.seed is not None:
        print(f"seed: {args.seed}")
    if args.top_k is not None:
        print(f"top_k: {args.top_k}")
    if args.top_p is not None:
        print(f"top_p: {args.top_p}")
    print()

    for i in range(args.vegades):
        if args.seed is not None:
            r = ollama.generate(
                model="gemma3:4b",
                prompt=args.prompt,
                options={"temperature": args.temperature, "seed": args.seed}
            )
        else:
            r = ollama.generate(
                model="gemma3:4b",
                prompt=args.prompt,
                options={"temperature": args.temperature}
            )
        print(f"{i+1}. {r['response'].strip()}")

if __name__ == "__main__":
    main()