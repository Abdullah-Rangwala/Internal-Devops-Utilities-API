import psutil


def get_system_metrics():
  """
    This API gets the system Metrics(CPU,memory, Disk , Systen Health based on a CPU Threshold)
  """

  cpu_percentage = psutil.cpu_percent(interval=1)
  memory_percentage = psutil.virtual_memory().percent
  disk_percentage = psutil.disk_usage('/').percent

  cpu_threshold = 10
  status = "High CPU" if cpu_percentage > cpu_threshold else "Healthy"

  return {
    "cpu_percentage": cpu_percentage,
    "memory_percentage" : memory_percentage,
    "disk_percentage" : disk_percentage,
    "cpu_threshold": cpu_threshold,
    "system_status" : status
  }
