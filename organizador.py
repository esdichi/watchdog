import shutil
import time
import threading
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

CARPETA = Path.home() / "Downloads"

CATEGORIAS = {
    "Imágenes":    {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"},
    "Videos":      {".mp4", ".avi", ".mkv", ".mov", ".wmv"},
    "Música":      {".mp3", ".wav", ".flac", ".aac", ".ogg"},
    "Documentos":  {".pdf", ".docx", ".xlsx", ".pptx", ".txt", ".md"},
    "Comprimidos": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Código":      {".py", ".js", ".html", ".css", ".json", ".csv"},
    "Programas":   {".exe", ".msi", ".dmg", ".deb", ".rpm"},
}

def categoria(ruta: Path) -> str:
    ext = ruta.suffix.lower()
    for nombre, extensiones in CATEGORIAS.items():
        if ext in extensiones:
            return nombre
    return "Otros"

def mover(ruta: Path):
    time.sleep(1)  # esperar a que el archivo termine de escribirse
    if not ruta.exists() or ruta.is_dir():
        return

    destino_dir = CARPETA / categoria(ruta)
    destino_dir.mkdir(exist_ok=True)

    destino = destino_dir / ruta.name
    contador = 1
    while destino.exists():
        destino = destino_dir / f"{ruta.stem}_{contador}{ruta.suffix}"
        contador += 1

    shutil.move(str(ruta), str(destino))
    print(f"✅  {ruta.name}  →  {destino_dir.name}/")

class Handler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory:
            threading.Thread(target=mover, args=(Path(event.src_path),), daemon=True).start()

    def on_moved(self, event):
        if not event.is_directory:
            threading.Thread(target=mover, args=(Path(event.dest_path),), daemon=True).start()

observer = Observer()
observer.schedule(Handler(), path=str(CARPETA), recursive=False)
observer.start()
print(f"👀  Monitorizando {CARPETA} — Ctrl+C para parar")

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    observer.stop()
observer.join()