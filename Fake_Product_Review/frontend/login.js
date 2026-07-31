
if (localStorage.getItem("loggedIn") === "true") {
    window.location.href = "index.html";
}


const form = document.getElementById("loginForm");
const showPassword = document.getElementById("showPassword");
const passwordInput = document.getElementById("password");
const error = document.getElementById("error");



showPassword.addEventListener("change", function () {

    passwordInput.type = this.checked ? "text" : "password";

});



form.addEventListener("submit", function (e) {

    e.preventDefault();

    const email = document.getElementById("email").value.trim();
    const password = passwordInput.value;

    error.innerHTML = "";

    const passwordPattern =
        /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?#&])[A-Za-z\d@$!%*?#&]{8,}$/;

    if (!passwordPattern.test(password)) {

        error.innerHTML =
            "Password must contain at least 8 characters, one uppercase letter, one lowercase letter, one number and one special character.";

        return;

    }

    // Save Login Session
    localStorage.setItem("loggedIn", "true");
    localStorage.setItem("userEmail", email);

    // Redirect
    window.location.href = "index.html";

});


passwordInput.addEventListener("keypress", function (e) {

    if (e.key === "Enter") {

        form.requestSubmit();

    }

});