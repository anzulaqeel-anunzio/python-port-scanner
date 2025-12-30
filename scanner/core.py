# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import socket
import threading
from queue import Queue

class PortScanner:
    def __init__(self, target, ports=None):
        self.target = target
        if ports:
            self.ports = ports
        else:
            # Default to top common ports
            self.ports = [21, 22, 23, 25, 53, 80, 110, 135, 139, 143, 443, 445, 993, 995, 3306, 3389, 5432, 8000, 8080]
        self.results = []
        self.lock = threading.Lock()

    def scan_port(self, port):
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1) # 1 second timeout for speed
            result = sock.connect_ex((self.target, port))
            if result == 0:
                with self.lock:
                    self.results.append(port)
            sock.close()
        except Exception:
            pass

    def worker(self, queue):
        while not queue.empty():
            port = queue.get()
            self.scan_port(port)
            queue.task_done()

    def run_scan(self, threads=20):
        # Resolve hostname first
        try:
            host_ip = socket.gethostbyname(self.target)
        except socket.gaierror:
            return None, "Error: Could not resolve hostname."

        queue = Queue()
        for port in self.ports:
            queue.put(port)

        thread_list = []
        for _ in range(threads):
            t = threading.Thread(target=self.worker, args=(queue,))
            t.daemon = True
            t.start()
            thread_list.append(t)

        queue.join()
        
        return sorted(self.results), host_ip

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
