javljam Vam u vezi izbora teme za projektni zadatak iz predmeta Projektovanje informacionih sistema u internet okruženju. Trenutno radim na praktičnom dijelu diplomskog rada kod profesora Risojevića pod nazivom "Procjena dubine na slikama". Želim da se raspitam o mogućnosti izbora projektnog zadatka koji bi koristio treniranu neuronsku mrežu kao servis. Korisnik bi mogao da upload-uje sliku (ili batch slika), a kao rezultat bi dobio procesiranu sliku. Naravno, nastojao bih da ispoštujem tehnologije obrađene na predavanjima, gdje bi sistem bio realizovan pomoću mikroservisne arhitekture, gdje bi neki od mikroservisa mogli da budu: frontend, servis za upload, obradu, autentifikaciju, notifikacije, i tako dalje. Ukoliko je ova tema zadovoljavajuća, otvoren sam za bilo kakve dodatne sugestije.


Login?
	- Authentication
	- OAuth2
Register?
	- account details, email
	- register via gmail :)
 
USER:
Choose a model
Upload image
	- One or more
	- Send
	- Wait for response
	- Notification (via email)
	- Download result images to local machine
	- Have them saved in cloud, account (for later access)
ADMIN (OPTIONAL):
	- Manage models
	- Links with model description, for fun ...

Docker, Kubernetes, MQ (Rabbit or Kafka)
Angular frontend
Restful endpoints (Spring for redirection):
	Spring and Flask/Django for backend services
MySQL database

REUSE -> Projekat iz IP-a (komponenta za login i registraciju...)

- microservice architecture
- statistics -> optional, for fun

1. Learn about Docker, Kubernetes, and MQ
	1.1. Learn about OAuth2. JWT ? Gmail registration? 
2. Make a conceptual diagram of the services and their interactions
	2.1. Make a database schema
3. Create project with necessary dependencies. GitHub repository.
	3.1. JPA mapping, create necessary Interfaces, Abstract classes for easier development (IP)
4. Start implementing functionality (parallel, iterative)
5. Finish -> Deadline 20.4.2025.