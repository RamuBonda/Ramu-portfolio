import threading 
def task(): print("Thread is running")
  t1=threading.Thread(target=task)
  t2=threading.Thread(target=task)
  t1.start()
  t2.start()
  t1.join()
  t2.join()
  print("main program completed")
