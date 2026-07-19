# 💬 Chat Online Ejecutable en CMD

Un chat en tiempo real basado en socket que funciona completamente en línea de comandos.

## 📋 Requisitos

- Python 3.6+
- No se requieren dependencias externas (usa bibliotecas estándar)

## 🚀 Instalación y Uso

### 1️⃣ Iniciar el Servidor

```bash
python server.py
```

Output esperado:
```
🚀 Servidor de chat iniciado en 0.0.0.0:5000
Esperando conexiones...
```

### 2️⃣ Conectar Clientes

En otra ventana CMD o terminal:

```bash
python client.py
```

O especificar host y puerto personalizados:

```bash
python client.py localhost 5000
python client.py 192.168.1.100 5000
```

## 💻 Uso

### Mensajes Globales
```
> Hola a todos!
```

### Mensajes Privados
```
> @usuario mensaje privado
```

### Comandos Disponibles
- `/usuarios` - Ver usuarios conectados
- `/salir` - Desconectar del chat

## 🎯 Características

✅ **Chat en tiempo real** - Comunicación instantánea entre múltiples usuarios
✅ **Mensajes privados** - Envía mensajes solo a un usuario específico  
✅ **Timestamps** - Cada mensaje incluye hora de envío
✅ **Gestión de usuarios** - Notificaciones cuando alguien se conecta/desconecta
✅ **Multihilo** - Soporta múltiples conexiones simultáneas
✅ **Thread-safe** - Uso de locks para evitar conflictos
✅ **Sin dependencias** - Solo librerías estándar de Python

## 🏗️ Arquitectura

```
┌─────────────┐         ┌─────────────┐
│  Cliente 1  │         │  Cliente 2  │
└──────┬──────┘         └──────┬──────┘
       │                       │
       │    Socket TCP         │
       │   ◄──────────────►     │
       └───────────┬───────────┘
                   │
            ┌──────▼──────┐
            │   Servidor  │
            │   (5000)    │
            └─────────────┘
```

## 📝 Ejemplo de Sesión

**Terminal 1 (Servidor):**
```
🚀 Servidor de chat iniciado en 0.0.0.0:5000
Esperando conexiones...
📱 Alice conectado desde ('127.0.0.1', 54321)
📱 Bob conectado desde ('127.0.0.1', 54322)
[10:30:45] ✅ Alice se ha conectado
[10:30:48] ✅ Bob se ha conectado
[10:30:52] Alice: Hola a todos
[10:30:55] Bob: ¡Hola Alice!
```

**Terminal 2 (Cliente - Alice):**
```
╔════════════════════════════════════════╗
║       💬 CHAT ONLINE - CLIENTE         ║
╚════════════════════════════════════════╝

👤 Ingresa tu nombre de usuario: Alice

✅ Bienvenido Alice! Usuarios: 1

==================================================
💬 COMANDOS:
  • /usuarios - Ver usuarios conectados
  • @usuario mensaje - Mensaje privado
  • /salir - Desconectar
==================================================

> Hola a todos
[10:30:55] Bob: ¡Hola Alice!
> @Bob ¿Cómo estás?
[10:30:58] 🔒 Bob (privado): Bien, ¿y tú?
```

**Terminal 3 (Cliente - Bob):**
```
╔════════════════════════════════════════╗
║       💬 CHAT ONLINE - CLIENTE         ║
╚════════════════════════════════════════╝

👤 Ingresa tu nombre de usuario: Bob

✅ Bienvenido Bob! Usuarios: 2
[10:30:45] ✅ Alice se ha conectado

==================================================
💬 COMANDOS:
  • /usuarios - Ver usuarios conectados
  • @usuario mensaje - Mensaje privado
  • /salir - Desconectar
==================================================

> ¡Hola Alice!
[10:30:52] Alice: Hola a todos
[10:30:58] 🔒 Alice (privado): ¿Cómo estás?
> Bien, ¿y tú?
```

## 🔧 Configuración

### Cambiar Puerto
Edita `server.py` línea 13:
```python
server = ChatServer('0.0.0.0', 5000)  # Cambiar 5000 por otro puerto
```

### Conectar desde otra máquina
1. Inicia servidor con IP pública: `0.0.0.0`
2. Conéctate desde cliente: `python client.py 192.168.x.x 5000`

## 🐛 Solución de Problemas

**Error: "Connection refused"**
- Verifica que el servidor esté ejecutándose
- Comprueba que uses el host y puerto correctos

**Error: "Address already in use"**
- Cambia el puerto en el código
- O espera 60 segundos a que se libere

**Mensajes no se entregan**
- Verifica el nombre de usuario exacto (case-sensitive)
- Comprueba la conexión de red

## 📦 Estructura de Archivos

```
chat-online-cmd/
├── server.py       # Servidor principal
├── client.py       # Cliente para conectarse
└── README.md       # Este archivo
```

## 🚀 Mejoras Futuras

- [ ] Encriptación de mensajes
- [ ] Base de datos para historial
- [ ] Salas de chat
- [ ] Interfaz gráfica (tkinter)
- [ ] Autenticación con contraseña
- [ ] Emojis personalizados
- [ ] Guardado de mensajes

## 📄 Licencia

Libre para usar y modificar

---

**¡Disfruta tu chat online! 💬**

Creado con ❤️ por 1324-tera
