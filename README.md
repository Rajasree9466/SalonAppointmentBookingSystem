# Glow Like Moon Salon 🌙

## Salon Appointment Booking System

### 1. Project Overview

Glow Like Moon Salon is a web-based application developed to make salon appointment booking and management easier. The application allows customers to create accounts, explore salon services, choose their preferred stylist, and book appointments online.

It also provides a separate dashboard for salon managers to view customer bookings, search appointments, apply filters, and update booking statuses.

The main goal of this project is to reduce manual appointment management and provide a convenient booking experience for both customers and salon managers.

### 2. Technologies Used

**Frontend**

- Vue.js 3
- JavaScript
- HTML5
- CSS3
- Vite
- Axios

**Backend**

- Python
- Flask
- Flask-CORS

**Database**

- MongoDB

### 3. Application Features

#### Customer Features

- Customer registration and login.
- View available salon services.
- View available stylists.
- Select a service and preferred stylist.
- Choose appointment date and time.
- Book salon appointments.
- View personal appointment history.
- Check appointment status.

#### Manager Features

- Manager login.
- View all customer appointments.
- View customer names, service names, and stylist names.
- View appointment summary information.
- Search appointments by customer name.
- Filter appointments by stylist and date.
- Confirm customer bookings.
- Update appointments as completed or cancelled.

#### Additional Functionality

- Prevent duplicate active bookings for the same stylist, date, and time.
- Allow cancelled appointment slots to be booked again.
- Store customer and appointment information in MongoDB.

### 4. Available Salon Services

The application supports multiple salons, and each salon can offer its own services.

**Glow Like Moon Salon**

| Service   | Price |   Duration |
| --------- | ----: | ---------: |
| Haircut   |  ₹500 | 30 minutes |
| Hair Wash |  ₹300 | 20 minutes |
| Hair Spa  |  ₹800 | 45 minutes |

**Velvet Touch Studio**

| Service   | Price |   Duration |
| --------- | ----: | ---------: |
| Haircut   |  ₹500 | 30 minutes |
| Hair Wash |  ₹300 | 20 minutes |
| Hair Spa  |  ₹800 | 45 minutes |
| Pedicure  |  ₹600 | 45 minutes |
| Manicure  |  ₹400 | 30 minutes |

Customers see the services associated with the salon they select.

### 5. Project Structure

```text
SalonAppointmentBookingSystem/
│
├── backend/
│   ├── app.py
│   ├── auth_routes.py
│   ├── salon_routes.py
│   ├── appointment_routes.py
│   └── db.py
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── index.html
│
└── README.md
```

### 6. Requirements

Before running the application, install the following:

- Python 3
- Node.js and npm
- MongoDB
- Visual Studio Code (recommended)

### 7. Installation and Setup

#### Step 1: Clone the Repository

```bash
git clone https://github.com/Rajasree9466/SalonAppointmentBookingSystem.git
```

Navigate to the project directory:

```bash
cd SalonAppointmentBookingSystem
```

#### Step 2: Configure the Backend

Open a terminal and navigate to the backend directory:

```bash
cd backend
```

Create a Python virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Make sure MongoDB is running and the database connection settings are configured correctly.

Start the backend server:

```bash
python app.py
```

Backend URL:

```text
http://127.0.0.1:5000
```

#### Step 3: Configure the Frontend

Open a second terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install the frontend dependencies:

```bash
npm install
```

Start the Vue development server:

```bash
npm run dev
```

Frontend URL:

```text
http://localhost:5173/
```

### 8. Database Collections

MongoDB is used to store the application data.

The application uses the following collections:

- **users:** Stores customer and manager account information.
- **salons:** Stores salon details.
- **services:** Stores salon service names, prices, and durations.
- **stylists:** Stores stylist information.
- **appointments:** Stores customer booking details and appointment statuses.

### 9. Appointment Status

Appointments can have the following statuses:

- **Confirmed:** The manager has accepted the appointment.
- **Completed:** The service has been provided successfully.
- **Cancelled:** The appointment has been cancelled.

### 10. Future Improvements

The application can be enhanced further by introducing:

- Online payment facilities.
- Email and SMS appointment notifications.
- Customer feedback and rating options.
- Appointment rescheduling.
- More salon services and additional management features.

### 11. Conclusion

Glow Like Moon Salon is designed to simplify the process of booking and managing salon appointments. Customers can comfortably select services and stylists, while managers can monitor bookings and manage appointment statuses through a dedicated dashboard.

This project demonstrates the practical use of Vue.js, MongoDB and Python Flask to develop a full-stack web application.
