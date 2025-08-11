## Building a Secure, Logic-Driven Teacher Portal
Implement a custom authentication system that handles sessions, tokens, login, and logout. Then design a Teacher Portal where authenticated users (teachers) can add, update,
and delete student records. The portal should include proper access control so only authorized teachers can manage their students.

## Setup Instructions
1. **Clone the repository**
   ```bash
   git clone https://github.com/Sachin00303/Tailwebs.git
   cd Tailwebs
   ```
2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
    ```
4. **Run migrations**
   ```bash
    python manage.py makemigrations
    python manage.py migrate
   ```
5. Start the server
   ```bash
   python manage.py runserver
   ```
### Features
  - Custom User model
  
  - Secure password hashing using make_password and check_password
  
  - Session-based authentication using cookies
  
  - Custom login decorator to restrict access to authenticated users
  
  - Middleware to attach the authenticated user to each request
  
  - Login, Logout, and Registration pages
  - Student Datas CRUD opreation

### Challenges Faced
- Managing session tokens securely without Django’s default SessionMiddleware

### Approximate Time Taken
 - time taken : 8 hrs 
