import argparse
import sys
import ollama

def main():
    parser = argparse.ArgumentParser(description="Genera text amb Gemma3:4b.")
    parser.add_argument("prompt", nargs="?", default=None, help="El prompt a generar (opcional si s'usa --fitxer).")
    parser.add_argument("--fitxer", type=str, default=None, help="Fitxer de text d'on llegir el prompt.")
    parser.add_argument("--vegades", type=int, default=5, help="El nombre de vegades a generar el prompt.")
    parser.add_argument("--temperature", type=float, default=1.0, help="La temperatura per a la generació.")
    parser.add_argument("--seed", type=int, default=None, help="Una sement per a la generació aleatòria.")
    parser.add_argument("--top_k", type=int, default=None, help="Valorem les 'k' paraules més probables.")
    parser.add_argument("--top_p", type=float, default=None, help="Valorem les paraules fins a una probabilitat acumulada de 'p'.")
    parser.add_argument("--num_predict", type=int, default=None, help="Màxim de tokens a generar (-1 = sense límit).")
    parser.add_argument("--num_ctx", type=int, default=None, help="Mida de la finestra de context (en tokens).")

    # Sense arguments: mostrar l'ajuda i sortir sense error
    if len(sys.argv) < 2:
        parser.print_help()
        sys.exit(0)

    args = parser.parse_args()

    # El prompt ve del fitxer o de la línia d'ordres
    if args.fitxer is not None:
        try:
            with open(args.fitxer, "r", encoding="utf-8") as f:
                prompt = f.read()
        except FileNotFoundError:
            print(f"Error: no s'ha trobat el fitxer '{args.fitxer}'.")
            sys.exit(1)
    elif args.prompt is not None:
        prompt = args.prompt
    else:
        # Hi ha opcions però cap prompt ni fitxer
        parser.print_help()
        sys.exit(0)

    # Construïm options una sola vegada: només s'hi afegeix el que s'ha indicat
    options = {"temperature": args.temperature}
    if args.seed is not None:
        options["seed"] = args.seed
    if args.top_k is not None:
        options["top_k"] = args.top_k
    if args.top_p is not None:
        options["top_p"] = args.top_p
    if args.num_predict is not None:
        options["num_predict"] = args.num_predict
    if args.num_ctx is not None:
        options["num_ctx"] = args.num_ctx

    # Opcions utilitzades
    if args.fitxer is not None:
        print(f"fitxer: {args.fitxer}")
    else:
        print(f"Prompt: {prompt}")
    print(f"vegades: {args.vegades}")
    print(f"temperature: {args.temperature}")
    if args.seed is not None:
        print(f"seed: {args.seed}")
    if args.top_k is not None:
        print(f"top_k: {args.top_k}")
    if args.top_p is not None:
        print(f"top_p: {args.top_p}")
    if args.num_predict is not None:
        print(f"num_predict: {args.num_predict}")
    if args.num_ctx is not None:
        print(f"num_ctx: {args.num_ctx}")
    print()

    for i in range(args.vegades):
        r = ollama.generate(
            model="gemma3:4b",
            prompt=prompt,
            options=options
        )
        print(f"{i+1}. {r['response'].strip()}")
        print(f"  Tokens generats: {r.get('eval_count', 0)}")
        print(f"  Tokens del prompt: {r.get('prompt_eval_count', 0)}")

if __name__ == "__main__":
    main()