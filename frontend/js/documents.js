// ===============================
// AUTH HELPERS
// ===============================

function getToken() {
    return localStorage.getItem("access_token");
}

function clearToken() {
    localStorage.removeItem("access_token");
}

// ===============================
// AUTH GUARD (VERY IMPORTANT)
// ===============================

if (!getToken()) {
    // If user is not logged in, kick them out
    window.location.href = "index.html";
}

// ===============================
// DOM ELEMENTS
// ===============================

const uploadForm = document.getElementById("upload-form");
const documentFileInput = document.getElementById("document-file");
const uploadMessage = document.getElementById("upload-message");

const documentsTableBody = document.getElementById("documents-table-body");

const logoutBtn = document.getElementById("logout-btn");
const deleteAccountBtn = document.getElementById("delete-account-btn");
const deleteAccountMessage = document.getElementById("delete-account-message");

// ===============================
// FETCH HELPERS
// ===============================

function authHeaders() {
    return {
        "Authorization": `Bearer ${getToken()}`
    };
}

// ===============================
// LOAD DOCUMENTS
// ===============================

async function loadDocuments() {
    documentsTableBody.innerHTML = "";

    try {
        const response = await fetch(`${API_BASE_URL}/documents`, {
            headers: authHeaders()
        });

        if (!response.ok) {
            throw new Error("Failed to fetch documents");
        }

        const documents = await response.json();

        if (documents.length === 0) {
            const row = document.createElement("tr");
            row.innerHTML = `<td colspan="3">No documents uploaded yet</td>`;
            documentsTableBody.appendChild(row);
            return;
        }

        documents.forEach(doc => {
            const row = document.createElement("tr");

            row.innerHTML = `
                <td>${doc.id}</td>
                <td>${doc.filename}</td>
                <td>
                    <button class="table-btn view-btn" data-id="${doc.id}">View</button>
                    <button class="table-btn delete-btn" data-id="${doc.id}">Delete</button>
                </td>
            `;

            documentsTableBody.appendChild(row);
        });

    } catch (error) {
        console.error(error);
    }
}

// ===============================
// UPLOAD DOCUMENT
// ===============================

if (uploadForm) {
    uploadForm.addEventListener("submit", async (event) => {
        event.preventDefault();

        uploadMessage.textContent = "";

        const file = documentFileInput.files[0];
        if (!file) {
            uploadMessage.textContent = "Please select a file";
            uploadMessage.style.color = "red";
            return;
        }

        const formData = new FormData();
        formData.append("file", file);

        try {
            const response = await fetch(`${API_BASE_URL}/documents`, {
                method: "POST",
                headers: authHeaders(), // DO NOT set Content-Type for FormData
                body: formData
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.detail || "Upload failed");
            }

            uploadMessage.textContent = "Document uploaded successfully";
            uploadMessage.style.color = "green";
            uploadForm.reset();

            loadDocuments();

        } catch (error) {
            uploadMessage.textContent = error.message;
            uploadMessage.style.color = "red";
        }
    });
}

// ===============================
// DOCUMENT ACTIONS (VIEW / DELETE)
// ===============================

documentsTableBody.addEventListener("click", async (event) => {
    const target = event.target;
    const documentId = target.getAttribute("data-id");

    if (!documentId) return;

    // VIEW / DOWNLOAD
    if (target.classList.contains("view-btn")) {
        window.open(
            `${API_BASE_URL}/documents/${documentId}/view`,
            "_blank"
        );
    }

    // DELETE
    if (target.classList.contains("delete-btn")) {
        const confirmDelete = confirm("Are you sure you want to delete this document?");
        if (!confirmDelete) return;

        try {
            const response = await fetch(
                `${API_BASE_URL}/documents/${documentId}`,
                {
                    method: "DELETE",
                    headers: authHeaders()
                }
            );

            if (!response.ok) {
                throw new Error("Failed to delete document");
            }

            loadDocuments();

        } catch (error) {
            alert(error.message);
        }
    }
});

// ===============================
// LOGOUT
// ===============================

if (logoutBtn) {
    logoutBtn.addEventListener("click", () => {
        clearToken();
        window.location.href = "index.html";
    });
}

// ===============================
// DELETE ACCOUNT
// ===============================

if (deleteAccountBtn) {
    deleteAccountBtn.addEventListener("click", async () => {
        const confirmDelete = confirm(
            "This will delete your account and ALL your documents. Are you sure?"
        );

        if (!confirmDelete) return;

        try {
            const response = await fetch(`${API_BASE_URL}/users/me`, {
                method: "DELETE",
                headers: authHeaders()
            });

            if (!response.ok) {
                throw new Error("Failed to delete account");
            }

            clearToken();
            window.location.href = "index.html";

        } catch (error) {
            deleteAccountMessage.textContent = error.message;
            deleteAccountMessage.style.color = "red";
        }
    });
}

// ===============================
// INITIAL LOAD
// ===============================

loadDocuments();
