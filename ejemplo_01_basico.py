from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time

# 1. Crear el manejador de eventos
class MiHandler(FileSystemEventHandler):
    def on_any_event(self, event):
        print(f'Evento detectado: {event}')

# 2. Crear el observador
observador = Observer()

# 3. Programar: qué directorio observar con qué handler
observador.schedule(MiHandler(), path='.', recursive=False)

# 4. Arrancar el observador
observador.start()
print('Watchdog arrancado. Esperando eventos...')

try:
    time.sleep(10)  # Observar durante 10 segundos
finally:
    observador.stop()
    observador.join()
    print('Watchdog detenido.')
