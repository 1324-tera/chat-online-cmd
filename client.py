import socket
import threading
import sys

class ChatClient:
    def __init__(self, host='localhost', port=5000):
        self.host = host
        self.port = port
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.connected = False
        
    def connect(self, username):
        try:
            self.socket.connect((self.host, self.port))
            self.socket.send(username.encode('utf-8'))
            self.connected = True
            
            welcome = self.socket.recv(1024).decode('utf-8')
            print(f"\n✅ {welcome}\n")
            
            threading.Thread(target=self.receive_messages, daemon=True).start()
            self.send_messages()
            
        except Exception as e:
            print(f"❌ Error al conectar: {e}")
        finally:
            self.disconnect()
    
    def receive_messages(self):
        try:
            while self.connected:
                message = self.socket.recv(1024).decode('utf-8')
                if message:
                    print(f"\n{message}")
                    print("> ", end="", flush=True)
        except:
            pass
    
    def send_messages(self):
        print("=" * 50)
        print("💬 COMANDOS:")
        print("  • /usuarios - Ver usuarios conectados")
        print("  • @usuario mensaje - Mensaje privado")
        print("  • /salir - Desconectar")
        print("=" * 50 + "\n")
        
        try:
            while self.connected:
                message = input("> ").strip()
                
                if not message:
                    continue
                
                if message.lower() == '/salir':
                    self.socket.send(message.encode('utf-8'))
                    self.connected = False
                    print("👋 Desconectado del servidor")
                    break
                else:
                    self.socket.send(message.encode('utf-8'))
                    
        except KeyboardInterrupt:
            self.connected = False
            print("\n👋 Desconectado")
        except Exception as e:
            print(f"❌ Error: {e}")
    
    def disconnect(self):
        self.connected = False
        try:
            self.socket.close()
        except:
            pass

if __name__ == "__main__":
    host = 'localhost'
    port = 5000
    
    if len(sys.argv) > 1:
        host = sys.argv[1]
    if len(sys.argv) > 2:
        port = int(sys.argv[2])
    
    print("╔════════════════════════════════════════╗")
    print("║       💬 CHAT ONLINE - CLIENTE         ║")
    print("╚════════════════════════════════════════╝\n")
    
    username = input("👤 Ingresa tu nombre de usuario: ").strip()
    
    if not username:
        print("❌ El nombre de usuario no puede estar vacío")
        sys.exit(1)
    
    client = ChatClient(host, port)
    client.connect(username)
