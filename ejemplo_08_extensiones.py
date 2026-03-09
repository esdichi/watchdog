from watchdog.observers import Observer
from watchdog.events import PatternMatchingEventHandler
import time

class HandlerPython(PatternMatchingEventHandler):
    def __init__(self):
        super().__init__(
            patterns=['*.py', '*.txt'],  # Solo .py y .txt
            ignore_patterns=['*.pyc', '__pycache__/*'],  # Ignorar compilados
            ignore_directories=True,  # Ignorar eventos de carpetas
            case_sensitive=False       # Sin distinción mayúsculas
        )

    def on_created(self, event):
        print(f'[CREADO]     {event.src_path}')

    def on_modified(self, event):
        print(f'[MODIFICADO] {event.src_path}')

    def on_deleted(self, event):
        print(f'[BORRADO]    {event.src_path}')

    def on_moved(self, event):
        print(f'[MOVIDO]     {event.src_path} -> {event.dest_path}')

observador = Observer()
observador.schedule(HandlerPython(), path='.', recursive=True)
observador.start()
print('Vigilando solo archivos .py y .txt ...')

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    observador.stop()
observador.join()
