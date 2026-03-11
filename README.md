#  Engineering Document Management System (EDMS)

An Oil and Gas Engineering facility vault for managing engineering drawings, project specifications, and maintenance records with a focus on accountability, version control and paper work management- Some little issues which I Observed during my Industrial Training at an Oil and Gas company in 2022. 

<p align="center">
  <img src="screenshots/dashboard.png" width="800" alt="VaultEngr Dashboard">
</p>

<p align="center">
  <img src="screenshots/detail.png" width="800" alt="VaultEngr project detail">
</p>

##  Key Features of this Project
* **Automated Reference Generation:** Unique industrial numbering for each project (e.g., `NNPC/BN/2026/001`).
* **Audit Logging:** Real-time tracking of engineer activity and document access.
* **Responsive Dashboard:** Minimalist, functional UI built for field and office use.
* **Seed data:** For very fast prototyping and demo.
* **Containerized Architecture:** Fully Dockerized for seamless deployment.

## 🛠 Tech Stack
- **Backend:** Python 3.12, Django 5.0
- **Database:** SQLite
- **Frontend:** Tailwind CSS, Flowbite (Responsive UI)
- **DevOps:** Docker, Docker Compose

## Local Setup
1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Chimereya/vault-engr.git](https://github.com/Chimereya/vault-engr.git)
   cd nnpc-edms

2. ## Launch with docker
    ```bash
    docker-compose up --build
    
3. ## Initialize database
   ```bash
   docker-compose exec web python manage.py migrate
   docker-compose exec web python manage.py createsuperuser
   docker-compose exec web python seed_data.py



