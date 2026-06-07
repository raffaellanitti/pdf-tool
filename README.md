# pdf-tool

Script Python per unire, dividere ed estrarre pagine da file PDF, direttamente dal terminale.

## Funzionalità

- unisci più PDF in uno solo
- dividi un PDF in singole pagine
- estrai pagine specifiche (es. `1-3,5,8-10`)
- visualizza le informazioni di un PDF

## Requisiti

- Python 3.10+
- pypdf

## Installazione

```bash
git clone https://github.com/raffaellanitti/pdf-tool.git
cd pdf-tool
pip install -r requirements.txt
```

## Utilizzo

```bash
python pdf_tool.py
```

Il programma mostra un menu interattivo:

```
pdf tool

1. Unisci pdf
2. Dividi pdf
3. Estrai pagine
4. Info pdf
0. Esci
```

Per inserire il percorso di un file puoi trascinarlo direttamente nel terminale.

## Note

- i file di output vengono salvati nella cartella da cui si lancia lo script
- se il nome del file di output esiste già, viene rinominato automaticamente (es. `merged_1.pdf`)
- i percorsi con virgolette (aggiunte da macOS) vengono gestiti automaticamente
