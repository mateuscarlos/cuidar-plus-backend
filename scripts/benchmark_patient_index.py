import time
import uuid
import random
from sqlalchemy import create_engine, Column, String, text
from sqlalchemy.orm import sessionmaker, declarative_base

Base = declarative_base()

class Patient(Base):
    __tablename__ = 'patients'
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    caregiver_id = Column(String(36), nullable=False)
    full_name = Column(String, default="Test Patient")

def run_benchmark():
    # Use in-memory SQLite
    engine = create_engine('sqlite:///:memory:')
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    session = Session()

    print("Generating 10,000 patients across 100 caregivers...")
    caregivers = [str(uuid.uuid4()) for _ in range(100)]
    patients = []
    for _ in range(10000):
        patients.append(Patient(
            caregiver_id=random.choice(caregivers)
        ))
    session.add_all(patients)
    session.commit()
    print("Data generation complete.")

    # Warmup
    print("Warming up...")
    for _ in range(10):
        cg_id = random.choice(caregivers)
        session.query(Patient).filter(Patient.caregiver_id == cg_id).all()

    def benchmark_query(iterations=1000):
        start_time = time.time()
        for _ in range(iterations):
            cg_id = random.choice(caregivers)
            session.query(Patient).filter(Patient.caregiver_id == cg_id).all()
        end_time = time.time()
        return end_time - start_time

    print("\nBenchmarking WITHOUT index...")
    time_without = benchmark_query()
    print(f"Time without index: {time_without:.4f}s")

    print("\nCreating index on caregiver_id...")
    session.execute(text("CREATE INDEX ix_patients_caregiver_id ON patients (caregiver_id)"))
    session.commit()

    print("Benchmarking WITH index...")
    time_with = benchmark_query()
    print(f"Time with index: {time_with:.4f}s")

    if time_without > 0:
        improvement = (time_without - time_with) / time_without * 100
        print(f"\nImprovement: {improvement:.2f}%")
    else:
        print("\nCould not calculate improvement (time_without was 0).")

if __name__ == "__main__":
    run_benchmark()
