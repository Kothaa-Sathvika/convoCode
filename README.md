# Django Real-Time Chat Application

A complete Django backend and frontend for a real-time chat application using Django REST Framework, Django Channels for WebSocket support, and a responsive Bootstrap 5 frontend.

## 🌟 Features

- **Real-time Messaging**: Instant message delivery with WebSockets
- **Room Management**: Create and join chat rooms with unique access codes
- **Bootstrap 5 UI**: Modern, responsive user interface
- **Message History**: All messages are saved and retrievable
- **REST API**: RESTful endpoints for room and message management
- **Admin Interface**: Django admin for managing rooms and messages
- **SQLite Database**: Default SQLite with easy Redis scaling option

## 🎯 Live Demo

1. **Start the server**: `python manage.py runserver`
2. **Open your browser**: Go to `http://127.0.0.1:8000/`
3. **Create a room**: Enter a room name and get an access code
4. **Join the room**: Use the access code and your username
5. **Start chatting**: Send real-time messages!

## 📁 Project Structure

```
chat-web-app/
├── templates/                  # Frontend templates
│   ├── index.html             # Landing page
│   └── chat.html              # Chat room page
├── static/                     # Static files
│   ├── css/style.css          # Custom CSS
│   └── js/chat.js             # WebSocket JavaScript
├── chat/                       # Main chat application
│   ├── models.py              # Room and Message models
│   ├── serializers.py         # DRF serializers
│   ├── views.py               # API views
│   ├── consumers.py           # WebSocket consumer
│   ├── routing.py             # WebSocket routing
│   ├── admin.py               # Django admin config
│   └── template_views.py      # Template views
├── chat_web_app/              # Django project settings
│   ├── settings.py            # Project settings
│   ├── urls.py                # URL routing
│   ├── asgi.py                # ASGI application
│   └── wsgi.py                # WSGI application
├── demo_guide.html            # Interactive demo guide
├── test_chat.html             # WebSocket test page
├── test_api.py                # API testing script
├── setup.py                   # Automated setup script
├── manage.py                  # Django management script
└── requirements.txt           # Python dependencies
```

## 🛠️ Models

### Room
- `id`: Auto-increment primary key
- `name`: Room name (max 100 characters)
- `access_code`: Unique 8-character code (auto-generated)
- `created_at`: Creation timestamp

### Message
- `id`: Auto-increment primary key
- `room`: Foreign key to Room
- `username`: Message sender (max 50 characters)
- `content`: Message content (TextField)
- `timestamp`: Message timestamp

## 🔗 API Endpoints

### REST API
- `GET /` - Landing page
- `GET /chat/` - Chat room page
- `POST /api/rooms/` - Create a new room
- `POST /api/rooms/join/` - Join a room using access code
- `GET /api/rooms/<access_code>/messages/` - Fetch all messages in a room

### WebSocket
- `ws://localhost:8000/ws/chat/<access_code>/` - Real-time chat connection

### Admin
- `GET /admin/` - Django admin interface

## 🚀 Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Database Setup
```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Create Superuser (Optional)
```bash
python manage.py createsuperuser
```

### 4. Run Development Server
```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## 🎨 Frontend Features

### Landing Page (`/`)
- **Create Room**: Enter room name, get unique access code
- **Join Room**: Enter access code and username to join
- **Bootstrap 5**: Responsive cards and modern UI
- **Real-time Feedback**: Success/error messages with alerts

### Chat Page (`/chat/`)
- **Room Info**: Display room name and access code
- **Message History**: Load and display previous messages
- **Real-time Chat**: WebSocket connection for instant messaging
- **Connection Status**: Visual indicators for connection state
- **Responsive Design**: Works on desktop and mobile
- **Message Timestamps**: Show when each message was sent
- **Copy Access Code**: Easy sharing functionality

### JavaScript Features
- WebSocket connection management
- Automatic reconnection on disconnect
- Message history loading via API
- Real-time UI updates
- Connection status indicators
- Responsive message display
- Keyboard shortcuts (Enter to send)

## 📱 Usage Examples

### Creating and Joining a Room

1. **Create a Room**:
   - Go to the landing page
   - Enter "My Awesome Room" as the room name
   - Click "Create Room"
   - Copy the generated access code (e.g., "ABC12345")

2. **Join the Room**:
   - Enter the access code "ABC12345"
   - Enter your username "john_doe"
   - Click "Join Room"
   - Start chatting!

### API Usage

```bash
# Create a room
curl -X POST http://127.0.0.1:8000/api/rooms/ \
  -H "Content-Type: application/json" \
  -d '{"name": "My Chat Room"}'

# Response: {"access_code": "ABC12345"}

# Join a room
curl -X POST http://127.0.0.1:8000/api/rooms/join/ \
  -H "Content-Type: application/json" \
  -d '{"access_code": "ABC12345"}'

# Response: {"room_id": 1, "name": "My Chat Room"}

# Get room messages
curl http://127.0.0.1:8000/api/rooms/ABC12345/messages/
```

### WebSocket Usage

```javascript
// Connect to WebSocket
const socket = new WebSocket('ws://127.0.0.1:8000/ws/chat/ABC12345/');

// Send a message
socket.send(JSON.stringify({
    'username': 'john_doe',
    'message': 'Hello, World!'
}));

// Receive messages
socket.onmessage = function(event) {
    const data = JSON.parse(event.data);
    console.log(data.username + ': ' + data.message);
};
```

## ⚙️ Configuration

### Channel Layers
- **Default**: In-memory channel layer (development only)
- **Production**: Redis configuration available in `settings.py`

### Redis Setup (Optional)
1. Install Redis server
2. Install `channels_redis`: `pip install channels_redis`
3. Update `CHANNEL_LAYERS` in `settings.py`:

```python
CHANNEL_LAYERS = {
    'default': {
        'BACKEND': 'channels_redis.core.RedisChannelLayer',
        'CONFIG': {
            'hosts': [('127.0.0.1', 6379)],
        },
    },
}
```

## 🧪 Testing

### Automated Tests
```bash
python manage.py test
```

### Manual Testing
1. **API Testing**: Use `test_api.py` script
2. **WebSocket Testing**: Open `test_chat.html` in browser
3. **Interactive Testing**: Use the main application interface

### Demo Guide
Open `demo_guide.html` for an interactive demonstration guide with:
- Step-by-step instructions
- Feature explanations
- API testing examples
- Technical details

## 🔒 Admin Interface

Access the Django admin at `http://127.0.0.1:8000/admin/` to:
- View and manage all chat rooms
- Browse message history
- Monitor application usage
- Manage user accounts

## 🌐 Production Deployment

For production deployment:
1. Set `DEBUG = False` in settings.py
2. Configure a proper SECRET_KEY
3. Use PostgreSQL or MySQL instead of SQLite
4. Set up Redis for channel layers
5. Use a production ASGI server (Daphne, Uvicorn)
6. Configure proper CORS settings if needed
7. Set up static file serving (WhiteNoise, nginx)

## 🛡️ Security Considerations

- Access codes provide basic room security
- WebSocket connections are validated
- Django's built-in security features are enabled
- Input validation and HTML escaping prevent XSS
- For production, add proper authentication and authorization

## 📄 License

This project is open source and available under the MIT License.
