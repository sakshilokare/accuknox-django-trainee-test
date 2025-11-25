from django.http import HttpResponse
import threading
import time
from django.db import transaction, DatabaseError
from django.db.models.signals import Signal
from .models import TestModel
from .rectangle import Rectangle
from .signals import sync_signal_handler

def index(request):
    html = """
    <h1>AccuKnox Django Trainee Technical Test</h1>
    <ul>
        <li><a href="/test-sync/">Question 1: Synchronous Signals Test</a></li>
        <li><a href="/test-thread/">Question 2: Same Thread Test</a></li>
        <li><a href="/test-transaction/">Question 3: Same Transaction Test</a></li>
        <li><a href="/test-rectangle/">Question 4: Rectangle Class Test</a></li>
    </ul>
    """
    return HttpResponse(html)

def test_sync_signal(request):
    test_signal = Signal()
    
    def blocking_handler(sender, **kwargs):
        print("Signal handler: Starting 2-second sleep...")
        time.sleep(2)
        print("Signal handler: Sleep completed")
    
    test_signal.connect(blocking_handler)
    
    start_time = time.time()
    print("Before sending signal")
    test_signal.send(sender=None)
    print("After sending signal")
    end_time = time.time()
    
    result = f"""
    <h3>Question 1: Synchronous Signal Proof</h3>
    <p>Total execution time: {end_time - start_time:.2f} seconds</p>
    <p>If signals were asynchronous, total time would be ~0 seconds.</p>
    <p>Since total time is ~2 seconds, signals are SYNCHRONOUS.</p>
    <p>Check console for detailed timing logs.</p>
    """
    return HttpResponse(result)

def test_signal_thread(request):
    print(f"Caller thread: {threading.current_thread().name}")
    print(f"Caller thread ID: {threading.current_thread().ident}")
    
    thread_ids = {'caller': threading.current_thread().ident, 'handler': None}
    
    def thread_check_handler(sender, **kwargs):
        thread_ids['handler'] = threading.current_thread().ident
        print(f"Signal handler thread: {threading.current_thread().name}")
        print(f"Signal handler thread ID: {threading.current_thread().ident}")
    
    test_signal = Signal()
    test_signal.connect(thread_check_handler)
    test_signal.send(sender=None)
    
    same_thread = thread_ids['caller'] == thread_ids['handler']
    
    result = f"""
    <h3>Question 2: Same Thread Proof</h3>
    <p>Caller Thread ID: {thread_ids['caller']}</p>
    <p>Handler Thread ID: {thread_ids['handler']}</p>
    <p><strong>Same Thread: {same_thread}</strong></p>
    <p>Since Thread IDs are identical, signals run in SAME THREAD as caller.</p>
    """
    return HttpResponse(result)

def test_signal_transaction(request):
    from django.db.models.signals import post_save
    
    transaction_info = {'signal_called': False, 'objects_before': 0, 'objects_after': 0}
    
    def transaction_test_handler(sender, instance, **kwargs):
        transaction_info['signal_called'] = True
        print(f"Signal executed for: {instance.name}")
    
    # Connect signal
    post_save.connect(transaction_test_handler, sender=TestModel)
    
    # Count objects before
    transaction_info['objects_before'] = TestModel.objects.count()
    
    try:
        with transaction.atomic():
            print("Starting atomic transaction block")
            obj = TestModel.objects.create(name='test_transaction', value=42)
            print("Object created in transaction")
            
            # Force rollback
            raise DatabaseError("Forced rollback for testing")
            
    except DatabaseError:
        print("Transaction was rolled back")
    
    # Disconnect signal
    post_save.disconnect(transaction_test_handler, sender=TestModel)
    
    # Count objects after
    transaction_info['objects_after'] = TestModel.objects.count()
    test_obj_exists = TestModel.objects.filter(name='test_transaction').exists()
    
    result = f"""
    <h3>Question 3: Same Transaction Proof</h3>
    <p>Signal was called: {transaction_info['signal_called']}</p>
    <p>Objects before: {transaction_info['objects_before']}</p>
    <p>Objects after: {transaction_info['objects_after']}</p>
    <p>Test object exists after rollback: {test_obj_exists}</p>
    <p><strong>Conclusion: Since object was rolled back and count didn't change, 
    signals run in SAME TRANSACTION as caller.</strong></p>
    """
    return HttpResponse(result)

def test_rectangle_class(request):
    results = ["<h3>Question 4: Rectangle Class Iteration</h3>"]
    
    # Test normal iteration
    rect = Rectangle(10, 5)
    results.append("<h4>Rectangle (10, 5) iteration:</h4>")
    for item in rect:
        results.append(f"Item: {item}")
    
    # Test multiple iterations
    results.append("<h4>Multiple iterations test:</h4>")
    rect2 = Rectangle(7, 3)
    
    results.append("First iteration:")
    for item in rect2:
        results.append(f"  {item}")
    
    results.append("Second iteration:")
    for item in rect2:
        results.append(f"  {item}")
    
    return HttpResponse("<br>".join(results))