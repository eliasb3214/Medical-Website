# Group 3 Web Project

## Contents
1. [Project Information](#project-information)
2. [Development Setup](#development-setup)
3. [Deployment](#deployment)
4. [Demo Application](#demo-application)

## Project Information

- Gitlab Repo: https://gitlab.com/csy2dawson23-24/410/section-3/2133544/group-3-web-project
- Project Members:
    - Nguyen Dang Minh - 2133544
    - Elias Dif - 2134380
    - Alexander Roxas - 2136838
- Group Number: 3

## Development Setup

Please follow the steps below to set up the development environment for the User Management Application:

1. Create a new branch from the main branch.
2. Install the necessary dependencies for the project.
3. Set up the database connection and configure the application settings.
4. Implement the login and access control feature for visitors and members.
5. Create the necessary models and database tables for user management.
6. Implement the registration functionality for visitors to create an account.
7. Implement the profile functionality for members, including name, email address, avatar, and list of API tokens.

## Deployment

To deploy the Application, please follow the steps below:

1. Set up a server environment with the necessary dependencies and configurations.
2. Clone the Gitlab repository: `https://gitlab.com/csy2dawson23-24/410/section-3/2133544/group-3-web-project`.
3. Install the required packages by running the following command in the project directory:
    ```
    pip install -r requirements.txt
    ```
4. Configure the database connection in the application settings.
5. Run the database migrations to create the necessary tables:
    ```
    flask --app AddressApp init-db
    ```
6. Start the application server:
    ```
    set FLASK_SECRET="KEY"
    flask run
    ```
7. Access the deployed User Management Application at [Link to the location where the demo application is deployed].

## Demo Application

The demo application is deployed at [Link to the location where the demo application is deployed].