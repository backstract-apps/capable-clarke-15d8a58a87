from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def post_doctor_profiles(db: Session, raw_data: schemas.PostDoctorProfiles):
    user_id: int = raw_data.user_id
    specialty: str = raw_data.specialty
    fee: float = raw_data.fee
    is_verified: int = raw_data.is_verified
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "fee": fee,
        "user_id": user_id,
        "specialty": specialty,
        "is_verified": is_verified,
        "created_at_dt": created_at_dt,
    }
    new_doctor_profiles = models.DoctorProfiles(**record_to_be_added)
    db.add(new_doctor_profiles)
    db.commit()
    # db.refresh(new_doctor_profiles)
    doctor_profiles_inserted_record = new_doctor_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"doctor_profiles_inserted_record": doctor_profiles_inserted_record},
    }
    return res


async def get_notifications(db: Session):

    query = db.query(models.Notifications)

    notifications_all = query.all()
    notifications_all = (
        [new_data.to_dict() for new_data in notifications_all]
        if notifications_all
        else notifications_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_all": notifications_all},
    }
    return res


async def post_appointments(db: Session, raw_data: schemas.PostAppointments):
    patient_user_id: int = raw_data.patient_user_id
    doctor_profile_id: int = raw_data.doctor_profile_id
    appointment_dt: str = convert_to_datetime(raw_data.appointment_dt)
    amount_paid: float = raw_data.amount_paid
    status: str = raw_data.status

    record_to_be_added = {
        "status": status,
        "amount_paid": amount_paid,
        "appointment_dt": appointment_dt,
        "patient_user_id": patient_user_id,
        "doctor_profile_id": doctor_profile_id,
    }
    new_appointments = models.Appointments(**record_to_be_added)
    db.add(new_appointments)
    db.commit()
    # db.refresh(new_appointments)
    appointments_inserted_record = new_appointments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_inserted_record": appointments_inserted_record},
    }
    return res


async def put_notifications_id(db: Session, raw_data: schemas.PutNotificationsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    type: str = raw_data.type
    message: str = raw_data.message
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Notifications)
    query = query.filter(and_(models.Notifications.id == id))
    notifications_edited_record = query.first()

    if notifications_edited_record:
        for key, value in {
            "id": id,
            "type": type,
            "message": message,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(notifications_edited_record, key, value)

        db.commit()

        # db.refresh(notifications_edited_record)

        notifications_edited_record = (
            notifications_edited_record.to_dict()
            if hasattr(notifications_edited_record, "to_dict")
            else vars(notifications_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_edited_record": notifications_edited_record},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def delete_appointments_id(db: Session, id: int):

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        appointments_deleted = record_to_delete.to_dict()
    else:
        appointments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_deleted": appointments_deleted},
    }
    return res


async def put_availability_slots_id(
    db: Session, raw_data: schemas.PutAvailabilitySlotsId
):
    id: int = raw_data.id
    doctor_profile_id: int = raw_data.doctor_profile_id
    day_of_week: str = raw_data.day_of_week
    start_time: str = convert_to_datetime(raw_data.start_time)
    end_time: str = convert_to_datetime(raw_data.end_time)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.AvailabilitySlots)
    query = query.filter(and_(models.AvailabilitySlots.id == id))
    availability_slots_edited_record = query.first()

    if availability_slots_edited_record:
        for key, value in {
            "id": id,
            "end_time": end_time,
            "start_time": start_time,
            "day_of_week": day_of_week,
            "created_at_dt": created_at_dt,
            "doctor_profile_id": doctor_profile_id,
        }.items():
            setattr(availability_slots_edited_record, key, value)

        db.commit()

        # db.refresh(availability_slots_edited_record)

        availability_slots_edited_record = (
            availability_slots_edited_record.to_dict()
            if hasattr(availability_slots_edited_record, "to_dict")
            else vars(availability_slots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"availability_slots_edited_record": availability_slots_edited_record},
    }
    return res


async def get_availability_slots(db: Session):

    query = db.query(models.AvailabilitySlots)

    availability_slots_all = query.all()
    availability_slots_all = (
        [new_data.to_dict() for new_data in availability_slots_all]
        if availability_slots_all
        else availability_slots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"availability_slots_all": availability_slots_all},
    }
    return res


async def get_doctor_profiles(db: Session):

    query = db.query(models.DoctorProfiles)

    doctor_profiles_all = query.all()
    doctor_profiles_all = (
        [new_data.to_dict() for new_data in doctor_profiles_all]
        if doctor_profiles_all
        else doctor_profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"doctor_profiles_all": doctor_profiles_all},
    }
    return res


async def get_notifications_id(db: Session, id: int):

    query = db.query(models.Notifications)
    query = query.filter(and_(models.Notifications.id == id))

    notifications_one = query.first()

    notifications_one = (
        (
            notifications_one.to_dict()
            if hasattr(notifications_one, "to_dict")
            else vars(notifications_one)
        )
        if notifications_one
        else notifications_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_one": notifications_one},
    }
    return res


async def post_notifications(db: Session, raw_data: schemas.PostNotifications):
    user_id: int = raw_data.user_id
    type: str = raw_data.type
    message: str = raw_data.message
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "type": type,
        "message": message,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
    }
    new_notifications = models.Notifications(**record_to_be_added)
    db.add(new_notifications)
    db.commit()
    # db.refresh(new_notifications)
    notifications_inserted_record = new_notifications.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_inserted_record": notifications_inserted_record},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def get_appointments(db: Session):

    query = db.query(models.Appointments)

    appointments_all = query.all()
    appointments_all = (
        [new_data.to_dict() for new_data in appointments_all]
        if appointments_all
        else appointments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_all": appointments_all},
    }
    return res


async def get_appointments_id(db: Session, id: int):

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.id == id))

    appointments_one = query.first()

    appointments_one = (
        (
            appointments_one.to_dict()
            if hasattr(appointments_one, "to_dict")
            else vars(appointments_one)
        )
        if appointments_one
        else appointments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_one": appointments_one},
    }
    return res


async def get_availability_slots_id(db: Session, id: int):

    query = db.query(models.AvailabilitySlots)
    query = query.filter(and_(models.AvailabilitySlots.id == id))

    availability_slots_one = query.first()

    availability_slots_one = (
        (
            availability_slots_one.to_dict()
            if hasattr(availability_slots_one, "to_dict")
            else vars(availability_slots_one)
        )
        if availability_slots_one
        else availability_slots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"availability_slots_one": availability_slots_one},
    }
    return res


async def post_availability_slots(db: Session, raw_data: schemas.PostAvailabilitySlots):
    doctor_profile_id: int = raw_data.doctor_profile_id
    day_of_week: str = raw_data.day_of_week
    start_time: str = convert_to_datetime(raw_data.start_time)
    end_time: str = convert_to_datetime(raw_data.end_time)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "end_time": end_time,
        "start_time": start_time,
        "day_of_week": day_of_week,
        "created_at_dt": created_at_dt,
        "doctor_profile_id": doctor_profile_id,
    }
    new_availability_slots = models.AvailabilitySlots(**record_to_be_added)
    db.add(new_availability_slots)
    db.commit()
    # db.refresh(new_availability_slots)
    availability_slots_inserted_record = new_availability_slots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "availability_slots_inserted_record": availability_slots_inserted_record
        },
    }
    return res


async def get_doctor_profiles_id(db: Session, id: int):

    query = db.query(models.DoctorProfiles)
    query = query.filter(and_(models.DoctorProfiles.id == id))

    doctor_profiles_one = query.first()

    doctor_profiles_one = (
        (
            doctor_profiles_one.to_dict()
            if hasattr(doctor_profiles_one, "to_dict")
            else vars(doctor_profiles_one)
        )
        if doctor_profiles_one
        else doctor_profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"doctor_profiles_one": doctor_profiles_one},
    }
    return res


async def put_doctor_profiles_id(db: Session, raw_data: schemas.PutDoctorProfilesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    specialty: str = raw_data.specialty
    fee: float = raw_data.fee
    is_verified: int = raw_data.is_verified
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.DoctorProfiles)
    query = query.filter(and_(models.DoctorProfiles.id == id))
    doctor_profiles_edited_record = query.first()

    if doctor_profiles_edited_record:
        for key, value in {
            "id": id,
            "fee": fee,
            "user_id": user_id,
            "specialty": specialty,
            "is_verified": is_verified,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(doctor_profiles_edited_record, key, value)

        db.commit()

        # db.refresh(doctor_profiles_edited_record)

        doctor_profiles_edited_record = (
            doctor_profiles_edited_record.to_dict()
            if hasattr(doctor_profiles_edited_record, "to_dict")
            else vars(doctor_profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"doctor_profiles_edited_record": doctor_profiles_edited_record},
    }
    return res


async def put_appointments_id(db: Session, raw_data: schemas.PutAppointmentsId):
    id: int = raw_data.id
    patient_user_id: int = raw_data.patient_user_id
    doctor_profile_id: int = raw_data.doctor_profile_id
    appointment_dt: str = convert_to_datetime(raw_data.appointment_dt)
    amount_paid: float = raw_data.amount_paid
    status: str = raw_data.status

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.id == id))
    appointments_edited_record = query.first()

    if appointments_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "amount_paid": amount_paid,
            "appointment_dt": appointment_dt,
            "patient_user_id": patient_user_id,
            "doctor_profile_id": doctor_profile_id,
        }.items():
            setattr(appointments_edited_record, key, value)

        db.commit()

        # db.refresh(appointments_edited_record)

        appointments_edited_record = (
            appointments_edited_record.to_dict()
            if hasattr(appointments_edited_record, "to_dict")
            else vars(appointments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_edited_record": appointments_edited_record},
    }
    return res


async def delete_availability_slots_id(db: Session, id: int):

    query = db.query(models.AvailabilitySlots)
    query = query.filter(and_(models.AvailabilitySlots.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        availability_slots_deleted = record_to_delete.to_dict()
    else:
        availability_slots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"availability_slots_deleted": availability_slots_deleted},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def delete_notifications_id(db: Session, id: int):

    query = db.query(models.Notifications)
    query = query.filter(and_(models.Notifications.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        notifications_deleted = record_to_delete.to_dict()
    else:
        notifications_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_deleted": notifications_deleted},
    }
    return res


async def delete_doctor_profiles_id(db: Session, id: int):

    query = db.query(models.DoctorProfiles)
    query = query.filter(and_(models.DoctorProfiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        doctor_profiles_deleted = record_to_delete.to_dict()
    else:
        doctor_profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"doctor_profiles_deleted": doctor_profiles_deleted},
    }
    return res
