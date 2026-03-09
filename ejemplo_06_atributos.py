from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time

class InspectorDeEventos(FileSystemEventHandler):
    def on_any_event(self, event):
        print('=' * 50)
        print(f'  event_type   : {event.event_type}')
        print(f'  src_path     : {event.src_path}')
        print(f'  is_directory : {event.is_directory}')

        # dest_path solo existe en eventos 'moved'
        if event.event_type == 'moved':
            print(f'  dest_path    : {event.dest_path}')

        # Distinguir carpeta de fichero
        if event.is_directory:
            print('  --> Es una CARPETA')
        else:
            print('  --> Es un FICHERO')

observador = Observer()
observador.schedule(InspectorDeEventos(), path='.', recursive=True)
observador.start()

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    observador.stop()
observador.join()
