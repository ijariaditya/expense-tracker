const API = "http://localhost:8000"
const token = localStorage.getItem("token")

function getHeaders(){
return{
"Content-Type":"application/json",
"Authorization":"Bearer " + token
}
}

async function loadBudgets(){

const res = await fetch(API + "/budgets/",{
headers:getHeaders()
})

const data = await res.json()

const table = document.getElementById("budgetTable")

table.innerHTML=""

data.forEach(b=>{

table.innerHTML+=`
<tr>
<td>${b.category}</td>
<td>${b.budget_limit}</td>
<td>${b.month}</td>
</tr>
`

})

}

async function addBudget(){

const category = document.getElementById("category").value
const budget_limit = document.getElementById("budget_limit").value
const month = document.getElementById("month").value

if(!category || !budget_limit || !month){
alert("Please fill all fields")
return
}

await fetch(API + "/budgets/",{

method:"POST",

headers:getHeaders(),

body:JSON.stringify({
category:category,
budget_limit:budget_limit,
month:month,
alert_threshold:70
})

})

loadBudgets()

}

loadBudgets()