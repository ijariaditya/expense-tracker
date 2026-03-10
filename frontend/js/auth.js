const API = "http://localhost:8000";

function showTab(tab) {

document.getElementById("loginTab").style.display =
tab === "login" ? "block" : "none";

document.getElementById("registerTab").style.display =
tab === "register" ? "block" : "none";

}

function showMessage(text, type) {

const msg = document.getElementById("message");

msg.className = "alert alert-" + type;

msg.innerText = text;

msg.style.display = "block";

}

async function register(){

const name = document.getElementById("registerName").value
const email = document.getElementById("registerEmail").value
const password = document.getElementById("registerPassword").value

// validation
if(!name || !email || !password){
showMessage("All fields are required","warning")
return
}

if(password.length < 6){
showMessage("Password must be at least 6 characters","warning")
return
}

const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/

if(!emailPattern.test(email)){
showMessage("Enter a valid email address","warning")
return
}

const res = await fetch(API + "/auth/register",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({
name:name,
email:email,
password:password
})

})

const data = await res.json()

if(res.ok){

showMessage("User registered successfully. Please login.","success")

showTab("login")

}else{

showMessage(data.detail || "Registration failed","danger")

}

}

async function login(){

const email = document.getElementById("loginEmail").value
const password = document.getElementById("loginPassword").value

if(!email || !password){
showMessage("Enter email and password","warning")
return
}

const res = await fetch(API + "/auth/login",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({
email:email,
password:password
})

})

const data = await res.json()

if(res.ok){

localStorage.setItem("token",data.access_token)

showMessage("Login successful","success")

setTimeout(()=>{
window.location.href="dashboard.html"
},1000)

}else{

showMessage("Invalid credentials","danger")

}

}