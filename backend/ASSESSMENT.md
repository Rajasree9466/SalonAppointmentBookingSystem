# Salon Appointment Booking System

## Software Engineer Internship Assessment

**Project Name:** Glow Like Moon Salon  
**Technology Stack:** Vue.js, Flask, Python, MongoDB, Bootstrap 5  
**Developer:** Rajasree

---

# Part A – Problem Understanding

## 1. Problem Statement

Many salons manage customer appointments manually through phone calls, messages, or physical registers. This process can lead to scheduling conflicts, incorrect records, and difficulty tracking appointments.

The Salon Appointment Booking System provides an online platform where customers can book appointments and salon managers can manage bookings efficiently.

## 2. User Types

### Customer

- Register and log in to the application.
- View available salons.
- Select services and preferred stylists.
- Choose appointment dates and times.
- Book appointments online.
- View their appointment history and status.

### Salon Manager

- Log in to the manager dashboard.
- View appointments belonging to their salon.
- Search appointments.
- Filter appointments by date and stylist.
- View appointments by status.
- Update appointment statuses.

## 3. Why Online Booking?

- Reduces manual appointment management.
- Makes booking more convenient for customers.
- Helps avoid scheduling conflicts.
- Improves appointment tracking.
- Saves time for salon managers.

---

# Part B – Application Workflow

## 1. Customer Registration and Login

1. Customer opens the application.
2. Customer selects the registration option.
3. Customer enters the required details.
4. Backend validates the information.
5. Customer account is created.
6. Customer logs in using their credentials.
7. Backend verifies the credentials and provides authentication.
8. Customer accesses the booking dashboard.

## 2. Customer Appointment Booking

1. Customer logs in.
2. Customer selects a salon.
3. Available services and stylists are displayed.
4. Customer selects a service and stylist.
5. Customer selects a date and time.
6. Backend validates the booking details.
7. Backend checks whether the selected stylist's time slot is already booked.
8. If available, the appointment is stored in MongoDB.
9. Customer receives a booking confirmation.
10. Appointment appears under My Appointments.

## 3. Manager Login and Appointment Management

1. Manager logs in using manager credentials.
2. Backend verifies the manager's identity and role.
3. Manager dashboard displays appointments belonging to the manager's salon.
4. Manager can search and filter appointments.
5. Manager can view appointment details.
6. Manager can update appointment status.
7. Updated status is saved in MongoDB and reflected in the customer dashboard.

## 4. Appointment Statuses

- **Confirmed:** Appointment is successfully booked.
- **Completed:** Customer's appointment has been completed.
- **Cancelled:** Appointment has been cancelled.

---

# Part C – System Architecture and Technical Design

## 1. Technology Stack

| Technology   | Purpose                    |
| ------------ | -------------------------- |
| Vue.js       | Frontend development       |
| HTML and CSS | Page structure and styling |
| Bootstrap 5  | Responsive user interface  |
| JavaScript   | Frontend functionality     |
| Python       | Backend programming        |
| Flask        | REST API development       |
| MongoDB      | Database                   |
| Axios        | Frontend API communication |

## 2. System Architecture

The application follows a client-server architecture.

**Frontend:** Vue.js provides the customer booking interface and manager dashboard.

**Backend:** Flask handles authentication, booking requests, appointment management, and validation.

**Database:** MongoDB stores users, salons, services, stylists, and appointments.

**Communication:** Axios sends HTTP requests from the frontend to the Flask backend.

## 3. Database Design

The application uses the following collections:

### Users

Stores customer and manager account information.

Important fields:

- Name
- Email
- Password (stored securely as a hash)
- Role
- Salon ID for managers

### Salons

Stores salon information.

Important fields:

- Salon ID
- Salon name
- Manager email

### Services

Stores services offered by salons.

Important fields:

- Service ID
- Salon ID
- Service name
- Price
- Duration

### Stylists

Stores salon stylist information.

Important fields:

- Stylist ID
- Salon ID
- Stylist name

### Appointments

Stores customer booking information.

Important fields:

- Appointment ID
- Customer ID
- Salon ID
- Service ID
- Stylist ID
- Date
- Time
- Status

## 4. API Design

The backend provides REST API endpoints for the following operations:

| Endpoint                        | Method | Purpose                                   |
| ------------------------------- | ------ | ----------------------------------------- |
| `/api/appointments`             | POST   | Create appointment                        |
| `/api/appointments`             | GET    | Retrieve customer or manager appointments |
| `/api/appointments/<id>/status` | PATCH  | Update appointment status                 |
| `/api/salons`                   | GET    | Retrieve available salons                 |
| `/api/salons/<id>/services`     | GET    | Retrieve salon services                   |
| `/api/salons/<id>/stylists`     | GET    | Retrieve salon stylists                   |

Authentication endpoints are also provided for user registration and login.

## 5. Authentication and Authorization

- Users register and log in using their credentials.
- Passwords are stored securely using password hashing.
- Authentication tokens are used for protected API requests.
- Customer and manager roles have different permissions.
- Only managers can update appointment statuses.
- Managers can access appointments belonging to their own salon.

## 6. Double Booking Prevention

Before creating an appointment, the backend checks whether the selected stylist already has an appointment at the same date and time.

If the time slot is occupied and the existing appointment is not cancelled, the system rejects the new booking.

This helps prevent duplicate bookings.

## 7. User Interface and Responsiveness

The application uses Vue.js and Bootstrap 5 to provide a simple and responsive interface.

The layout supports desktop and mobile screens. Forms, dashboard cards, filters, and appointment tables are organized to make the application easy to use.

---

# Part D – Implemented Modules and Features

## 1. Authentication Module

- Customer registration and login.
- Manager registration and login.
- Role-based access.

## 2. Customer Module

- Salon selection.
- Service selection.
- Stylist selection.
- Appointment date and time selection.
- Appointment booking.
- My Appointments page.

## 3. Manager Module

- Manager dashboard.
- Appointment summary cards.
- Appointment listing.
- Customer and service information.
- Search functionality.
- Date and stylist filters.
- Status-based tabs.
- Appointment status updates.

## 4. Database Module

- MongoDB collections for application data.
- Relationships between salons, services, stylists, users, and appointments.
- Storage and retrieval of appointment information.

---

# Part E – Testing and Validation

The following test cases are relevant to the application.

| Test Case                                | Expected Result                  |
| ---------------------------------------- | -------------------------------- |
| Customer registration with valid details | Account created                  |
| Login with valid credentials             | User logged in                   |
| Login with incorrect credentials         | Error displayed                  |
| Booking with missing fields              | Validation error                 |
| Booking an occupied stylist time slot    | Booking rejected                 |
| Successful appointment booking           | Appointment saved                |
| Customer views appointments              | Own appointments displayed       |
| Manager views appointments               | Own salon appointments displayed |
| Manager updates status                   | Status saved in database         |
| Customer checks updated status           | Updated status displayed         |
| Search appointments                      | Matching results displayed       |
| Filter by date and stylist               | Matching appointments displayed  |
| No matching appointments                 | No appointments found message    |

## Testing Performed

The following functionality has been tested during development:

- Customer login and booking flow.
- Selection of different salons, services, and stylists.
- Customer appointment listing.
- Manager dashboard and appointment listing.
- Manager appointment status update.
- Updated appointment status reflected in the customer dashboard.
- Manager dashboard summary counts after status update.

Other validation and edge-case tests should be completed as part of final verification.

---

# Conclusion

The Salon Appointment Booking System provides an online solution for salon appointment scheduling and management.

It allows customers to book appointments conveniently and enables managers to manage appointments through a separate dashboard.

The project demonstrates the use of frontend development, backend API development, database integration, authentication, role-based access control, and responsive UI design.

**Future Improvements:**

- Online payment integration.
- Appointment reminders.
- Customer reviews and ratings.
- Advanced appointment scheduling.
- Email and SMS notifications.
