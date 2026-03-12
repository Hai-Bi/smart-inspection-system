# Smart Inspection System
```markdown
A backend management system built with Django and Django REST Framework for smart inspection scenarios.  
It supports user authentication, device management, task assignment, issue reporting, and image upload.
```
## Tech Stack

- Python
- Django
- Django REST Framework
- MySQL
- JWT Authentication
- django-filter
- Pillow
- Postman

## Features

### 1. User Authentication
- User registration
- User login with JWT
- Get current user info

### 2. Device Management
- Create, retrieve, update, delete devices
- Search devices
- Filter by status and device type
- Pagination and ordering
- Only creator can update/delete device

### 3. Task Management
- Create inspection tasks
- Assign tasks to users
- Bind tasks to devices
- Filter by priority, status, assignee, device
- Only creator can update/delete task

### 4. Issue Management
- Report issues during inspection
- Bind issues to tasks and devices
- Filter by severity and status
- Upload issue images
- Only reporter can update/delete issue

## Project Structure

```text
smart_inspection_system/
├── apps/
│   ├── users/
│   ├── devices/
│   ├── tasks/
│   └── issues/
├── config/
├── media/
├── manage.py
├── requirements.txt
└── README.md
```



## Installation

Follow these steps to run the project locally.

### 1. Clone the repository

git clone https://github.com/your-username/smart_inspection_system.git    
cd smart_inspection_system

### 2. Create a virtual environment
Windows:   
python -m venv .venv  
.venv\Scripts\activate

macOS/Linux:  
python3 -m venv .venv  
source .venv/bin/activate

### 3.Install dependencies
pip install -r requirements.txt

### 4.Configure database
Update [config/settings.py]() with your MySQL database configuration.

### 5.Apply migrations
python manage.py makemigrations  
python manage.py migrate
### 6.Create superuser
python manage.py createsuperuser

### 7.Run the server
python manage.py runserver


## API Endpoints
### Auth

POST /api/users/register/  
POST /api/users/login/  
GET /api/users/me/

### Devices

GET /api/devices/  
POST /api/devices/  
GET /api/devices/{id}/  
PATCH /api/devices/{id}/    
DELETE /api/devices/{id}/

### Tasks

GET /api/tasks/ 
POST /api/tasks/    
GET /api/tasks/{id}/    
PATCH /api/tasks/{id}/  
DELETE /api/tasks/{id}/

### Issues

GET /api/issues/    
POST /api/issues/   
GET /api/issues/{id}/     
PATCH /api/issues/{id}/     
DELETE /api/issues/{id}/    

### Highlights

Modular Django project structure    
JWT-based authentication    
Object-level permission control 
Search, filter, pagination, and ordering support    
Issue image upload support  
Suitable for smart inspection / drone / industrial inspection scenarios