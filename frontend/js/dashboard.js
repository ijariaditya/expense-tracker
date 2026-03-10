const API = "http://localhost:8000"
const token = localStorage.getItem("token")

// redirect if not logged in
if (!token) {
    window.location.href = "login.html"
}

let isSubmitting = false

// set auth headers for every API request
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

async function loadExpenses() {

    const res = await fetch(`${API}/expenses/`, {
        headers: getHeaders()
    })

    if (!res.ok) {
        showMessage("Failed to load expenses", "danger")
        return
    }

    const data = await res.json()

    const tbody = document.getElementById("expenseTable")
    tbody.innerHTML = ""

    let total = 0

    if (data.length === 0) {
        tbody.innerHTML = `
        <tr>
            <td colspan="5" class="text-center text-muted">
                No expenses yet
            </td>
        </tr>
        `
    }
    // loop through expenses and build table rows
    data.forEach(exp => {

        total += exp.amount

        tbody.innerHTML += `
        <tr>
            <td>${exp.expense_date}</td>
            <td>${exp.category}</td>
            <td>${exp.description || "-"}</td>
            <td>₹ ${exp.amount}</td>
            <td>
                <button class="btn btn-sm btn-danger" onclick="deleteExpense(${exp.id})">
                    Delete
                </button>
            </td>
        </tr>
        `
    })

    document.getElementById("totalSpent").textContent = `₹ ${total.toFixed(2)}`
    document.getElementById("totalCount").textContent = data.length
}

async function addExpense() {

    if (isSubmitting) return
    isSubmitting = true

    const amount = document.getElementById("amount").value
    const category = document.getElementById("category").value
    const description = document.getElementById("description").value
    const expense_date = document.getElementById("expense_date").value

    if (!amount || !category) {
        showMessage("Amount and category are required", "warning")
        isSubmitting = false
        return
    }

    const date = expense_date || new Date().toISOString().split("T")[0]

    const res = await fetch(`${API}/expenses/`, {
        method: "POST",
        headers: getHeaders(),
        body: JSON.stringify({
            amount: parseFloat(amount),
            category: category,
            description: description,
            expense_date: date
        })
    })

    const data = await res.json()

    if (res.ok) {

        showMessage("Expense added successfully", "success")

        document.getElementById("expenseForm").reset()

        loadExpenses()

    } else {

        showMessage(data.detail || "Failed to add expense", "danger")

    }

    isSubmitting = false
}

async function deleteExpense(id) {

    const res = await fetch(`${API}/expenses/${id}`, {
        method: "DELETE",
        headers: getHeaders()
    })

    if (res.ok) {

        showMessage("Expense deleted", "warning")

        loadExpenses()

    } else {

        showMessage("Failed to delete expense", "danger")

    }
}

function showMessage(text, type) {

    const msg = document.getElementById("message")

    msg.className = `alert alert-${type}`

    msg.textContent = text

    msg.style.display = "block"

    setTimeout(() => {
        msg.style.display = "none"
    }, 3000)
}

// load expenses when page loads
loadExpenses()