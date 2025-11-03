import sys
import time
import mysql.connector
from mysql.connector import Error

def wait_for_mysql(host, port, timeout=30):
    start_time = time.time()
    while time.time() - start_time < timeout:
        try:
            conn = mysql.connector.connect(
                host=host,
                port=port,
                user='Zlata1',
                password='Bulochka136'
            )
            if conn.is_connected():
                print("MySQL is ready!")
                conn.close()
                return True
        except Error:
            print("Waiting for MySQL...")
            time.sleep(2)
    
    print("MySQL connection timeout!")
    return False

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: wait-for-db.py <host> <port> <command>")
        sys.exit(1)
    
    host = sys.argv[1]
    port = int(sys.argv[2])
    command = sys.argv[3:]
    
    if wait_for_mysql(host, port):
        import subprocess
        sys.exit(subprocess.call(command))
    else:
        sys.exit(1)