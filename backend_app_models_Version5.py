from sqlalchemy import Table, Column, Integer, String, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import relationship, declarative_base, sessionmaker
from sqlalchemy import create_engine
import datetime

DATABASE_URL = "sqlite:///./nodes.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
Base = declarative_base()
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

node_tags = Table(
    'node_tags', Base.metadata,
    Column('node_id', Integer, ForeignKey('nodes.id')),
    Column('tag_id', Integer, ForeignKey('tags.id'))
)

class Tag(Base):
    __tablename__ = 'tags'
    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)

class Group(Base):
    __tablename__ = 'groups'
    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)
    nodes = relationship('Node', back_populates='group')

class Node(Base):
    __tablename__ = 'nodes'
    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)
    host = Column(String, nullable=False)
    port = Column(Integer, default=31400)
    enabled = Column(Boolean, default=True)
    group_id = Column(Integer, ForeignKey('groups.id'))
    group = relationship('Group', back_populates='nodes')
    tags = relationship('Tag', secondary=node_tags)
    created_at = Column(DateTime, default=datetime.datetime.now)

class Alert(Base):
    __tablename__ = 'alerts'
    id = Column(Integer, primary_key=True)
    node_id = Column(Integer, ForeignKey('nodes.id'))
    type = Column(String)
    message = Column(String)
    timestamp = Column(DateTime, default=datetime.datetime.now)

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True)
    password_hash = Column(String)
    role = Column(String)
    logs = relationship('OpLog', back_populates='user')

class OpLog(Base):
    __tablename__ = 'oplogs'
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    action = Column(String)
    detail = Column(String)
    timestamp = Column(DateTime, default=datetime.datetime.now)
    user = relationship('User', back_populates='logs')

def init_db():
    Base.metadata.create_all(engine)