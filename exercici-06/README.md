# Exercici 6: num_predict i tokens

**Objectiu:** entendre que el model compta en **tokens**, no en paraules, i que podem limitar la longitud de la resposta.

**Predicció (abans de començar):** si limiteu la resposta a 20 tokens, el model farà una resposta més curta o quedarà tallada?

**La vostra predicció:**

1. **Actualitzeu `lab.py`:** afegiu l'opció `--num_predict` (va dins d'`options` i només s'ha d'enviar si s'indica) i feu que, després de cada resposta, l'script imprimeixi el nombre de tokens generats (el camp `eval_count` de la resposta d'Ollama). **Comproveu** que el valor surt després de cada resposta: `python lab.py "Hola" --vegades 1 --temperature 0 --seed 1 --num_predict 10` ha de mostrar `seed` i `num_predict` entre les opcions i, després de la resposta, els tokens generats.
2. Feu aquest prompt amb temperatura 0 i tres límits de tokens diferents: 20, 200 i sense límit (`-1`):

   ```powershell
   $prompt = "Explica què és una xarxa neuronal."
   python lab.py $prompt --vegades 1 --temperature 0 --num_predict 20
   python lab.py $prompt --vegades 1 --temperature 0 --num_predict 200
   python lab.py $prompt --vegades 1 --temperature 0 --num_predict -1
   ```

3. A cada resposta, compareu el nombre de tokens generats (`eval_count`) amb el nombre de paraules de la resposta.

## Preguntes

1. Què passa amb la resposta quan `num_predict` és 20?

   **Resposta:**
   Que nomes imprimeix poques paraules ja que te com a limit 20tokens i la resposta es talla de manera rapida, pot ser que et deixi fins i tot a la meitat de una frase o una paraula perque ha arribat al limit. En aquest cas nomes fa una petita introducció pero no li ha donat temps de explicar res. 

2. Compareu el començament de la resposta amb `num_predict` 200 i sense límit. El model «sap» que té un límit o simplement es talla? Com aconseguiríeu una resposta curta però completa?

   **Resposta:**
   El començament es exactament el mateix, jo crec que no sap que te aquest limit i per aixo et pot deixar a la meitat d'una explicació o paraula. Ens asegurariem d'una resposta curta i completa cambiant el prompt que enviem, aixi el model pot planificar la resposta.

3. El valor d'`eval_count` coincideix amb el nombre de paraules? Per què creieu que no?

   **Resposta:**
   No, perque el model no treballa amb paraules com a tal sino amb tokens, que son parts de text. Una paraula llarga es pot dividir en diferents tokens igual que els espais o els signes de puntuació. 

4. En quin cas us interessaria limitar els tokens d'una resposta (cost, temps, interfície)?

   **Resposta:**
   Si es paga per tokens, ja que les respostes llargues serán mes cares. En temps: perque generar mes tokens triga mes temps. En interficie: quan tenim poc espai.

