# 🚀 Gym Reservations - Quick Start Guide

## Prerequisites
- Docker and Docker Compose installed
- Git (for cloning the repository)

## 🏃‍♂️ Quick Start (5 minutes)

### 1. Clone and Navigate
```bash
git clone <your-repository-url>
cd gym-reservations
```

### 2. Start All Services
```bash
docker-compose up -d
```

### 3. Run Database Migrations
```bash
docker-compose exec backend python manage.py migrate
```

### 4. Create Initial Data
```bash
docker-compose exec backend python manage.py populate_initial_data
```

### 5. Create Admin User
```bash
docker-compose exec backend python manage.py createsuperuser
```

### 6. Access the Application
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000/api
- **Admin Panel**: http://localhost:8000/admin

## 🎯 What You'll See

### Initial Data Created:
- **4 Machines**: Bicycle, Elliptical, Rowing Machine, Treadmill
- **3 Time Slots**: 
  - Morning: 7:00 - 9:15
  - Midday: 11:30 - 14:30
  - Evening: 17:00 - 19:15

### Features Available:
- ✅ Public calendar view (no login required)
- ✅ User authentication
- ✅ Reservation booking/cancellation
- ✅ Admin panel for machine management
- ✅ Mobile-responsive design

## 🔧 Development Commands

### Backend Commands
```bash
# View backend logs
docker-compose logs backend

# Access backend shell
docker-compose exec backend python manage.py shell

# Run tests
docker-compose exec backend python manage.py test

# Create new Django app
docker-compose exec backend python manage.py startapp <app_name>
```

### Frontend Commands
```bash
# View frontend logs
docker-compose logs frontend

# Access frontend container
docker-compose exec frontend sh

# Install new packages
docker-compose exec frontend npm install <package_name>
```

### Database Commands
```bash
# Access PostgreSQL
docker-compose exec db psql -U gym_user -d gym_reservations

# Backup database
docker-compose exec db pg_dump -U gym_user gym_reservations > backup.sql

# Restore database
docker-compose exec -T db psql -U gym_user gym_reservations < backup.sql
```

## 🛠️ Troubleshooting

### Common Issues:

**1. Port Already in Use**
```bash
# Check what's using the port
netstat -tulpn | grep :3000
netstat -tulpn | grep :8000

# Kill the process
sudo kill -9 <PID>
```

**2. Database Connection Issues**
```bash
# Restart database
docker-compose restart db

# Check database logs
docker-compose logs db
```

**3. Frontend Build Issues**
```bash
# Rebuild frontend
docker-compose build frontend

# Clear node_modules
docker-compose exec frontend rm -rf node_modules
docker-compose exec frontend npm install
```

**4. Backend Issues**
```bash
# Restart backend
docker-compose restart backend

# Check backend logs
docker-compose logs backend

# Run migrations again
docker-compose exec backend python manage.py migrate
```

## 📱 Testing the Application

### 1. Public Access
- Visit http://localhost:3000
- View calendar without logging in
- See available time slots

### 2. User Registration/Login
- Click "Login" button
- Use admin credentials you created
- Access "My Reservations"

### 3. Make a Reservation
- Go to calendar view
- Click on available slot
- Confirm reservation

### 4. Admin Panel
- Visit http://localhost:8000/admin
- Login with superuser credentials
- Manage machines and time slots

## 🔄 Daily Development Workflow

### Start Development
```bash
# Start all services
docker-compose up -d

# View logs in real-time
docker-compose logs -f
```

### Make Changes
- Edit files in your IDE
- Changes are automatically reflected (hot reload)
- Backend: Django auto-reloads
- Frontend: Vite hot module replacement

### Stop Development
```bash
# Stop all services
docker-compose down

# Stop and remove volumes (clean slate)
docker-compose down -v
```

## 🚀 Production Deployment

### Environment Variables
Create `.env` files:
```bash
# Backend .env
SECRET_KEY=your-production-secret-key
DEBUG=False
DB_HOST=your-db-host
DB_PASSWORD=your-secure-password

# Frontend .env
VITE_API_URL=https://your-api-domain.com/api
```

### Production Commands
```bash
# Build for production
docker-compose -f docker-compose.prod.yml up -d

# Run migrations
docker-compose exec backend python manage.py migrate

# Collect static files
docker-compose exec backend python manage.py collectstatic
```

## 📊 Monitoring

### Check Service Status
```bash
# View all services
docker-compose ps

# Check resource usage
docker stats
```

### View Logs
```bash
# All services
docker-compose logs

# Specific service
docker-compose logs backend
docker-compose logs frontend
docker-compose logs db
```

## 🆘 Need Help?

### Common Solutions:
1. **Services won't start**: Check if ports are available
2. **Database errors**: Run migrations again
3. **Frontend not loading**: Check if backend is running
4. **Permission issues**: Check Docker permissions

### Reset Everything:
```bash
# Stop and remove everything
docker-compose down -v

# Remove all images
docker system prune -a

# Start fresh
docker-compose up -d
```

## 🎉 Success!

If you can see the gym reservation system at http://localhost:3000, you're all set! The system includes:

- ✅ Public calendar view
- ✅ User authentication
- ✅ Reservation management
- ✅ Admin panel
- ✅ Mobile-responsive design
- ✅ Docker containerization

Happy coding! 🏋️‍♂️
