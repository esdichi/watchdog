from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import threading
import time

class MiHandler(FileSystemEventHandler):
    def on_any_event(self, event):
        hilo = threading.current_thread().name
        print(f'[{hilo}] {event.event_type}: {event.src_path}')

def iniciar_watchdog(directorio):
    observador = Observer()
    observador.schedule(MiHandler(), path=directorio, recursive=True)
    observador.start()
    try:
        while not stop_event.is_set():
            time.sleep(1)
    finally:
        observador.stop()
        observador.join()
        print('Watchdog detenido en hilo secundario.')

stop_event = threading.Event()

hilo_watchdog = threading.Thread(
    target=iniciar_watchdog,
    args=('.',),
    daemon=True,
    name='WatchdogThread'
)
hilo_watchdog.start()

print('Programa principal corriendo...')
for i in range(5):
    print(f'  Hilo principal: tick {i+1}')
    time.sleep(2)

print('Parando watchdog...')
stop_event.set()
hilo_watchdog.join(timeout=5)
print('Todo detenido.')
