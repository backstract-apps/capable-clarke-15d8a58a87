from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class DoctorProfiles(BaseModel):
    user_id: Optional[int]=None
    specialty: Optional[str]=None
    fee: Optional[float]=None
    is_verified: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadDoctorProfiles(BaseModel):
    user_id: Optional[int]=None
    specialty: Optional[str]=None
    fee: Optional[float]=None
    is_verified: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Appointments(BaseModel):
    patient_user_id: Optional[int]=None
    doctor_profile_id: Optional[int]=None
    appointment_dt: Optional[Any]=None
    amount_paid: Optional[float]=None
    status: Optional[str]=None


class ReadAppointments(BaseModel):
    patient_user_id: Optional[int]=None
    doctor_profile_id: Optional[int]=None
    appointment_dt: Optional[Any]=None
    amount_paid: Optional[float]=None
    status: Optional[str]=None
    class Config:
        from_attributes = True


class AvailabilitySlots(BaseModel):
    doctor_profile_id: Optional[int]=None
    day_of_week: Optional[str]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadAvailabilitySlots(BaseModel):
    doctor_profile_id: Optional[int]=None
    day_of_week: Optional[str]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Notifications(BaseModel):
    user_id: Optional[int]=None
    type: Optional[str]=None
    message: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadNotifications(BaseModel):
    user_id: Optional[int]=None
    type: Optional[str]=None
    message: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostDoctorProfiles(BaseModel):
    user_id: Optional[int]=None
    specialty: Optional[str]=None
    fee: Optional[Any]=None
    is_verified: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAppointments(BaseModel):
    patient_user_id: Optional[int]=None
    doctor_profile_id: Optional[int]=None
    appointment_dt: Optional[str]=None
    amount_paid: Optional[Any]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotificationsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    type: Optional[str]=None
    message: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAvailabilitySlotsId(BaseModel):
    id: int = Field(...)
    doctor_profile_id: Optional[int]=None
    day_of_week: Optional[str]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostNotifications(BaseModel):
    user_id: Optional[int]=None
    type: Optional[str]=None
    message: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAvailabilitySlots(BaseModel):
    doctor_profile_id: Optional[int]=None
    day_of_week: Optional[str]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDoctorProfilesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    specialty: Optional[str]=None
    fee: Optional[Any]=None
    is_verified: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAppointmentsId(BaseModel):
    id: int = Field(...)
    patient_user_id: Optional[int]=None
    doctor_profile_id: Optional[int]=None
    appointment_dt: Optional[str]=None
    amount_paid: Optional[Any]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAppointmentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_appointments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for get_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAppointmentsIdQueryParams(BaseModel):
    """Query parameter validation for get_appointments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAvailabilitySlotsIdQueryParams(BaseModel):
    """Query parameter validation for get_availability_slots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDoctorProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_doctor_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAvailabilitySlotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_availability_slots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDoctorProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_doctor_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
