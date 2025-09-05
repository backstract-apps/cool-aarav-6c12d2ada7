from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_services(db: Session):

    query = db.query(models.Services)

    services_all = query.all()
    services_all = (
        [new_data.to_dict() for new_data in services_all]
        if services_all
        else services_all
    )
    res = {
        "services_all": services_all,
    }
    return res


async def post_provider_schedules(db: Session, raw_data: schemas.PostProviderSchedules):
    provider_id: int = raw_data.provider_id
    schedule_date: datetime.date = raw_data.schedule_date
    start_time: str = raw_data.start_time
    end_time: str = raw_data.end_time
    type: str = raw_data.type

    record_to_be_added = {
        "type": type,
        "end_time": end_time,
        "start_time": start_time,
        "provider_id": provider_id,
        "schedule_date": schedule_date,
    }
    new_provider_schedules = models.ProviderSchedules(**record_to_be_added)
    db.add(new_provider_schedules)
    db.commit()
    db.refresh(new_provider_schedules)
    provider_schedules_inserted_record = new_provider_schedules.to_dict()

    res = {
        "provider_schedules_inserted_record": provider_schedules_inserted_record,
    }
    return res


async def put_provider_schedules_schedule_id(
    db: Session, raw_data: schemas.PutProviderSchedulesScheduleId
):
    schedule_id: int = raw_data.schedule_id
    provider_id: int = raw_data.provider_id
    schedule_date: datetime.date = raw_data.schedule_date
    start_time: str = raw_data.start_time
    end_time: str = raw_data.end_time
    type: str = raw_data.type

    query = db.query(models.ProviderSchedules)
    query = query.filter(and_(models.ProviderSchedules.schedule_id == schedule_id))
    provider_schedules_edited_record = query.first()

    if provider_schedules_edited_record:
        for key, value in {
            "type": type,
            "end_time": end_time,
            "start_time": start_time,
            "provider_id": provider_id,
            "schedule_id": schedule_id,
            "schedule_date": schedule_date,
        }.items():
            setattr(provider_schedules_edited_record, key, value)

        db.commit()
        db.refresh(provider_schedules_edited_record)

        provider_schedules_edited_record = (
            provider_schedules_edited_record.to_dict()
            if hasattr(provider_schedules_edited_record, "to_dict")
            else vars(provider_schedules_edited_record)
        )
    res = {
        "provider_schedules_edited_record": provider_schedules_edited_record,
    }
    return res


async def delete_provider_schedules_schedule_id(db: Session, schedule_id: int):

    query = db.query(models.ProviderSchedules)
    query = query.filter(and_(models.ProviderSchedules.schedule_id == schedule_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        provider_schedules_deleted = record_to_delete.to_dict()
    else:
        provider_schedules_deleted = record_to_delete
    res = {
        "provider_schedules_deleted": provider_schedules_deleted,
    }
    return res


async def get_clients_client_id(db: Session, client_id: int):

    query = db.query(models.Clients)
    query = query.filter(and_(models.Clients.client_id == client_id))

    clients_one = query.first()

    clients_one = (
        (
            clients_one.to_dict()
            if hasattr(clients_one, "to_dict")
            else vars(clients_one)
        )
        if clients_one
        else clients_one
    )

    res = {
        "clients_one": clients_one,
    }
    return res


async def put_clients_client_id(db: Session, raw_data: schemas.PutClientsClientId):
    client_id: int = raw_data.client_id
    name: str = raw_data.name
    contact_info: str = raw_data.contact_info

    query = db.query(models.Clients)
    query = query.filter(and_(models.Clients.client_id == client_id))
    clients_edited_record = query.first()

    if clients_edited_record:
        for key, value in {
            "name": name,
            "client_id": client_id,
            "contact_info": contact_info,
        }.items():
            setattr(clients_edited_record, key, value)

        db.commit()
        db.refresh(clients_edited_record)

        clients_edited_record = (
            clients_edited_record.to_dict()
            if hasattr(clients_edited_record, "to_dict")
            else vars(clients_edited_record)
        )
    res = {
        "clients_edited_record": clients_edited_record,
    }
    return res


async def get_provider_schedules(db: Session):

    query = db.query(models.ProviderSchedules)

    provider_schedules_all = query.all()
    provider_schedules_all = (
        [new_data.to_dict() for new_data in provider_schedules_all]
        if provider_schedules_all
        else provider_schedules_all
    )
    res = {
        "provider_schedules_all": provider_schedules_all,
    }
    return res


async def get_provider_schedules_schedule_id(db: Session, schedule_id: int):

    query = db.query(models.ProviderSchedules)
    query = query.filter(and_(models.ProviderSchedules.schedule_id == schedule_id))

    provider_schedules_one = query.first()

    provider_schedules_one = (
        (
            provider_schedules_one.to_dict()
            if hasattr(provider_schedules_one, "to_dict")
            else vars(provider_schedules_one)
        )
        if provider_schedules_one
        else provider_schedules_one
    )

    res = {
        "provider_schedules_one": provider_schedules_one,
    }
    return res


async def get_services_service_id(db: Session, service_id: int):

    query = db.query(models.Services)
    query = query.filter(and_(models.Services.service_id == service_id))

    services_one = query.first()

    services_one = (
        (
            services_one.to_dict()
            if hasattr(services_one, "to_dict")
            else vars(services_one)
        )
        if services_one
        else services_one
    )

    res = {
        "services_one": services_one,
    }
    return res


async def post_services(db: Session, raw_data: schemas.PostServices):
    service_name: str = raw_data.service_name
    duration_minutes: int = raw_data.duration_minutes

    record_to_be_added = {
        "service_name": service_name,
        "duration_minutes": duration_minutes,
    }
    new_services = models.Services(**record_to_be_added)
    db.add(new_services)
    db.commit()
    db.refresh(new_services)
    services_inserted_record = new_services.to_dict()

    res = {
        "services_inserted_record": services_inserted_record,
    }
    return res


async def put_services_service_id(db: Session, raw_data: schemas.PutServicesServiceId):
    service_id: int = raw_data.service_id
    service_name: str = raw_data.service_name
    duration_minutes: int = raw_data.duration_minutes

    query = db.query(models.Services)
    query = query.filter(and_(models.Services.service_id == service_id))
    services_edited_record = query.first()

    if services_edited_record:
        for key, value in {
            "service_id": service_id,
            "service_name": service_name,
            "duration_minutes": duration_minutes,
        }.items():
            setattr(services_edited_record, key, value)

        db.commit()
        db.refresh(services_edited_record)

        services_edited_record = (
            services_edited_record.to_dict()
            if hasattr(services_edited_record, "to_dict")
            else vars(services_edited_record)
        )
    res = {
        "services_edited_record": services_edited_record,
    }
    return res


async def get_service_providers(db: Session):

    query = db.query(models.ServiceProviders)

    service_providers_all = query.all()
    service_providers_all = (
        [new_data.to_dict() for new_data in service_providers_all]
        if service_providers_all
        else service_providers_all
    )
    res = {
        "service_providers_all": service_providers_all,
    }
    return res


async def get_service_providers_provider_id(db: Session, provider_id: int):

    query = db.query(models.ServiceProviders)
    query = query.filter(and_(models.ServiceProviders.provider_id == provider_id))

    service_providers_one = query.first()

    service_providers_one = (
        (
            service_providers_one.to_dict()
            if hasattr(service_providers_one, "to_dict")
            else vars(service_providers_one)
        )
        if service_providers_one
        else service_providers_one
    )

    res = {
        "service_providers_one": service_providers_one,
    }
    return res


async def post_service_providers(db: Session, raw_data: schemas.PostServiceProviders):
    name: str = raw_data.name
    contact_info: str = raw_data.contact_info

    record_to_be_added = {"name": name, "contact_info": contact_info}
    new_service_providers = models.ServiceProviders(**record_to_be_added)
    db.add(new_service_providers)
    db.commit()
    db.refresh(new_service_providers)
    service_providers_inserted_record = new_service_providers.to_dict()

    res = {
        "service_providers_inserted_record": service_providers_inserted_record,
    }
    return res


async def put_service_providers_provider_id(
    db: Session, raw_data: schemas.PutServiceProvidersProviderId
):
    provider_id: int = raw_data.provider_id
    name: str = raw_data.name
    contact_info: str = raw_data.contact_info

    query = db.query(models.ServiceProviders)
    query = query.filter(and_(models.ServiceProviders.provider_id == provider_id))
    service_providers_edited_record = query.first()

    if service_providers_edited_record:
        for key, value in {
            "name": name,
            "provider_id": provider_id,
            "contact_info": contact_info,
        }.items():
            setattr(service_providers_edited_record, key, value)

        db.commit()
        db.refresh(service_providers_edited_record)

        service_providers_edited_record = (
            service_providers_edited_record.to_dict()
            if hasattr(service_providers_edited_record, "to_dict")
            else vars(service_providers_edited_record)
        )
    res = {
        "service_providers_edited_record": service_providers_edited_record,
    }
    return res


async def delete_service_providers_provider_id(db: Session, provider_id: int):

    query = db.query(models.ServiceProviders)
    query = query.filter(and_(models.ServiceProviders.provider_id == provider_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        service_providers_deleted = record_to_delete.to_dict()
    else:
        service_providers_deleted = record_to_delete
    res = {
        "service_providers_deleted": service_providers_deleted,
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
        "appointments_all": appointments_all,
    }
    return res


async def delete_services_service_id(db: Session, service_id: int):

    query = db.query(models.Services)
    query = query.filter(and_(models.Services.service_id == service_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        services_deleted = record_to_delete.to_dict()
    else:
        services_deleted = record_to_delete
    res = {
        "services_deleted": services_deleted,
    }
    return res


async def get_appointments_appointment_id(db: Session, appointment_id: int):

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.appointment_id == appointment_id))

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
        "appointments_one": appointments_one,
    }
    return res


async def post_appointments(db: Session, raw_data: schemas.PostAppointments):
    client_id: int = raw_data.client_id
    provider_id: int = raw_data.provider_id
    service_id: int = raw_data.service_id
    appointment_datetime: str = raw_data.appointment_datetime

    record_to_be_added = {
        "client_id": client_id,
        "service_id": service_id,
        "provider_id": provider_id,
        "appointment_datetime": appointment_datetime,
    }
    new_appointments = models.Appointments(**record_to_be_added)
    db.add(new_appointments)
    db.commit()
    db.refresh(new_appointments)
    appointments_inserted_record = new_appointments.to_dict()

    res = {
        "appointments_inserted_record": appointments_inserted_record,
    }
    return res


async def put_appointments_appointment_id(
    db: Session, raw_data: schemas.PutAppointmentsAppointmentId
):
    appointment_id: int = raw_data.appointment_id
    client_id: int = raw_data.client_id
    provider_id: int = raw_data.provider_id
    service_id: int = raw_data.service_id
    appointment_datetime: str = raw_data.appointment_datetime

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.appointment_id == appointment_id))
    appointments_edited_record = query.first()

    if appointments_edited_record:
        for key, value in {
            "client_id": client_id,
            "service_id": service_id,
            "provider_id": provider_id,
            "appointment_id": appointment_id,
            "appointment_datetime": appointment_datetime,
        }.items():
            setattr(appointments_edited_record, key, value)

        db.commit()
        db.refresh(appointments_edited_record)

        appointments_edited_record = (
            appointments_edited_record.to_dict()
            if hasattr(appointments_edited_record, "to_dict")
            else vars(appointments_edited_record)
        )
    res = {
        "appointments_edited_record": appointments_edited_record,
    }
    return res


async def delete_appointments_appointment_id(db: Session, appointment_id: int):

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.appointment_id == appointment_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        appointments_deleted = record_to_delete.to_dict()
    else:
        appointments_deleted = record_to_delete
    res = {
        "appointments_deleted": appointments_deleted,
    }
    return res


async def get_clients(db: Session):

    query = db.query(models.Clients)

    clients_all = query.all()
    clients_all = (
        [new_data.to_dict() for new_data in clients_all] if clients_all else clients_all
    )

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
        "list": None,
    }
    return res


async def post_clients(db: Session, raw_data: schemas.PostClients):
    name: str = raw_data.name
    contact_info: str = raw_data.contact_info

    # asdas
    asdasd: str = name

    record_to_be_added = {"name": name, "contact_info": contact_info}
    new_clients = models.Clients(**record_to_be_added)
    db.add(new_clients)
    db.commit()
    db.refresh(new_clients)
    clients_inserted_record = new_clients.to_dict()

    # asd
    asdasd = asdasd

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
        "list": None,
    }
    return res


async def delete_clients_client_id(db: Session, client_id: int, compa: str):

    query = db.query(models.Clients)
    query = query.filter(and_(models.Clients.client_id == client_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        clients_deleted = record_to_delete.to_dict()
    else:
        clients_deleted = record_to_delete

    try:
        ram = "asdasdas"
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
        "list": None,
    }
    return res
