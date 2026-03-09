from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time

class MiHandler(FileSystemEventHandler):
    def on_any_event(self, event):
        print(f'[{event.event_type.upper()}] {event.src_path}')

observador = Observer()
handler = MiHandler()

directorios = ['/tmp/carpeta_a', '/tmp/carpeta_b', '/tmp/carpeta_c']

for directorio in directorios:
    observador.schedule(handler, path=directorio, recursive=False)
    print(f'Vigilando: {directorio}')

observador.start()

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    pass
finally:
    observador.stop()
    observador.join()
