# Flask Example Application with DevOps Setup

A web application developed with [Flask](http://flask.pocoo.org/) framework that demonstrates DevOps best practices, including different database configurations for development, staging, and production environments.

## Environment Configuration
- Development: Uses SQLite for simplicity
- Staging/Production: Uses PostgreSQL for better performance and scalability

The main purpose is to introduce how to implement the essential elements in web application with Flask, including

- URL Building

- Authentication with Sessions

- Template & Template Inheritance

- Error Handling

- Integrating with *Bootstrap*

- Interaction with Database (SQLite)

- Invoking static resources

For more basic knowledge of Flask, you can refer to [a tutorial on Tutorialspoint](https://www.tutorialspoint.com/flask/).


### Development Environment (SQLite)

- Step 1: Make sure you have Python

- Step 2: Install the requirements: `pip install -r requirements.txt`

- Step 3: Set the environment to development mode:
  - On Windows: `set FLASK_ENV=development`
  - On Linux/Mac: `export FLASK_ENV=development`

- Step 4: Go to this app's directory and run `python app.py`

The application will use SQLite databases stored in the `database_file` directory.

### Staging/Production Environment (PostgreSQL)

To run in staging or production mode (using PostgreSQL):

1. Install PostgreSQL and ensure it's running

2. Install the requirements: `pip install -r requirements.txt`

3. Set the following environment variables:
   - `FLASK_ENV=staging` or `FLASK_ENV=production`
   - `POSTGRES_USER=<your-postgres-username>`
   - `POSTGRES_PASSWORD=<your-postgres-password>`
   - `POSTGRES_HOST=<postgres-host>`
   - `POSTGRES_PORT=<postgres-port>`
   - `POSTGRES_DB=<database-name>`

4. Run with Gunicorn (for production):
   - `gunicorn -w 4 -b 0.0.0.0:8000 app:app`



## Details about This Toy App

There are three tabs in this toy app

- Public: this is a page which can be accessed by anyone, no matter if the user has logged in or not.

- Private: Only logged-in user can access this page. Otherwise the user will get a 401 error page.

- Admin Page: This part is only open to the user who logged in as "Admin". In this tab, the administrator can manage accounts (list, delete, or add).


A few accounts were set for testing, like admin (password: admin), test (password: 123456), etc. You can also delete or add accounts after you log in as admin.



## References

- http://flask.pocoo.org/

- https://www.tutorialspoint.com/flask/



## Credict
Image private.jpg: https://commons.wikimedia.org/wiki/File:(315-365)_Locked_(6149414678).jpg

Image public.jpg: https://commons.wikimedia.org/wiki/File:Drown%3F!_(131380682).jpg
