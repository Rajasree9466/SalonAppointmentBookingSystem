# SOFTWARE ENGINEER INTERNSHIP ASSESSMENT

# Salon Appointment Booking System

## Multi-Salon Appointment Booking and Management Platform

**Salons Included:**

1. Glow Like Moon Salon 🌙
2. Velvet Touch Studio

**Developer:** Rajasree  
**Technology Stack:** Vue.js, Flask, Python, MongoDB, Bootstrap 5  
**Project Type:** Full-Stack Web Application

---

# Part A – Problem Understanding

## 1. Project Introduction

Managing appointments manually can become difficult when salons receive bookings from multiple customers. Customers may need to contact a salon to ask about services, available stylists, and appointment timings. Salon staff may also find it challenging to maintain booking records and handle appointment changes.

To make this process more organised, I developed a web-based Salon Appointment Booking System that supports multiple salons through one application.

The application currently includes two salons:

- **Glow Like Moon Salon**
- **Velvet Touch Studio**

Customers can select either salon, explore its services, choose a stylist, and book an appointment. Salon managers have a separate dashboard where they can view and manage appointments belonging to their respective salons.

The main objective is to provide customers with a convenient booking process and help salon managers maintain appointment information in an organised way.

## 2. Application Users

The application supports two main user roles.

### 2.1 Customer

Customers can:

- Register for a new account.
- Log in using their credentials.
- View the available salons.
- Select Glow Like Moon Salon or Velvet Touch Studio.
- Browse services offered by the selected salon.
- Choose a preferred stylist.
- Select an appointment date and time.
- Book an appointment.
- View their own appointment records.
- Check appointment statuses.

### 2.2 Salon Manager

Managers can:

- Log in through the manager interface.
- Open their salon's dashboard.
- View appointments associated with their salon.
- View appointment summary information.
- Search for appointment records.
- Apply available filters.
- View appointments by status.
- Update appointment statuses.

## 3. Salons and Available Services

The application contains two salons with their respective service information.

### 3.1 Glow Like Moon Salon

| Service   | Price |   Duration |
| --------- | ----: | ---------: |
| Haircut   |  ₹500 | 30 minutes |
| Hair Wash |  ₹300 | 20 minutes |
| Hair Spa  |  ₹800 | 45 minutes |

### 3.2 Velvet Touch Studio

| Service   | Price |   Duration |
| --------- | ----: | ---------: |
| Haircut   |  ₹500 | 30 minutes |
| Hair Wash |  ₹300 | 20 minutes |
| Hair Spa  |  ₹800 | 45 minutes |
| Pedicure  |  ₹600 | 45 minutes |
| Manicure  |  ₹400 | 30 minutes |

Customers can select a salon and choose from the services available for that salon.

## 4. Purpose and Benefits

The application is intended to improve the way salon appointments are handled.

Its main benefits include:

- Customers can make appointments online.
- Customers can choose between two salons.
- Customers can select their preferred service and stylist.
- Appointment information is maintained digitally.
- Managers can access booking information through a dashboard.
- Search and filtering help managers locate appointments.
- Separate user roles help organise customer and manager access.
- Multiple salons can be managed through one application.

---

# Part B – Application Workflow and Diagrams

## 1. Customer Registration and Login

Customers need an account to use the booking features.

A new customer can register by entering the required information. After registration, the customer can log in using their account credentials.

The application processes the submitted information and provides access after successful authentication.

### Workflow Steps

1. The customer opens the application.
2. The customer chooses the registration or login option.
3. A new customer enters the required registration details.
4. The application processes the registration information.
5. After successful registration, the customer proceeds to the login page.
6. The customer enters their credentials.
7. The application verifies the submitted details.
8. After successful login, the customer dashboard is displayed.
9. If the credentials are incorrect, an error message is displayed.

### Customer Registration and Login Diagram

```mermaid
flowchart TD
    A([Start]) --> B[Open Application]
    B --> C{Account Exists?}
    C -- No --> D[Enter Registration Details]
    D --> E[Validate Information]
    E --> F{Information Valid?}
    F -- No --> D
    F -- Yes --> G[Create Customer Account]
    G --> H[Open Login Page]
    C -- Yes --> H
    H --> I[Enter Login Credentials]
    I --> J{Credentials Correct?}
    J -- No --> K[Display Login Error]
    K --> I
    J -- Yes --> L[Open Customer Dashboard]
    L --> M([End])
```

## 2. Customer Appointment Booking

The booking process allows customers to choose a salon, service, stylist, date, and time.

The application checks the selected appointment slot before saving the booking.

### Workflow Steps

1. The customer logs in to the application.
2. The customer opens the booking page.
3. The customer selects Glow Like Moon Salon or Velvet Touch Studio.
4. The customer selects a service offered by that salon.
5. The customer chooses a preferred stylist.
6. The customer selects an appointment date and time.
7. The application checks the selected time slot.
8. If the slot is unavailable, the customer selects another time.
9. If the slot is available, the appointment information is saved.
10. The customer can view the booking in the My Appointments section.

### Appointment Booking Diagram

```mermaid
flowchart TD
    A([Start]) --> B[Open Booking Page]
    B --> C[Select Salon]
    C --> D[Select Salon Service]
    D --> E[Choose Stylist]
    E --> F[Choose Appointment Date and Time]
    F --> G[Check Slot Availability]
    G --> H{Slot Available?}
    H -- No --> I[Display Unavailable Message]
    I --> F
    H -- Yes --> J[Save Appointment]
    J --> K[Display Booking Information]
    K --> L[View My Appointments]
    L --> M([End])
```

## 3. Manager Login and Appointment Viewing

The manager interface is separate from the customer interface.

After a manager logs in, the application verifies the account and retrieves appointment information associated with the manager's salon.

### Workflow Steps

1. The manager opens the manager login page.
2. The manager enters login credentials.
3. The application verifies the submitted information.
4. The application checks the manager's role.
5. The manager dashboard opens after successful verification.
6. The application retrieves appointments belonging to the manager's salon.
7. The manager can view appointment information.
8. The manager can search and filter appointment records.

### Manager Dashboard Diagram

```mermaid
flowchart TD
    A([Start]) --> B[Open Manager Login]
    B --> C[Enter Login Details]
    C --> D[Verify Credentials]
    D --> E{Valid Manager Account?}
    E -- No --> F[Display Error Message]
    F --> B
    E -- Yes --> G[Identify Manager Salon]
    G --> H[Retrieve Salon Appointments]
    H --> I[Open Manager Dashboard]
    I --> J[Display Appointment Information]
    J --> K[Search or Apply Filters]
    K --> L[Display Matching Records]
    L --> M([End])
```

## 4. Manager Appointment Status Update

Managers can update the status of an appointment based on its progress.

The available statuses include Confirmed, Completed, and Cancelled.

### Workflow Steps

1. The manager opens the appointment dashboard.
2. The manager selects an appointment.
3. The manager chooses the required status.
4. The application receives the update request.
5. The application checks the manager's access.
6. If the request is valid, the appointment status is updated.
7. The dashboard displays the latest appointment information.

### Appointment Status Update Diagram

```mermaid
flowchart TD
    A([Start]) --> B[Open Appointment Dashboard]
    B --> C[Select Appointment]
    C --> D[Choose New Status]
    D --> E[Submit Update Request]
    E --> F[Verify Manager Access]
    F --> G{Access Allowed?}
    G -- No --> H[Display Access Error]
    G -- Yes --> I[Validate New Status]
    I --> J[Update Appointment Information]
    J --> K[Refresh Dashboard]
    K --> L([End])
```

## 5. Appointment Status Information

The application uses the following appointment statuses:

| Status    | Description                         |
| --------- | ----------------------------------- |
| Confirmed | The appointment has been confirmed. |
| Completed | The appointment has been completed. |
| Cancelled | The appointment has been cancelled. |

---

# Part C – Technical Design

## 1. Technology Stack

The project uses the following technologies.

| Technology  | Purpose                                |
| ----------- | -------------------------------------- |
| Vue.js      | Frontend development                   |
| Python      | Backend programming                    |
| Flask       | Backend API development                |
| MongoDB     | Database management                    |
| Bootstrap 5 | Responsive interface styling           |
| Axios       | Frontend and backend communication     |
| Vite        | Frontend development and build process |

## 2. Reasons for Selecting These Technologies

### Vue.js

Vue.js is used to build the frontend interface. Its component-based structure helps organise different pages and application features.

### Python and Flask

Python is used to implement backend operations. Flask provides a lightweight framework for creating API routes and handling requests from the frontend.

### MongoDB

MongoDB stores the information required by the application. Its document-based structure is used for storing users, salons, services, stylists, and appointments.

### Bootstrap 5

Bootstrap 5 helps create the application's layout and styling. Responsive design features help the interface adapt to different screen sizes.

### Axios

Axios is used to send HTTP requests from the Vue.js frontend to the Flask backend.

### Vite

Vite is used to run the frontend development server and generate the production build.

## 3. Application Architecture

The application is organised into three main layers.

### 3.1 Frontend Layer

The frontend is developed using Vue.js.

It provides:

- Customer registration and login pages.
- Customer booking pages.
- Salon and service selection.
- My Appointments page.
- Manager login.
- Manager dashboard.
- Appointment search and filtering.

### 3.2 Backend Layer

The backend is developed using Python and Flask.

It is responsible for:

- Receiving frontend requests.
- Processing application operations.
- Handling authentication.
- Checking user roles and permissions.
- Managing appointment operations.
- Communicating with MongoDB.

### 3.3 Database Layer

MongoDB stores the application's information.

The database contains separate collections for users, salons, services, stylists, and appointments.

### General Request Flow

1. A user performs an action in the frontend.
2. Axios sends the request to the Flask backend.
3. Flask processes the request.
4. The backend communicates with MongoDB when data needs to be retrieved or changed.
5. The backend sends a response.
6. The frontend displays the result.

## 4. Database Design

The application uses MongoDB collections to organise its data.

### 4.1 Users Collection

This collection stores customer and manager account information.

Typical information includes:

- User identifier.
- Name.
- Email address.
- Password information.
- User role.
- Salon association for managers, where applicable.

### 4.2 Salons Collection

This collection stores information about the available salons.

Typical information includes:

- Salon identifier.
- Salon name.
- Other salon details.

The two salons currently included are:

- Glow Like Moon Salon.
- Velvet Touch Studio.

### 4.3 Services Collection

This collection stores the services offered by each salon.

Typical information includes:

- Service identifier.
- Salon identifier.
- Service name.
- Service price.
- Service duration.

### 4.4 Stylists Collection

This collection stores information about salon stylists.

Typical information includes:

- Stylist identifier.
- Salon identifier.
- Stylist name.

### 4.5 Appointments Collection

This collection stores customer booking details.

Typical information includes:

- Appointment identifier.
- Customer identifier.
- Salon identifier.
- Service identifier.
- Stylist identifier.
- Appointment date.
- Appointment time.
- Appointment status.

The identifiers allow the application to connect appointments with their related customer, salon, service, and stylist records.

## 5. Backend API Design

The Flask backend provides API operations used by the frontend.

The main operations include:

- Customer registration.
- Customer login.
- Manager login.
- Retrieving salon information.
- Retrieving services.
- Retrieving stylists.
- Creating appointments.
- Retrieving customer appointments.
- Retrieving manager appointment information.
- Searching and filtering appointments.
- Updating appointment statuses.

The frontend communicates with these backend operations using HTTP requests.

## 6. Authentication and Role-Based Access

The application separates customers and managers using different user roles.

Customers use their accounts to access booking features and view their own appointment information.

Managers use the manager interface to view and manage appointments associated with their salon.

Authentication and role checks are handled by the backend for protected operations. The manager's salon association is also important for restricting access to the correct salon's information.

## 7. Appointment Availability

Appointment availability is an important part of the booking process.

Before an appointment is saved, the application needs to check whether the selected stylist and time slot are already occupied.

This check helps reduce conflicting bookings. Availability should also be enforced by the backend because frontend validation alone cannot prevent conflicting requests.

## 8. User Interface and Responsiveness

The application has separate interfaces for customers and managers.

The customer interface focuses on registration, login, salon selection, service selection, stylist selection, and appointment booking.

The manager interface focuses on appointment summaries, appointment lists, searching, filtering, and status updates.

Bootstrap 5 and custom CSS are used to support different screen sizes and make the interface usable on desktop and mobile devices.

---

# Part D – Functional Modules

## 1. Customer Module

The customer module provides the main booking features.

Its functionality includes:

- Customer registration.
- Customer login.
- Viewing available salons.
- Selecting a salon.
- Viewing available services.
- Selecting a stylist.
- Choosing appointment dates and times.
- Creating appointments.
- Viewing personal appointment records.

## 2. Manager Module

The manager module provides appointment management features.

Its functionality includes:

- Manager login.
- Accessing the manager dashboard.
- Viewing salon appointments.
- Viewing appointment summary information.
- Searching appointment records.
- Applying filters.
- Viewing appointment status categories.
- Updating appointment statuses.

## 3. Backend Module

The backend handles API requests and application logic.

Its responsibilities include:

- Processing frontend requests.
- Handling authentication.
- Checking user roles.
- Managing appointment operations.
- Communicating with MongoDB.
- Returning responses to the frontend.

## 4. Database Module

The database module stores the information used by the application.

It uses separate collections for:

- Users.
- Salons.
- Services.
- Stylists.
- Appointments.

## 5. Frontend and Backend Integration

The Vue.js frontend communicates with the Flask backend through Axios.

When customers book appointments or managers update appointment information, the frontend sends requests to the backend.

The backend processes the requests and returns responses that the frontend uses to update the displayed information.

---

# Part E – Testing and Validation

## 1. Purpose of Testing

Testing helps determine whether the application behaves correctly when users perform different operations.

The application needs to be checked with valid information, incorrect information, different user roles, appointment conflicts, and different screen sizes.

## 2. Functional Test Cases

| No. | Test Scenario                              | Expected Result                                                          |
| --- | ------------------------------------------ | ------------------------------------------------------------------------ |
| 1   | Register a new customer                    | A new account should be created.                                         |
| 2   | Register using an existing email           | Duplicate registration should be rejected.                               |
| 3   | Log in with correct credentials            | The appropriate dashboard should open.                                   |
| 4   | Log in with incorrect credentials          | Access should be denied.                                                 |
| 5   | Open the salon selection page              | Both available salons should be displayed.                               |
| 6   | Select Glow Like Moon Salon                | Services associated with that salon should be displayed.                 |
| 7   | Select Velvet Touch Studio                 | Services associated with that salon should be displayed.                 |
| 8   | Select a service and stylist               | The selected information should be used in the booking process.          |
| 9   | Book an available appointment              | The appointment should be saved.                                         |
| 10  | Try booking an occupied stylist time slot  | The duplicate booking should be rejected.                                |
| 11  | Open My Appointments                       | The customer's appointment records should be displayed.                  |
| 12  | Log in as a salon manager                  | The manager dashboard should open.                                       |
| 13  | View appointments as a manager             | Appointments belonging to that manager's salon should be displayed.      |
| 14  | Try accessing another salon's appointments | Unauthorised access should be prevented.                                 |
| 15  | Update an appointment status               | The updated status should be displayed.                                  |
| 16  | View appointments when no records exist    | An appropriate empty-state message should appear.                        |
| 17  | Open the application on a smaller screen   | The interface should remain usable without unwanted horizontal overflow. |
| 18  | Cancel an appointment                      | The appointment should display the Cancelled status.                     |

## 3. Verification Performed During Development

The following development operations and checks were performed:

- Customer registration and login were tested.
- Salon selection was tested.
- Service and stylist selection were tested.
- Customer appointment booking was tested.
- The My Appointments page was tested.
- The manager dashboard was tested.
- Appointment listing was tested.
- Appointment status updating was tested.
- The frontend production build completed successfully.
- The Python compilation check completed without reported syntax errors.

The remaining edge cases in the test table should be verified separately before submission. A test should only be marked as successful after its result has been checked.

## 4. Error Handling

The application should provide clear feedback when an operation cannot be completed.

Examples include:

- Incorrect login information.
- Invalid registration details.
- Missing booking information.
- Unavailable appointment time.
- Unauthorised access.
- Unsuccessful appointment updates.

Clear error messages help users understand the problem and decide what to do next.

---

# Conclusion

The Salon Appointment Booking System is a full-stack web application developed to make appointment management more convenient for customers and salon managers.

The application currently supports two salons: Glow Like Moon Salon and Velvet Touch Studio.

Customers can register, log in, choose a salon, select services and stylists, book appointments, and view their booking information.

Salon managers have a separate dashboard where they can view appointments, search and filter records, and update appointment statuses.

Developing this project provided practical experience in frontend development, backend API creation, database integration, authentication, and application testing.

It also demonstrated how Vue.js, Python, Flask, and MongoDB can be used together to develop a web-based application.

## Future Improvements

The application can be extended with additional features in future versions, such as:

- Online payment integration.
- Email and SMS appointment notifications.
- Appointment rescheduling.
- Calendar-based appointment management.
- More detailed reports for salon managers.
- Cloud deployment.

These features can be considered as future improvements to the existing application.
