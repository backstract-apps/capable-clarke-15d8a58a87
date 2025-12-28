from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class DoctorProfiles(Base):
    __tablename__ = 'doctor_profiles'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    specialty = Column(String, primary_key=False )
    fee = Column(Float, primary_key=False )
    is_verified = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Appointments(Base):
    __tablename__ = 'appointments'
    id = Column(Integer, primary_key=True, autoincrement=True )
    patient_user_id = Column(Integer, primary_key=False )
    doctor_profile_id = Column(Integer, primary_key=False )
    appointment_dt = Column(DateTime, primary_key=False )
    amount_paid = Column(Float, primary_key=False )
    status = Column(String, primary_key=False )


class AvailabilitySlots(Base):
    __tablename__ = 'availability_slots'
    id = Column(Integer, primary_key=True, autoincrement=True )
    doctor_profile_id = Column(Integer, primary_key=False )
    day_of_week = Column(String, primary_key=False )
    start_time = Column(String, primary_key=False )
    end_time = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Notifications(Base):
    __tablename__ = 'notifications'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    type = Column(String, primary_key=False )
    message = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


