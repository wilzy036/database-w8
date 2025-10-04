# Optional script to seed the DB with sample data
from database import SessionLocal, engine, Base
import models

Base.metadata.create_all(bind=engine)

db = SessionLocal()
s1 = models.Student(first_name="Alice", last_name="Achieng", email="alice@example.com")
s2 = models.Student(first_name="Bob", last_name="Otieno", email="bob@example.com")
c1 = models.Course(title="Electronics", description="Basics of electronics")
c2 = models.Course(title="Avionics Systems", description="Introduction to avionics")

db.add_all([s1, s2, c1, c2])
db.commit()

# enroll Alice in Electronics
s1.courses.append(c1)
db.add(s1)
db.commit()
print('Seeded sample data.')
