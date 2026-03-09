from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time

class Manejador5Eventos(FileSystemEventHandler):
    def on_created(self, event):
        tipo = 'CARPETA' if event.is_directory else 'FICHERO'
        print(f'[CREADO]    {tipo}: {event.src_path}')
    def on_modified(self, event):
        tipo = 'CARPETA' if event.is_directory else 'FICHERO'
        print(f'[MODIFICADO] {tipo}: {event.src_path}')
    def on_deleted(self, event):
        tipo = 'CARPETA' if event.is_directory else 'FICHERO'
        print(f'[BORRADO]   {tipo}: {event.src_path}')
    def on_moved(self, event):
        print(f'[MOVIDO]    {event.src_path} --> {event.dest_path}')

    def on_any_event(self, event):
        # Captura CUALQUIER evento (incluye los anteriores)
        print(f'[CUALQUIER] {event.event_type}: {event.src_path}')

observador = Observer()
observador.schedule(Manejador5Eventos(), path='.', recursive=True)
observador.start()

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    observador.stop()
observador.join()
