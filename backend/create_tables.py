
from app.core.database import Base, engine
from app.models.resume import Resume

print("Creating database tables...")

Base.metadata.create_all(bind=engine)

print("Database tables created successfully!")
