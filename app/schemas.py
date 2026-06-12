from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str

class PatientCreate(BaseModel):
    name: str
    age: int
    gender: str
    phone: str
    address: str


class PatientResponse(BaseModel):
    id: int
    name: str
    age: int
    gender: str
    phone: str
    address: str

    class Config:
        from_attributes = True

class DoctorCreate(BaseModel):
    name: str
    specialization: str
    phone: str
    email: str


class DoctorResponse(BaseModel):
    id: int
    name: str
    specialization: str
    phone: str
    email: str

    class Config:
        from_attributes = True

from datetime import datetime


class AppointmentCreate(BaseModel):
    patient_id: int
    doctor_id: int
    appointment_date: datetime


class AppointmentResponse(BaseModel):
    id: int
    patient_id: int
    doctor_id: int
    appointment_date: datetime
    status: str

    class Config:
        from_attributes = True