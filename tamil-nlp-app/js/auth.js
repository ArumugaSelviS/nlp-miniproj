// Form handling
document.addEventListener('DOMContentLoaded', function() {
    const loginForm = document.getElementById('loginForm');
    const signupForm = document.getElementById('signupForm');

    if (loginForm) {
        loginForm.addEventListener('submit', function(e) {
            e.preventDefault();
            login();
        });
    }

    if (signupForm) {
        signupForm.addEventListener('submit', function(e) {
            e.preventDefault();
            signup();
        });
    }
});

function signup() {
    let name = document.getElementById("name").value;
    let email = document.getElementById("email").value;
    let password = document.getElementById("password").value;
    let confirmPassword = document.getElementById("confirmPassword").value;

    if (!name || !email || !password || !confirmPassword) {
        showMessage("அனைத்து புலங்களையும் நிரப்பவும்", "error");
        return;
    }

    if (password !== confirmPassword) {
        showMessage("கடவுச்சொற்கள் பொருந்தவில்லை", "error");
        return;
    }

    if (password.length < 6) {
        showMessage("கடவுச்சொல் குறைந்தது 6 எழுத்துகள் இருக்க வேண்டும்", "error");
        return;
    }

    localStorage.setItem("user", JSON.stringify({ name, email, password }));

    showMessage("பதிவு வெற்றிகரமாக முடிந்தது!", "success");
    setTimeout(() => {
        window.location.href = "login.html";
    }, 1500);
}

function login() {
    let email = document.getElementById("email").value;
    let password = document.getElementById("password").value;

    if (!email || !password) {
        showMessage("மின்னஞ்சல் மற்றும் கடவுச்சொல்லை உள்ளீடு செய்யவும்", "error");
        return;
    }

    let user = JSON.parse(localStorage.getItem("user"));

    if (!user || user.email !== email || user.password !== password) {
        showMessage("தவறான மின்னஞ்சல் அல்லது கடவுச்சொல்", "error");
        return;
    }

    localStorage.setItem("loggedIn", true);
    localStorage.setItem("currentUser", JSON.stringify(user));
    showMessage("உள்நுழைவு வெற்றிகரமாக!", "success");
    setTimeout(() => {
        window.location.href = "home.html";
    }, 1500);
}

function showMessage(message, type) {
    // Remove existing message
    const existingMessage = document.querySelector('.message');
    if (existingMessage) {
        existingMessage.remove();
    }

    // Create message element
    const messageEl = document.createElement('div');
    messageEl.className = `message ${type}`;
    messageEl.textContent = message;

    // Add to container
    const container = document.querySelector('.auth-container');
    container.appendChild(messageEl);

    // Auto remove after 3 seconds
    setTimeout(() => {
        if (messageEl.parentNode) {
            messageEl.remove();
        }
    }, 3000);
}

function goSignup() {
    window.location.href = "signup.html";
}

function goLogin() {
    window.location.href = "login.html";
}

// Protect authenticated pages (index/grammar/summary/profile)
const publicPages = ["login.html", "signup.html"];
const currentPage = window.location.pathname.split("/").pop();

if (!publicPages.includes(currentPage)) {
    let isLoggedIn = localStorage.getItem("loggedIn");
    if (!isLoggedIn) {
        window.location.href = "login.html";
    }
}