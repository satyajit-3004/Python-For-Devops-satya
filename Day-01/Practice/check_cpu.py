import psutil

def get_cpu_threshold():
     user_cpu = int(input("Enter the CPU Threshold: "))

     current_cpu = psutil.cpu_percent(interval=1)
     print("Current CPU %", current_cpu)


     if current_cpu > user_cpu:
          print("CPU  Alert Email sent!!!")
     else:
          print("CPU in safe state...")
          
get_cpu_threshold()