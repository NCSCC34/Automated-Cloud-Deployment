\# CloudOps Scope

\### Automated Cloud Deployment and Monitoring System Using DevOps



\## Project Overview



CloudOps Scope is a Python-based web application that automates application deployment and monitors application health using DevOps tools and practices.



The project aims to reduce manual deployment effort, improve reliability, and provide real-time application status monitoring.



\## Technologies Used



\- \*\*Python\*\* – Application development

\- \*\*Flask\*\* – Web framework

\- \*\*Git \& GitHub\*\* – Version control and source code management

\- \*\*Docker\*\* – Application containerization

\- \*\*GitHub Actions\*\* – CI/CD automation

\- \*\*Pytest\*\* – Application testing

\- \*\*Gmail SMTP\*\* – Email notifications

\- \*\*HTML \& CSS\*\* – User interface



\## Key Features



\- Automated application build and deployment workflow.

\- Docker-based application containerization.

\- Application health check endpoint.

\- Monitoring dashboard displaying application status.

\- Automatic detection of application availability.

\- Email alerts when the application goes offline.

\- Recovery email notification when the application becomes available again.

\- Deployment information and status display.

\- Automated testing through GitHub Actions.



\## Project Structure



```text

CloudOps-Scope/

│

├── .github/

│   └── workflows/

│       └── deploy.yml

│

├── app/

│   ├── templates/

│   ├── static/

│   ├── \_\_init\_\_.py

│   └── routes.py

│

├── monitor/

│   ├── monitor.py

│   └── alerts.py

│

├── tests/

│

├── .dockerignore

├── .env.example

├── .gitignore

├── Dockerfile

├── README.md

├── requirements.txt

└── run.py

```



\## Installation and Execution



1\. Clone the repository:



```bash

git clone https://github.com/NCSCC34/CloudOps-Scope.git

```



2\. Open the project directory:



```bash

cd CloudOps-Scope

```



3\. Create a virtual environment:



```bash

python -m venv .venv

```



4\. Activate the virtual environment on Windows:



```powershell

.venv\\Scripts\\activate

```



5\. Install dependencies:



```bash

pip install -r requirements.txt

```



6\. Configure the environment variables using `.env.example` as a reference. Keep actual credentials in `.env` and never upload that file to GitHub.



7\. Start the application:



```bash

python run.py

```



8\. Open the application in your browser using the local address configured by the application.



\## Docker Deployment



Build the Docker image:



```bash

docker build -t cloudops-scope .

```



Run the container:



```bash

docker run -d -p 5000:5000 --name cloudops-scope-container cloudops-scope

```



\## CI/CD Pipeline



CloudOps Scope uses GitHub Actions to automate the development workflow.



The pipeline performs:



1\. Source code checkout.

2\. Python environment setup.

3\. Dependency installation.

4\. Automated testing using Pytest.

5\. Docker image build.

6\. Docker image push to Docker Hub.



\## Monitoring and Email Alerts



The monitoring module periodically checks the application's health endpoint.



\- Sends an email notification when the application becomes unavailable.

\- Sends a recovery notification when the application becomes available again.

\- Displays application availability through the monitoring dashboard.



\## Docker Hub



Docker image repository:



https://hub.docker.com/r/naveen088/cloudops-scope



\## GitHub Repository



https://github.com/NCSCC34/CloudOps-Scope



\## Conclusion



CloudOps Scope demonstrates how DevOps tools and practices can be used to automate application deployment, perform continuous integration, monitor application health, and send automated email notifications.

