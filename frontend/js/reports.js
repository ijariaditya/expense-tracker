const API = "http://localhost:8000"
const token = localStorage.getItem("token")

if (!token) {
window.location.href = "login.html"
}

function getHeaders() {
return {
"Content-Type": "application/json",
"Authorization": `Bearer ${token}`
}
}

function logout() {
localStorage.removeItem("token")
window.location.href = "login.html"
}

async function loadMonthlyReport() {

const month = document.getElementById("reportMonth").value

if(!month){
return
}

const res = await fetch(`${API}/reports/monthly?month=${month}`, {
headers: getHeaders()
})

const data = await res.json()

const table = document.getElementById("monthlyReport")

table.innerHTML = ""

if(data.length === 0){
table.innerHTML = `
<tr>
<td colspan="2" class="text-center text-muted">
No data for this month
</td>
</tr>
`
return
}

data.forEach(r => {

table.innerHTML += `
<tr>
<td>${r.category}</td>
<td>₹ ${r.total_spent}</td>
</tr>
`

})

}

async function loadBudgetReport() {

const res = await fetch(`${API}/reports/budget-comparison`, {
headers: getHeaders()
})

const data = await res.json()

const table = document.getElementById("budgetReport")

table.innerHTML = ""

if(data.length === 0){
table.innerHTML = `
<tr>
<td colspan="3" class="text-center text-muted">
No budget data available
</td>
</tr>
`
return
}

data.forEach(r => {

table.innerHTML += `
<tr>
<td>${r.category}</td>
<td>₹ ${r.budget_limit}</td>
<td>₹ ${r.spent}</td>
</tr>
`

})

}

document.getElementById("reportMonth")
.addEventListener("change", loadMonthlyReport)



loadBudgetReport()