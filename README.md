# Gym Reservations System

A modern web application for managing gym machine reservations in a company setting. Built with Django REST Framework backend and Vue.js frontend, fully dockerized for easy deployment.

## Features

### Core Functionalities
- **Public Calendar View**: View all reservations without logging in
- **User Authentication**: Employee login with company credentials
- **Reservation Management**: Book, cancel, and modify reservations
- **Admin Panel**: Manage machines and time slots
- **Mobile-Friendly**: Responsive design for quick booking on phones

### Time Slots
- **Morning**: 7:00 - 9:15
- **Midday**: 11:30 - 14:30  
- **Evening**: 17:00 - 19:15
- Each slot is 45 minutes long

### Machine Types
- Bicycle
- Elliptical
- Rowing Machine
- Treadmill
- Dumbbells (coming soon)

## Technology Stack

### Backend
- **Django 4.2** with Django REST Framework
- **PostgreSQL** database
- **Redis** for caching and task queues
- **Celery** for background tasks
- **Docker** containerization

### Frontend
- **Vue.js 3** with Composition API
- **TypeScript** for type safety
- **Vite** for fast development
- **Tailwind CSS** for styling
- **Element Plus** for UI components
- **Pinia** for state management

## Quick Start

### Prerequisites
- Docker and Docker Compose
- Node.js 18+ (for local development)

### Running with Docker

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd gym-reservations
   ```

2. **Start the services**
   ```bash
   docker-compose up -d
   ```

3. **Run database migrations**
   ```bash
   docker-compose exec backend python manage.py migrate
   ```

4. **Create a superuser**
   ```bash
   docker-compose exec backend python manage.py createsuperuser
   ```

5. **Access the application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000/api
   - Admin Panel: 
   

### Development Setup

1. **Backend Setup**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py runserver
   ```

2. **Frontend Setup**
   ```bash
   cd frontend
   npm install
   npm run dev
   ```

## API Endpoints

### Public Endpoints
- `GET /api/machines/` - List all machines
- `GET /api/time-slots/` - List all time slots
- `GET /api/calendar/` - Get calendar data
- `GET /api/availability/` - Check availability

### Authenticated Endpoints
- `GET /api/reservations/` - User's reservations
- `POST /api/reservations/` - Create reservation
- `PUT /api/reservations/{id}/` - Update reservation
- `DELETE /api/reservations/{id}/` - Cancel reservation
- `GET /api/waitlist/` - User's waitlist entries
- `POST /api/waitlist/` - Add to waitlist

## Project Structure

```
gym-reservations/
├── backend/
│   ├── gym_backend/          # Django project settings
│   ├── reservations/          # Main app
│   │   ├── models.py         # Database models
│   │   ├── views.py          # API views
│   │   ├── serializers.py    # Data serializers
│   │   └── urls.py           # URL routing
│   ├── requirements.txt      # Python dependencies
│   └── Dockerfile            # Backend container
├── frontend/
│   ├── src/
│   │   ├── components/        # Vue components
│   │   ├── views/           # Page views
│   │   ├── stores/          # Pinia stores
│   │   ├── services/        # API services
│   │   └── types/           # TypeScript types
│   ├── package.json         # Node dependencies
│   └── Dockerfile           # Frontend container
├── docker-compose.yml       # Docker orchestration
└── README.md               # This file
```

## Configuration

### Environment Variables

**Backend (.env)**
```env
SECRET_KEY=your-secret-key
DEBUG=True
DB_NAME=gym_reservations
DB_USER=gym_user
DB_PASSWORD=gym_password
DB_HOST=localhost
DB_PORT=5432
REDIS_URL=redis://localhost:6379/0
```

**Frontend (.env)**
```env
VITE_API_URL=http://localhost:8000/api
```

## Features in Detail

### Calendar View
- Color-coded availability (green=available, red=booked, yellow=your reservation)
- Week navigation
- Real-time updates

### Reservation System
- 45-minute time slots
- Conflict prevention
- User-friendly interface

### Admin Features
- Machine management
- Time slot configuration
- Usage statistics
- User management

### Mobile Support
- Responsive design
- Touch-friendly interface
- Quick booking flow

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.
