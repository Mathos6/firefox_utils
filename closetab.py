from marionette_driver.marionette import Marionette
from marionette_driver import errors
import sys

if len(sys.argv) < 2:
    print("Usage: python3 closetab.py <url>")
    sys.exit(1)
    
url = sys.argv[1]



my_marionette = Marionette()
try:
    my_marionette.start_session(timeout=3)
except TimeoutError:
    print("Le time out a été dépassé. (t=3)")
    print("Veuillez lancer Firefox avec 'firefox --marionette -remote-allow-system-access'")
    sys.exit(2)

c_windows = my_marionette.chrome_window_handles
windows_to_close = list()

print(f"Lancement de la ferméture des onglets '{url}'")
for c_window in c_windows:
    my_marionette.switch_to_window(c_window)
    windows = my_marionette.window_handles
    for window in windows:
        my_marionette.switch_to_window(window)
        part_current_url = my_marionette.get_url().split('/')
        if len(part_current_url) < 3:
            continue
        current_url = part_current_url[2]
        if url in current_url:
            windows_to_close.append(window)
        
for window in windows_to_close:
    try:
        my_marionette.switch_to_window(window)
        my_marionette.close()
    except errors.NoSuchWindowException:
        break

print(f"Toutes les sessions fermées pour '{url}'")
