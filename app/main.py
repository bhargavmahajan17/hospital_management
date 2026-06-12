from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from fastapi.middleware.cors import CORSMiddleware

from app.database import engine, Base, get_db
import app.models as models
import app.schemas as schemas
import app.auth as auth
import app.oauth2 as oauth2

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Hospital Management System",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {
        "message": "Hospital Management API Running Successfully"
    }


@app.post("/register")
def register(
    user: schemas.UserCreate,
    db: Session = Depends(get_db)
):

    hashed_password = auth.hash_password(
        user.password
    )

    new_user = models.User(
        username=user.username,
        email=user.email,
        password=hashed_password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "User Registered Successfully"
    }


@app.post("/login")
def login(
    user: schemas.UserLogin,
    db: Session = Depends(get_db)
):

    db_user = db.query(
        models.User
    ).filter(
        models.User.email == user.email
    ).first()

    if not db_user:
        raise HTTPException(
            status_code=401,
            detail="Invalid Email"
        )

    valid = auth.verify_password(
        user.password,
        db_user.password
    )

    if not valid:
        raise HTTPException(
            status_code=401,
            detail="Invalid Password"
        )

    token = oauth2.create_access_token(
        {"user_id": db_user.id}
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }

@app.post("/patients")
def create_patient(
    patient: schemas.PatientCreate,
    db: Session = Depends(get_db)
):

    new_patient = models.Patient(
        name=patient.name,
        age=patient.age,
        gender=patient.gender,
        phone=patient.phone,
        address=patient.address
    )

    db.add(new_patient)
    db.commit()
    db.refresh(new_patient)

    return new_patient

@app.get("/patients")
def get_patients(
    db: Session = Depends(get_db)
):
    return db.query(models.Patient).all()

@app.get("/patients/{patient_id}")
def get_patient(
    patient_id: int,
    db: Session = Depends(get_db)
):

    patient = db.query(models.Patient).filter(
        models.Patient.id == patient_id
    ).first()

    if not patient:
        raise HTTPException(
            status_code=404,
            detail="Patient Not Found"
        )

    return patient

@app.put("/patients/{patient_id}")
def update_patient(
    patient_id: int,
    updated_patient: schemas.PatientCreate,
    db: Session = Depends(get_db)
):

    patient_query = db.query(models.Patient).filter(
        models.Patient.id == patient_id
    )

    patient = patient_query.first()

    if not patient:
        raise HTTPException(
            status_code=404,
            detail="Patient Not Found"
        )

    patient_query.update(
        updated_patient.model_dump(),
        synchronize_session=False
    )

    db.commit()

    return {
        "message": "Patient Updated Successfully"
    }

@app.delete("/patients/{patient_id}")
def delete_patient(
    patient_id: int,
    db: Session = Depends(get_db)
):

    patient_query = db.query(models.Patient).filter(
        models.Patient.id == patient_id
    )

    patient = patient_query.first()

    if not patient:
        raise HTTPException(
            status_code=404,
            detail="Patient Not Found"
        )

    patient_query.delete(
        synchronize_session=False
    )

    db.commit()

    return {
        "message": "Patient Deleted Successfully"
    }

@app.post("/doctors")
def create_doctor(
    doctor: schemas.DoctorCreate,
    db: Session = Depends(get_db)
):

    new_doctor = models.Doctor(
        name=doctor.name,
        specialization=doctor.specialization,
        phone=doctor.phone,
        email=doctor.email
    )

    db.add(new_doctor)
    db.commit()
    db.refresh(new_doctor)

    return new_doctor

@app.get("/doctors")
def get_doctors(
    db: Session = Depends(get_db)
):

    return db.query(
        models.Doctor
    ).all()

@app.get("/doctors/{doctor_id}")
def get_doctor(
    doctor_id: int,
    db: Session = Depends(get_db)
):

    doctor = db.query(
        models.Doctor
    ).filter(
        models.Doctor.id == doctor_id
    ).first()

    if not doctor:
        raise HTTPException(
            status_code=404,
            detail="Doctor Not Found"
        )

    return doctor

@app.put("/doctors/{doctor_id}")
def update_doctor(
    doctor_id: int,
    updated_doctor: schemas.DoctorCreate,
    db: Session = Depends(get_db)
):

    doctor_query = db.query(
        models.Doctor
    ).filter(
        models.Doctor.id == doctor_id
    )

    doctor = doctor_query.first()

    if not doctor:
        raise HTTPException(
            status_code=404,
            detail="Doctor Not Found"
        )

    doctor_query.update(
        updated_doctor.model_dump(),
        synchronize_session=False
    )

    db.commit()

    return {
        "message": "Doctor Updated Successfully"
    }

@app.delete("/doctors/{doctor_id}")
def delete_doctor(
    doctor_id: int,
    db: Session = Depends(get_db)
):

    doctor_query = db.query(
        models.Doctor
    ).filter(
        models.Doctor.id == doctor_id
    )

    doctor = doctor_query.first()

    if not doctor:
        raise HTTPException(
            status_code=404,
            detail="Doctor Not Found"
        )

    doctor_query.delete(
        synchronize_session=False
    )

    db.commit()

    return {
        "message": "Doctor Deleted Successfully"
    }

@app.post("/appointments")
def create_appointment(
    appointment: schemas.AppointmentCreate,
    db: Session = Depends(get_db)
):
    patient = db.query(models.Patient).filter(
        models.Patient.id == appointment.patient_id
    ).first()

    if not patient:
        raise HTTPException(
            status_code=404,
            detail="Patient Not Found"
        )

    doctor = db.query(models.Doctor).filter(
        models.Doctor.id == appointment.doctor_id
    ).first()

    if not doctor:
        raise HTTPException(
            status_code=404,
            detail="Doctor Not Found"
        )

    new_appointment = models.Appointment(
        patient_id=appointment.patient_id,
        doctor_id=appointment.doctor_id,
        appointment_date=appointment.appointment_date
    )

    db.add(new_appointment)
    db.commit()
    db.refresh(new_appointment)

    return new_appointment

@app.get("/appointments")
def get_appointments(
    db: Session = Depends(get_db)
):

    return db.query(
        models.Appointment
    ).all()

@app.get("/appointments/{appointment_id}")
def get_appointment(
    appointment_id: int,
    db: Session = Depends(get_db)
):

    appointment = db.query(
        models.Appointment
    ).filter(
        models.Appointment.id == appointment_id
    ).first()

    if not appointment:
        raise HTTPException(
            status_code=404,
            detail="Appointment Not Found"
        )

    return appointment

@app.delete("/appointments/{appointment_id}")
def delete_appointment(
    appointment_id: int,
    db: Session = Depends(get_db)
):

    appointment_query = db.query(
        models.Appointment
    ).filter(
        models.Appointment.id == appointment_id
    )

    appointment = appointment_query.first()

    if not appointment:
        raise HTTPException(
            status_code=404,
            detail="Appointment Not Found"
        )

    appointment_query.delete(
        synchronize_session=False
    )

    db.commit()

    return {
        "message": "Appointment Deleted Successfully"
    }