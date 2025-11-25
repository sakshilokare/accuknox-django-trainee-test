import threading
import time

def sync_signal_handler(sender, **kwargs):
    print(f"Signal started in thread: {threading.current_thread().name}")
    time.sleep(2)
    print(f"Signal completed in thread: {threading.current_thread().name}")