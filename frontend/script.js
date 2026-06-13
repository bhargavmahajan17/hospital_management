const API = "http://15.135.111.117:8000";

async function registerUser() {

    const data = {
        username: reg_username.value,
        email: reg_email.value,
        password: reg_password.value
    };

    const res = await fetch(`${API}/register`, {
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify(data)
    });

    document.getElementById("result").innerHTML =
    "User Registered";
}

async function loginUser() {

    const data = {
        email: login_email.value,
        password: login_password.value
    };

    const res = await fetch(`${API}/login`,{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify(data)
    });

    const result = await res.json();

    localStorage.setItem(
        "token",
        result.access_token
    );

    document.getElementById("result").innerHTML =
    "Login Successful";
}

async function addPatient(){

    const data = {
        name: patient_name.value,
        age: parseInt(patient_age.value),
        gender: patient_gender.value,
        phone: patient_phone.value,
        address: patient_address.value
    };

    await fetch(`${API}/patients`,{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify(data)
    });

    result.innerHTML =
    "Patient Added";
}

async function addDoctor(){

    const data = {
        name: doctor_name.value,
        specialization:
        doctor_specialization.value,
        phone: doctor_phone.value,
        email: doctor_email.value
    };

    await fetch(`${API}/doctors`,{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify(data)
    });

    result.innerHTML =
    "Doctor Added";
}

async function addAppointment(){

    const data = {
        patient_id:
        parseInt(patient_id.value),

        doctor_id:
        parseInt(doctor_id.value),

        appointment_date:
        appointment_date.value
    };

    await fetch(`${API}/appointments`,{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify(data)
    });

    result.innerHTML =
    "Appointment Booked";
}

