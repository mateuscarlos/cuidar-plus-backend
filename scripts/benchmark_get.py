import time
import uuid
from sqlalchemy import create_engine, Column, String
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

class DummyModel(Base):
    __tablename__ = "dummy"
    id = Column(String, primary_key=True)
    name = Column(String)

engine = create_engine("sqlite:///:memory:")
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
session = Session()

# Add a row
dummy_id = str(uuid.uuid4())
session.add(DummyModel(id=dummy_id, name="Test"))
session.commit()

# Load into identity map
dummy = session.query(DummyModel).filter(DummyModel.id == dummy_id).first()

# Benchmark query.filter.first()
start = time.perf_counter()
for _ in range(1000):
    _ = session.query(DummyModel).filter(DummyModel.id == dummy_id).first()
end = time.perf_counter()
query_time = end - start

# Benchmark session.get()
start = time.perf_counter()
for _ in range(1000):
    _ = session.get(DummyModel, dummy_id)
end = time.perf_counter()
get_time = end - start

print(f"Query.filter.first() time: {query_time:.5f}s")
print(f"Session.get() time: {get_time:.5f}s")
print(f"Improvement: {(query_time - get_time) / query_time * 100:.2f}%")
