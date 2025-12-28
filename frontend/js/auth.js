// ===============================
// AUTH HELPERS
// ===============================

function saveToken(token) {
    localStorage.setItem("access_token", token);
}

function getToken() {
    return localStorage.getItem("access_token");
}

function clearToken() {
    localStorage.removeItem("access_token");
}

// ===============================
// REDIRECT IF ALREADY LOGGED IN
// ===============================

if (getToken()) {
    window.location.href = "dashboard.html";
}

// ===============================
// LOGIN
// ===============================

const loginForm = document.getElementById("login-form");
const loginMessage = document.getElementById("login-message");

if (loginForm) {
    loginForm.addEventListener("submit", async (event) => {
        event.preventDefault();

        loginMessage.textContent = "";

        const email = document.getElementById("login-email").value;
        const password = document.getElementById("login-password").value;

        try {
            const response = await fetch(`${API_BASE_URL}/login/`, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ email, password })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.detail || "Login failed");
            }

            saveToken(data.access_token);
            window.location.href = "dashboard.html";

        } catch (error) {
            loginMessage.textContent = error.message;
            loginMessage.style.color = "red";
        }
    });
}

// ===============================
// SIGNUP
// ===============================

const signupForm = document.getElementById("signup-form");
const signupMessage = document.getElementById("signup-message");

if (signupForm) {
    signupForm.addEventListener("submit", async (event) => {
        event.preventDefault();

        signupMessage.textContent = "";

        const email = document.getElementById("signup-email").value;
        const password = document.getElementById("signup-password").value;

        try {
            const response = await fetch(`${API_BASE_URL}/signup/`, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ email, password })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.detail || "Signup failed");
            }

            signupMessage.textContent = "Signup successful! You can now login.";
            signupMessage.style.color = "green";
            signupForm.reset();

        } catch (error) {
            signupMessage.textContent = error.message;
            signupMessage.style.color = "red";
        }
    });
}
