const API_URL = "http://127.0.0.1:5000";


// ==========================================
// LOGIN
// ==========================================

const loginForm = document.getElementById("login-form");

if (loginForm) {

    loginForm.addEventListener("submit", async function (event) {

        event.preventDefault();

        const email =
            document.getElementById("email").value;

        const password =
            document.getElementById("password").value;

        const message =
            document.getElementById("message");

        try {

            const response = await fetch(
                `${API_URL}/api/login`,
                {
                    method: "POST",

                    headers: {
                        "Content-Type": "application/json"
                    },

                    credentials: "include",

                    body: JSON.stringify({
                        email: email,
                        password: password
                    })
                }
            );

            const result = await response.json();

            if (response.ok) {

                message.textContent =
                    "Login successful!";

                message.style.color = "green";

                setTimeout(() => {

                    window.location.href = "/";

                }, 700);

            } else {

                message.textContent =
                    result.message;

                message.style.color = "red";

            }

        } catch (error) {

            console.error(error);

            message.textContent =
                "Unable to connect to server.";

            message.style.color = "red";

        }

    });

}


// ==========================================
// REGISTRATION
// ==========================================

const registerForm =
    document.getElementById("register-form");

if (registerForm) {

    registerForm.addEventListener(
        "submit",
        async function (event) {

            event.preventDefault();

            const name =
                document.getElementById("name").value;

            const email =
                document.getElementById("email").value;

            const password =
                document.getElementById("password").value;

            const farm_name =
                document.getElementById("farm_name").value;

            const location =
                document.getElementById("location").value;

            const message =
                document.getElementById("message");

            try {

                const response = await fetch(
                    `${API_URL}/api/register`,
                    {
                        method: "POST",

                        headers: {
                            "Content-Type": "application/json"
                        },

                        body: JSON.stringify({

                            name: name,

                            email: email,

                            password: password,

                            farm_name: farm_name,

                            location: location

                        })
                    }
                );

                const result =
                    await response.json();

                if (response.ok) {

                    message.textContent =
                        "Account created successfully!";

                    message.style.color = "green";

                    setTimeout(() => {

                        window.location.href =
                            "login.html";

                    }, 1000);

                } else {

                    message.textContent =
                        result.message;

                    message.style.color = "red";

                }

            } catch (error) {

                console.error(error);

                message.textContent =
                    "Unable to connect to server.";

                message.style.color = "red";

            }

        }
    );

}