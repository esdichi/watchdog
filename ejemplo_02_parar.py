from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time

class MiHandler(FileSystemEventHandler):
    def on_any_event(self, event):
        print(f'[EVENTO] {event.event_type} -> {event.src_path}')

observador = Observer()
observador.schedule(MiHandler(), path='.', recursive=False)
observador.start()

try:
    time.sleep(5)
finally:
    # SIEMPRE stop() + join() en este orden
    observador.stop()   # Señal de parada
    observador.join()   # Espera a que el hilo termine
    print('Observer cerrado correctamente.')



