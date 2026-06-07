import os
import sys
from pypdf import PdfReader, PdfWriter


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def pause():
    input("\nPremi invio per continuare...")


def clean_path(path):
    path = path.strip()
    if len(path) >= 2 and path[0] in ("'", '"') and path[-1] == path[0]:
        path = path[1:-1]
    if not path:
        return ""
    path = os.path.expanduser(path)
    path = os.path.normpath(path)
    return path


def validate_pdf(path):
    if not os.path.isfile(path):
        print(f"File non trovato: {path}")
        return False
    try:
        PdfReader(path)
        return True
    except Exception:
        print(f"File non valido o corrotto: {path}")
        return False


def parse_page_range(raw, total):
    pages = set()
    parts = raw.replace(" ", "").split(",")
    for part in parts:
        if "-" in part:
            bounds = part.split("-")
            if len(bounds) != 2:
                return None
            try:
                start, end = int(bounds[0]), int(bounds[1])
            except ValueError:
                return None
            if not (1 <= start <= end <= total):
                print(f"Intervallo '{part}' fuori range (1-{total})")
                return None
            pages.update(range(start - 1, end))
        else:
            try:
                p = int(part)
            except ValueError:
                return None
            if not (1 <= p <= total):
                print(f"Pagina {p} fuori range (1-{total})")
                return None
            pages.add(p - 1)
    return sorted(pages)


def safe_output_name(base):
    if not os.path.exists(base):
        return base
    name, ext = os.path.splitext(base)
    counter = 1
    while os.path.exists(f"{name}_{counter}{ext}"):
        counter += 1
    return f"{name}_{counter}{ext}"


def merge_pdfs():
    clear()
    print("Unisci pdf")
    print("Inserisci i file da unire uno per riga, lascia vuoto per finire\n")

    files = []
    while True:
        path = clean_path(input(f"file {len(files) + 1}: "))
        if path == "":
            if len(files) < 2:
                print("Servono almeno 2 file")
                continue
            break
        if validate_pdf(path):
            files.append(path)
            print(f"Aggiunto ({len(PdfReader(path).pages)} pagine)")

    default_out = safe_output_name("merged.pdf")
    out = input(f"\nNome file di output [{default_out}]: ").strip() or default_out
    out = safe_output_name(out)

    writer = PdfWriter()
    total = 0
    for f in files:
        reader = PdfReader(f)
        for page in reader.pages:
            writer.add_page(page)
        total += len(reader.pages)

    with open(out, "wb") as fh:
        writer.write(fh)

    print(f"Salvato '{out}' ({total} pagine)")
    pause()


def split_pdf():
    clear()
    print("Dividi pdf\n")

    path = clean_path(input("Percorso del pdf: "))
    if not validate_pdf(path):
        pause()
        return

    reader = PdfReader(path)
    total = len(reader.pages)
    print(f"{total} Pagine trovate")

    base = os.path.splitext(os.path.basename(path))[0]
    out_dir = input(f"Cartella di output [{base}_pages]: ").strip() or f"{base}_pages"
    os.makedirs(out_dir, exist_ok=True)

    for i, page in enumerate(reader.pages):
        writer = PdfWriter()
        writer.add_page(page)
        out_path = os.path.join(out_dir, f"{base}_p{i + 1:03d}.pdf")
        with open(out_path, "wb") as fh:
            writer.write(fh)

    print(f"Salvati {total} file in '{out_dir}/'")
    pause()


def extract_pages():
    clear()
    print("Estrai pagine\n")

    path = clean_path(input("Percorso del pdf: "))
    if not validate_pdf(path):
        pause()
        return

    reader = PdfReader(path)
    total = len(reader.pages)
    print(f"{total} Pagine trovate")
    print("Formato: 1-3,5,8-10\n")

    raw = input("Pagine da estrarre: ").strip()
    indexes = parse_page_range(raw, total)
    if indexes is None:
        print("Formato non valido")
        pause()
        return

    default_out = safe_output_name("Estratto.pdf")
    out = input(f"Nome file di output [{default_out}]: ").strip() or default_out
    out = safe_output_name(out)

    writer = PdfWriter()
    for i in indexes:
        writer.add_page(reader.pages[i])

    with open(out, "wb") as fh:
        writer.write(fh)

    pages_str = ", ".join(str(i + 1) for i in indexes)
    print(f" Estratte pagine [{pages_str}] -> '{out}'")
    pause()


def show_info():
    clear()
    print("Info pdf\n")

    path = clean_path(input("percorso del pdf: "))
    if not validate_pdf(path):
        pause()
        return

    reader = PdfReader(path)
    meta = reader.metadata or {}

    print(f"Pagine:   {len(reader.pages)}")
    print(f"Titolo:   {meta.get('/Title', 'n/a')}")
    print(f"Autore:   {meta.get('/Author', 'n/a')}")
    print(f"Creatore: {meta.get('/Creator', 'n/a')}")
    print(f"Protetto: {'si' if reader.is_encrypted else 'no'}")
    pause()


def main():
    while True:
        clear()
        print("PDF TOOL\n")
        print("1. Unisci pdf")
        print("2. Dividi pdf")
        print("3. Estrai pagine")
        print("4. Info pdf")
        print("0. Esci\n")

        choice = input("> ").strip()

        if choice == "0":
            sys.exit(0)
        elif choice == "1":
            merge_pdfs()
        elif choice == "2":
            split_pdf()
        elif choice == "3":
            extract_pages()
        elif choice == "4":
            show_info()


if __name__ == "__main__":
    main()