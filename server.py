import socket
import threading
from datetime import datetime

class ChatServer:
    def __init__(self, host='0.0.0.0', port=5000):
        self.host = host
        self.port = port
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.clients = {}
        self.lock = threading.Lock()
        
    def start(self):
        try:
            self.server_socket.bind((self.host, self.port))
            self.server_socket.listen(5)
            print(f"🚀 Servidor de chat iniciado en {self.host}:{self.port}")
            print("Esperando conexiones...\n")
            
            while True:
                client_socket, address = self.server_socket.accept()
                threading.Thread(target=self.handle_client, args=(client_socket, address), daemon=True).start()
        except Exception as e:
            print(f"❌ Error en servidor: {e}")
        finally:
            self.server_socket.close()
    
    def handle_client(self, client_socket, address):
        username = None
        try:
            username = client_socket.recv(1024).decode('utf-8').strip()
            
            with self.lock:
                self.clients[username] = client_socket
                self.broadcast(f"✅ {username} se ha conectado", exclude=username)
                client_socket.send(f"Bienvenido {username}! Usuarios: {len(self.clients)}".encode('utf-8'))
            
            print(f"📱 {username} conectado desde {address}")
            
            while True:
                message = client_socket.recv(1024).decode('utf-8').strip()
                
                if not message:
                    continue
                
                if message.lower() == '/salir':
                    break
                
                if message == '/usuarios':
                    users = ', '.join(self.clients.keys())
                    client_socket.send(f"👥 Usuarios conectados: {users}".encode('utf-8'))
                elif message.startswith('@'):
                    parts = message.split(' ', 1)
                    if len(parts) > 1:
                        recipient = parts[0][1:]
                        msg_content = parts[1]
                        self.send_private(username, recipient, msg_content)
                    else:
                        client_socket.send("❌ Uso: @usuario mensaje".encode('utf-8'))
                else:
                    self.broadcast(f"{username}: {message}", exclude=None)
                    
        except Exception as e:
            print(f"❌ Error con {username}: {e}")
        finally:
            if username:
                with self.lock:
                    if username in self.clients:
                        del self.clients[username]
                    self.broadcast(f"❌ {username} se ha desconectado", exclude=None)
                print(f"📴 {username} desconectado")
            client_socket.close()
    
    def broadcast(self, message, exclude=None):
        timestamp = datetime.now().strftime("%H:%M:%S")
        full_message = f"[{timestamp}] {message}"
        
        with self.lock:
            for username, client_socket in list(self.clients.items()):
                if exclude is None or username != exclude:
                    try:
                        client_socket.send(full_message.encode('utf-8'))
                    except:
                        pass
        
        print(full_message)
    
    def send_private(self, sender, recipient, message):
        timestamp = datetime.now().strftime("%H:%M:%S")
        msg = f"[{timestamp}] 🔒 {sender} (privado): {message}"
        
        with self.lock:
            if recipient in self.clients:
                try:
                    self.clients[recipient].send(msg.encode('utf-8'))
                    sender_socket = self.clients.get(sender)
                    if sender_socket:
                        sender_socket.send(msg.encode('utf-8'))
                    print(msg)
                except:
                    pass
            else:
                sender_socket = self.clients.get(sender)
                if sender_socket:
                    sender_socket.send(f"❌ Usuario '{recipient}' no encontrado".encode('utf-8'))

if __name__ == "__main__":
    server = ChatServer('0.0.0.0', 5000)
    server.start()
